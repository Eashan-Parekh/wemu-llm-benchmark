"""Collect model replies for the evaluation in ../evaluation_protocol.md.

This script only collects and files replies. It never scores them, never changes them, and the only
benchmark files it reads are inputs/S*/prompt_stage{1,2}.md and private/sample_key.csv (for the
condition and the recorded Stage 1 hash). Nothing from the sample key except the prompt is ever sent.

Usage, from the repository root (see runs/README.md):
  .venv/bin/python -B dataset/evaluation/run_eval.py <command> [options]
Commands: init, status, next, submit, mark-missing, run, verify, export
"""
import argparse
import csv
import datetime
import fcntl
import hashlib
import json
import os
import random
import re
import secrets
import shutil
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import contextmanager

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = 1
PROTOCOL_TRIALS = 5
STAGES = (1, 2)
# collected: complete reply, exported for scoring. The others are kept but not scored (protocol 7.3).
STATUSES = ("collected", "truncated", "context_overflow", "refusal", "missing")
MISSING_REASONS = ("refusal", "truncation", "input_too_long", "no_stage1_reply", "infrastructure", "other")
LOOPBACK = ("127.0.0.1", "localhost", "::1")


class RunnerError(Exception):
    """Stop with a message. Nothing already stored is touched."""


class TransportError(RunnerError):
    """The request did not complete. This is the only kind of failure that is retried."""


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="microseconds")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read_bytes(path):
    with open(path, "rb") as fh:
        return fh.read()


def write_once(path, data):
    """Create path atomically with mode 0444. Fails if it already exists."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.tmp-{os.getpid()}-{secrets.token_hex(4)}"
    with open(tmp, "xb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    try:
        os.chmod(tmp, 0o444)
        os.link(tmp, path)  # unlike rename, link never replaces an existing file
    except FileExistsError:
        raise RunnerError(f"refusing to overwrite existing file: {path}")
    finally:
        os.unlink(tmp)


def dump(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode()


# --------------------------------------------------------------------------- layout

class Paths:
    def __init__(self, eval_dir=HERE, runs_dir=None):
        self.eval = os.path.abspath(eval_dir)
        self.runs = os.path.abspath(runs_dir or os.path.join(self.eval, "runs"))
        self.inputs = os.path.join(self.eval, "inputs")
        self.sample_key = os.path.join(self.eval, "private", "sample_key.csv")
        self.responses = os.path.join(self.eval, "responses")

    def prompt(self, sample, stage):
        return os.path.join(self.inputs, sample, f"prompt_stage{stage}.md")

    def raw_dir(self, run, sample, trial):
        return os.path.join(self.runs, "raw_responses", run, sample, f"trial{trial}")

    def raw(self, run, sample, trial, stage):
        return os.path.join(self.raw_dir(run, sample, trial), f"stage{stage}.txt")

    def envelope(self, run, sample, trial, stage):
        return os.path.join(self.raw_dir(run, sample, trial), f"stage{stage}.provider.json")

    def meta_dir(self, run):
        return os.path.join(self.runs, "metadata", run)

    def run_file(self, run):
        return os.path.join(self.meta_dir(run), "run.json")

    def meta(self, run, sample, trial, stage):
        return os.path.join(self.meta_dir(run), f"{sample}_trial{trial}_stage{stage}.json")

    def log(self, run):
        return os.path.join(self.runs, "logs", f"{run}.jsonl")

    def rel(self, path):
        return os.path.relpath(path, self.runs)


def log(paths, run, event, **detail):
    os.makedirs(os.path.dirname(paths.log(run)), exist_ok=True)
    with open(paths.log(run), "a") as fh:
        fh.write(json.dumps({"time": now(), "event": event, **detail}, ensure_ascii=False) + "\n")


@contextmanager
def locked(paths, run):
    os.makedirs(os.path.join(paths.runs, "logs"), exist_ok=True)
    with open(os.path.join(paths.runs, "logs", f"{run}.lock"), "w") as fh:
        try:
            fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RunnerError(f"another runner process is working on {run}")
        yield


def load_run(paths, run):
    if not os.path.exists(paths.run_file(run)):
        raise RunnerError(f"no run {run!r} under {paths.runs}")
    return json.loads(read_bytes(paths.run_file(run)))


def load_meta(paths, run, sample, trial, stage):
    p = paths.meta(run, sample, trial, stage)
    return json.loads(read_bytes(p)) if os.path.exists(p) else None


def steps(config):
    return [(s, t, k) for s, t in config["order"] for k in STAGES]


def pending(paths, config):
    return [x for x in steps(config) if not os.path.exists(paths.meta(config["run_id"], *x))]


def load_prompt(paths, config, sample, stage):
    """Return the exact prompt bytes, only if unchanged since the run was created."""
    data = read_bytes(paths.prompt(sample, stage))
    if sha256(data) != config["samples"][sample][f"stage{stage}_sha256"]:
        raise RunnerError(f"{sample} Stage {stage} prompt changed since the run was created; "
                          "restore it, do not regenerate inputs mid-study")
    return data


def load_reply(paths, run, sample, trial, stage):
    """Stored reply of this same conversation, verified against its metadata."""
    meta = load_meta(paths, run, sample, trial, stage)
    data = read_bytes(paths.raw(run, sample, trial, stage))
    if sha256(data) != meta["response_sha256"]:
        raise RunnerError(f"{sample} trial {trial} Stage {stage}: stored reply does not match its hash")
    return data


# --------------------------------------------------------------------------- providers

class Ollama:
    """Local models served by Ollama. Loopback only: nothing leaves this machine."""

    def __init__(self, host="http://127.0.0.1:11434", timeout=3600):
        if urllib.parse.urlparse(host).hostname not in LOOPBACK:
            raise RunnerError(f"only a loopback Ollama host is allowed, not {host!r}")
        self.host, self.timeout = host.rstrip("/"), timeout
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def call(self, path, payload=None):
        data = None if payload is None else json.dumps(payload).encode()
        request = urllib.request.Request(self.host + path, data=data,
                                         headers={"Content-Type": "application/json"})
        try:
            with self.opener.open(request, timeout=self.timeout) as response:
                return response.read()
        except urllib.error.HTTPError as e:
            kind = TransportError if e.code >= 500 else RunnerError
            raise kind(f"Ollama {path} returned HTTP {e.code}: {e.read()[:500]!r}")
        except (urllib.error.URLError, socket.timeout, ConnectionError, TimeoutError) as e:
            raise TransportError(f"Ollama {path} did not respond: {e}")

    def describe(self, model):
        """Metadata only; no inference."""
        if "cloud" in model.lower():
            raise RunnerError("Ollama cloud models run on a remote paid service; use a local model")
        name = model if ":" in model else model + ":latest"
        tags = json.loads(self.call("/api/tags"))["models"]
        found = [m for m in tags if m["name"] == name]
        if not found:
            raise RunnerError(f"model {name!r} is not installed locally (this script never downloads)")
        show = json.loads(self.call("/api/show", {"model": name}))
        if show.get("remote_model") or show.get("remote_host"):
            raise RunnerError("this model is served remotely; use a local model")
        if show.get("system"):
            raise RunnerError("this model defines its own system prompt; the protocol requires none")
        limits = [v for k, v in show.get("model_info", {}).items() if k.endswith(".context_length")]
        return {"model": name, "model_version": found[0]["digest"],
                "details": {"ollama_version": json.loads(self.call("/api/version"))["version"],
                            "model": found[0].get("details"), "context_length": limits[0] if limits else None,
                            "modelfile_parameters": show.get("parameters"),
                            "chat_template": show.get("template")}}

    def chat(self, model, messages, settings):
        options = {"num_ctx": settings["context_limit"], "num_predict": settings["max_output_tokens"]}
        if settings["temperature"] is not None:
            options["temperature"] = settings["temperature"]
        payload = {"model": model, "messages": messages, "stream": False, "options": options,
                   "truncate": False, "shift": False}  # fail instead of silently dropping input
        if settings["think"] is not None:
            payload["think"] = settings["think"]
        body = self.call("/api/chat", payload)
        try:
            obj = json.loads(body)
            text = obj["message"]["content"]
            assert obj.get("done") is True and isinstance(text, str)
        except (ValueError, KeyError, TypeError, AssertionError):
            raise TransportError(f"incomplete or unreadable Ollama response: {body[:500]!r}")
        return {"text": text, "envelope": body, "finish_reason": obj.get("done_reason"),
                "prompt_tokens": obj.get("prompt_eval_count"), "output_tokens": obj.get("eval_count")}


# To add a provider: a class with describe(model) and chat(model, messages, settings), returning the
# same keys as Ollama, raising TransportError only when the request did not complete.
API_PROVIDERS = {"ollama": Ollama}


def make_provider(config, host=None):
    return API_PROVIDERS[config["provider"]](host or config["host"])


# --------------------------------------------------------------------------- init

def init_run(paths, *, purpose, provider, model, trials, model_version=None, samples=None, seed=None,
             run_id=None, interface=None, temperature=None, max_output_tokens=None, context_limit=None,
             reasoning_mode=None, think=None, host=None, confirm_isolation=False, allow_subset=False,
             notes=None):
    with open(paths.sample_key) as fh:
        key = {r["sample_id"]: r for r in csv.DictReader(fh)}
    samples = samples or sorted(key)
    if len(set(samples)) != len(samples) or not set(samples) <= set(key):
        raise RunnerError("samples must be distinct IDs from the sample key (S01 to S18)")
    if trials < 1:
        raise RunnerError("trials must be at least 1")
    if purpose == "study" and set(samples) != set(key) and not allow_subset:
        raise RunnerError("a study run uses all samples; pass --allow-subset to deviate")
    frozen = {}
    for sample in sorted(samples):
        hashes = {k: sha256(read_bytes(paths.prompt(sample, k))) for k in STAGES}
        if hashes[1] != key[sample]["stage1_sha256"]:
            raise RunnerError(f"{sample}: Stage 1 prompt does not match the hash in the sample key")
        frozen[sample] = {"condition": key[sample]["condition"], "stage1_sha256": hashes[1],
                          "stage2_sha256": hashes[2],
                          "stage1_characters": len(read_bytes(paths.prompt(sample, 1)).decode())}
    settings = {"temperature": temperature, "max_output_tokens": max_output_tokens,
                "context_limit": context_limit, "reasoning_mode": reasoning_mode, "think": think}
    details = None
    if provider in API_PROVIDERS:
        host = host or "http://127.0.0.1:11434"
        if not context_limit or not max_output_tokens:
            raise RunnerError("--context-limit and --max-output-tokens are required (local defaults are "
                              "small and would cut off long prompts)")
        found = API_PROVIDERS[provider](host).describe(model)
        if model_version and model_version != found["model_version"]:
            raise RunnerError(f"installed model version is {found['model_version']}, not {model_version}")
        model, model_version, details = found["model"], found["model_version"], found["details"]
        if details.get("context_length") and context_limit > details["context_length"]:
            raise RunnerError(f"context limit {context_limit} exceeds the model's {details['context_length']}")
        interface = interface or f"{provider} HTTP API on this machine"
    elif provider and model:
        if not model_version or not interface:
            raise RunnerError("manual collection needs --model-version (exact, as the interface shows it) "
                              "and --interface")
        if not confirm_isolation:
            raise RunnerError("pass --confirm-isolation after disabling memory, project knowledge, custom "
                              "instructions, web search, code execution and file access")
    else:
        raise RunnerError("provider and model are required")
    run_id = run_id or f"R{datetime.date.today():%Y%m%d}-{secrets.token_hex(3)}"
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", run_id):
        raise RunnerError("run ID may contain only letters, digits, '-' and '_'")
    seed = secrets.randbits(32) if seed is None else seed
    order = [[s, t] for s in sorted(samples) for t in range(1, trials + 1)]
    random.Random(seed).shuffle(order)
    automated = provider in API_PROVIDERS
    config = {"schema_version": SCHEMA, "run_id": run_id, "purpose": purpose, "created_at": now(),
              "collection_method": "api" if automated else "manual", "provider": provider, "model": model,
              "model_version": model_version, "model_details": details, "interface": interface,
              "host": host if automated else None, "settings": settings,
              "system_prompt_sent": None,
              "tools_disabled": "no tools sent" if automated else "confirmed by operator",
              "operator_notes": notes, "trials": trials, "shuffle_seed": seed, "order": order,
              "samples": frozen, "runner_sha256": sha256(read_bytes(os.path.abspath(__file__)))}
    for folder in ("raw_responses", "metadata", "logs"):
        os.makedirs(os.path.join(paths.runs, folder), exist_ok=True)
        if os.path.exists(os.path.join(paths.runs, folder, run_id)):
            raise RunnerError(f"run {run_id} already exists")
    data = dump(config)
    write_once(paths.run_file(run_id), data)
    log(paths, run_id, "run_created", run_sha256=sha256(data))
    return config


# --------------------------------------------------------------------------- storing

def store(paths, config, sample, trial, stage, *, status, conversation_id, text=None, envelope=None,
          **extra):
    """Write the reply (unchanged) and then its metadata. Metadata marks the step as final."""
    run = config["run_id"]
    if load_meta(paths, run, sample, trial, stage):
        raise RunnerError(f"{sample} trial {trial} Stage {stage} is already recorded; results are final")
    for p in (paths.raw(run, sample, trial, stage), paths.envelope(run, sample, trial, stage)):
        if os.path.exists(p):
            raise RunnerError(f"unrecorded file left by an interrupted run: {p} (see runs/README.md)")
    meta = {"schema_version": SCHEMA, "run_id": run, "purpose": config["purpose"],
            "provider": config["provider"], "model": config["model"],
            "model_version": config["model_version"],
            "condition": config["samples"][sample]["condition"], "sample_id": sample, "trial": trial,
            "stage": stage, "status": status, "timestamp": now(),
            "collection_method": config["collection_method"], "conversation_id": conversation_id,
            "prompt_file": os.path.relpath(paths.prompt(sample, stage), paths.eval),
            "prompt_sha256": config["samples"][sample][f"stage{stage}_sha256"],
            "previous_response_sha256": None, "response_file": None, "response_sha256": None,
            "response_bytes": None, "provider_response_file": None, "provider_response_sha256": None}
    if stage == 2:
        meta["previous_response_sha256"] = load_meta(paths, run, sample, trial, 1)["response_sha256"]
    if envelope is not None:
        write_once(paths.envelope(run, sample, trial, stage), envelope)
        meta.update(provider_response_file=paths.rel(paths.envelope(run, sample, trial, stage)),
                    provider_response_sha256=sha256(envelope))
    if text is not None:
        write_once(paths.raw(run, sample, trial, stage), text)
        meta.update(response_file=paths.rel(paths.raw(run, sample, trial, stage)),
                    response_sha256=sha256(text), response_bytes=len(text))
    meta.update(extra)
    write_once(paths.meta(run, sample, trial, stage), dump(meta))
    log(paths, run, "recorded", sample=sample, trial=trial, stage=stage, status=status,
        metadata_sha256=sha256(read_bytes(paths.meta(run, sample, trial, stage))))
    return meta


def mark_missing(paths, run, sample, trial, stage, reason, note=None):
    if reason not in MISSING_REASONS:
        raise RunnerError(f"reason must be one of {MISSING_REASONS}")
    with locked(paths, run):
        config = load_run(paths, run)
        if (sample, trial, stage) not in steps(config):
            raise RunnerError("that sample, trial and stage is not part of this run")
        first = load_meta(paths, run, sample, trial, 1)
        if stage == 2 and first is None:
            raise RunnerError("record Stage 1 before Stage 2")
        conversation = first["conversation_id"] if first else None
        store(paths, config, sample, trial, stage, status="missing", conversation_id=conversation,
              missing_reason=reason, note=note)
        if stage == 1 and not load_meta(paths, run, sample, trial, 2):
            # Stage 2 is the second turn of the same conversation; without a first reply it cannot exist.
            store(paths, config, sample, trial, 2, status="missing", conversation_id=conversation,
                  missing_reason="infrastructure" if reason == "infrastructure" else "no_stage1_reply",
                  note="recorded automatically")


# --------------------------------------------------------------------------- automated collection

def collect(paths, run, *, limit=None, max_attempts=3, retry_wait=10.0, host=None, provider=None,
            say=print):
    """Send pending trials, one fresh conversation each. Returns the number of trials worked on."""
    with locked(paths, run):
        config = load_run(paths, run)
        if config["collection_method"] != "api":
            raise RunnerError("this is a manual run; use 'next' and 'submit'")
        provider = provider or make_provider(config, host)
        todo = []
        for sample, trial, _ in pending(paths, config):
            if (sample, trial) not in todo:
                todo.append((sample, trial))
        todo = todo[:limit]
        for n, (sample, trial) in enumerate(todo, start=1):
            if provider.describe(config["model"])["model_version"] != config["model_version"]:
                raise RunnerError("the installed model changed since the run was created; start a new run")
            first = load_meta(paths, run, sample, trial, 1)
            conversation = first["conversation_id"] if first else secrets.token_hex(16)
            # Check both prompts before sending either, so a conversation is not left half done.
            prompts = {k: load_prompt(paths, config, sample, k).decode() for k in STAGES}
            for stage in STAGES:
                if load_meta(paths, run, sample, trial, stage):
                    continue
                # The message list is rebuilt from this sample and trial only. No other state exists.
                messages = [{"role": "user", "content": prompts[1]}]
                if stage == 2:
                    if load_meta(paths, run, sample, trial, 1)["response_sha256"] is None:
                        raise RunnerError(f"{sample} trial {trial}: no Stage 1 reply to continue from")
                    messages += [
                        {"role": "assistant", "content": load_reply(paths, run, sample, trial, 1).decode()},
                        {"role": "user", "content": prompts[2]}]
                say(f"[{n}/{len(todo)}] {sample} trial {trial} Stage {stage} ...")
                started = now()
                for attempt in range(1, max_attempts + 1):
                    try:
                        result = provider.chat(config["model"], messages, config["settings"])
                        break
                    except TransportError as e:
                        log(paths, run, "transport_error", sample=sample, trial=trial, stage=stage,
                            attempt=attempt, error=str(e))
                        if attempt == max_attempts:
                            raise RunnerError(f"{sample} trial {trial} Stage {stage}: gave up after "
                                              f"{attempt} attempts; nothing recorded. {e}")
                        time.sleep(retry_wait)
                    except RunnerError as e:
                        log(paths, run, "provider_error", sample=sample, trial=trial, stage=stage,
                            error=str(e))
                        raise
                used = (result["prompt_tokens"] or 0) + (result["output_tokens"] or 0)
                status = ("context_overflow" if used >= config["settings"]["context_limit"]
                          else "truncated" if result["finish_reason"] == "length" else "collected")
                meta = store(paths, config, sample, trial, stage, status=status,
                             conversation_id=conversation, text=result["text"].encode(),
                             envelope=result["envelope"], request_started_at=started, attempts=attempt,
                             request_sha256=sha256(json.dumps(messages, sort_keys=True).encode()),
                             finish_reason=result["finish_reason"], prompt_tokens=result["prompt_tokens"],
                             output_tokens=result["output_tokens"])
                say(f"    saved ({meta['status']}, {meta['response_bytes']} bytes)")
        return len(todo)


# --------------------------------------------------------------------------- manual collection

def next_step(paths, run):
    config = load_run(paths, run)
    todo = pending(paths, config)
    if not todo:
        return None
    # Finish a conversation that is already open before starting another.
    open_ones = [x for x in todo if x[2] == 2 and load_meta(paths, run, x[0], x[1], 1)]
    sample, trial, stage = (open_ones or todo)[0]
    load_prompt(paths, config, sample, stage)
    first = load_meta(paths, run, sample, trial, 1)
    return {"sample": sample, "trial": trial, "stage": stage, "prompt": paths.prompt(sample, stage),
            "conversation_ref": first["conversation_id"] if first else None}


def submit(paths, run, sample, trial, stage, response_file, conversation_ref, *, outcome="complete",
           accept_as_is=False, note=None):
    with locked(paths, run):
        config = load_run(paths, run)
        if config["collection_method"] != "manual":
            raise RunnerError("this is an automated run; use 'run'")
        if (sample, trial, stage) not in steps(config):
            raise RunnerError("that sample, trial and stage is not part of this run")
        if not conversation_ref or not conversation_ref.strip():
            raise RunnerError("a conversation reference is required")
        conversation_ref = conversation_ref.strip()
        load_prompt(paths, config, sample, stage)
        first = load_meta(paths, run, sample, trial, 1)
        if stage == 2:
            if first is None or first["response_sha256"] is None:
                raise RunnerError("save the Stage 1 reply before Stage 2")
            if conversation_ref != first["conversation_id"]:
                raise RunnerError("Stage 2 must come from the same conversation as Stage 1 "
                                  f"({first['conversation_id']!r})")
        recorded = [(x, load_meta(paths, run, *x)) for x in steps(config)]
        for (s, t, _), meta in recorded:
            if meta and (s, t) != (sample, trial) and meta["conversation_id"] == conversation_ref:
                raise RunnerError(f"conversation {conversation_ref!r} was already used for {s} trial {t}; "
                                  "each sample and trial needs a fresh conversation")
        data = read_bytes(response_file)
        if not data.strip():
            raise RunnerError("the reply file is empty; use mark-missing if there was no reply")
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            raise RunnerError("the reply file is not UTF-8 text")
        flags = []
        if any(m and m["response_sha256"] == sha256(data) for _, m in recorded):
            flags.append("identical to a reply already stored in this run")
        try:
            body = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip()))
            if body.get("sample_id") != sample:
                flags.append(f"the reply's sample_id is not {sample}")
        except (ValueError, AttributeError):
            others = set(re.findall(r"\bS(?:0[1-9]|1[0-8])\b", text)) - {sample}
            if others and sample not in text:
                flags.append(f"the reply names {sorted(others)} and not {sample}")
        if flags and not accept_as_is:
            raise RunnerError("possible copy mistake: " + "; ".join(flags) + ". Check the file. If this "
                              "really is what the model returned here, repeat with --accept-as-is")
        status = "collected" if outcome == "complete" else outcome
        return store(paths, config, sample, trial, stage, status=status, conversation_id=conversation_ref,
                     text=data, flags=flags, note=note)


# --------------------------------------------------------------------------- verify and export

def verify(paths, run):
    """Return a list of problems; empty means the stored run is consistent."""
    config = load_run(paths, run)
    problems, logged, conversations, expected_files = [], {}, {}, set()
    if os.path.exists(paths.log(run)):
        for line in read_bytes(paths.log(run)).decode().splitlines():
            e = json.loads(line)
            if e["event"] == "run_created":
                logged["run"] = e["run_sha256"]
            if e["event"] == "recorded":
                logged[(e["sample"], e["trial"], e["stage"])] = e["metadata_sha256"]
    if logged.get("run") != sha256(read_bytes(paths.run_file(run))):
        problems.append("run.json does not match the hash in the log")
    for step in steps(config):
        sample, trial, stage = step
        name = f"{sample} trial {trial} Stage {stage}"
        path = paths.meta(run, *step)
        if not os.path.exists(path):
            if step in logged:
                problems.append(f"{name}: metadata was recorded but is now gone")
            continue
        meta = json.loads(read_bytes(path))
        if logged.get(step) != sha256(read_bytes(path)):
            problems.append(f"{name}: metadata does not match the hash in the log")
        if (meta["sample_id"], meta["trial"], meta["stage"], meta["run_id"]) != (*step, run):
            problems.append(f"{name}: metadata describes a different step")
        if meta["status"] not in STATUSES:
            problems.append(f"{name}: unknown status")
        if meta["prompt_sha256"] != config["samples"][sample][f"stage{stage}_sha256"]:
            problems.append(f"{name}: prompt hash differs from the run record")
        if sha256(read_bytes(paths.prompt(sample, stage))) != meta["prompt_sha256"]:
            problems.append(f"{name}: the prompt file has changed since collection")
        if os.stat(path).st_mode & 0o222:
            problems.append(f"{name}: metadata file is writable")
        for field, digest in (("response_file", "response_sha256"),
                              ("provider_response_file", "provider_response_sha256")):
            if meta[field] is None:
                continue
            target = os.path.join(paths.runs, meta[field])
            expected_files.add(os.path.abspath(target))
            if not os.path.exists(target):
                problems.append(f"{name}: {meta[field]} is missing")
                continue
            if sha256(read_bytes(target)) != meta[digest]:
                problems.append(f"{name}: {meta[field]} was modified")
            if os.stat(target).st_mode & 0o222:
                problems.append(f"{name}: {meta[field]} is writable")
        if meta["conversation_id"]:
            owner = conversations.setdefault(meta["conversation_id"], (sample, trial))
            if owner != (sample, trial):
                problems.append(f"{name}: shares a conversation with {owner[0]} trial {owner[1]}")
        if stage == 2 and meta["status"] != "missing":
            first = load_meta(paths, run, sample, trial, 1)
            if not first or first["response_sha256"] != meta["previous_response_sha256"] \
                    or first["conversation_id"] != meta["conversation_id"]:
                problems.append(f"{name}: does not continue this trial's Stage 1")
    for folder, _, files in os.walk(os.path.join(paths.runs, "raw_responses", run)):
        for f in files:
            full = os.path.abspath(os.path.join(folder, f))
            if full not in expected_files and f != ".DS_Store":
                problems.append(f"unrecorded file in raw_responses: {paths.rel(full)}")
    return problems


def export(paths, run, dest=None):
    """Copy a finished run into the layout score.py reads. The originals are not touched."""
    config = load_run(paths, run)
    pilot = config["purpose"] == "pilot"
    dest = os.path.abspath(dest or (os.path.join(paths.runs, "pilot_exports") if pilot else paths.responses))
    if pilot and os.path.commonpath([dest, paths.responses]) == paths.responses:
        raise RunnerError("pilot replies are excluded from results and cannot go into responses/")
    if todo := pending(paths, config):
        raise RunnerError(f"{len(todo)} steps are still pending; collect them or use mark-missing")
    if problems := verify(paths, run):
        raise RunnerError("verification failed:\n  " + "\n  ".join(problems))
    target = os.path.join(dest, run)
    if os.path.exists(target):
        raise RunnerError(f"{target} already exists; an export is never overwritten")
    staging = os.path.join(dest, f".partial-{run}-{secrets.token_hex(3)}")  # hidden from score.py's glob
    try:
        notes = []
        for sample, trial, stage in steps(config):
            meta = load_meta(paths, run, sample, trial, stage)
            folder = os.path.join(staging, sample, f"trial{trial}")
            os.makedirs(folder, exist_ok=True)
            if meta["status"] == "collected":
                write_once(os.path.join(folder, f"stage{stage}.json"),
                           load_reply(paths, run, sample, trial, stage))
            notes.append({k: meta.get(k) for k in
                          ("sample_id", "trial", "stage", "status", "missing_reason", "note", "flags",
                           "timestamp", "prompt_sha256", "response_sha256", "prompt_tokens",
                           "output_tokens")})
        record = {k: v for k, v in config.items() if k not in ("samples", "order")}
        write_once(os.path.join(staging, "run.json"), dump({**record, "exported_at": now(), "steps": notes}))
        os.rename(staging, target)
    finally:
        if os.path.isdir(staging):
            shutil.rmtree(staging)
    log(paths, run, "exported", destination=target)
    return target


# --------------------------------------------------------------------------- command line

def main(argv=None):
    ap = argparse.ArgumentParser(description="Collect model replies. See runs/README.md.")
    ap.add_argument("--eval-dir", default=HERE, help=argparse.SUPPRESS)
    ap.add_argument("--runs-dir", help="default: <evaluation>/runs")
    sub = ap.add_subparsers(dest="command", required=True)

    c = sub.add_parser("init", help="create a run and fix its order, prompts and settings")
    c.add_argument("--purpose", required=True, choices=("pilot", "study"))
    c.add_argument("--provider", required=True,
                   help="'ollama' sends automatically; any other name (e.g. anthropic) is collected by hand")
    c.add_argument("--model", required=True)
    c.add_argument("--model-version", help="exact version; read from Ollama automatically")
    c.add_argument("--interface", help="manual runs: where you type the prompts")
    c.add_argument("--trials", required=True, type=int)
    c.add_argument("--samples", nargs="+", help="default: all 18")
    c.add_argument("--allow-subset", action="store_true")
    c.add_argument("--seed", type=int)
    c.add_argument("--run-id", help="default: random; raters see it, so do not include the model name")
    c.add_argument("--temperature", type=float)
    c.add_argument("--max-output-tokens", type=int)
    c.add_argument("--context-limit", type=int)
    c.add_argument("--reasoning-mode", help="description for the record, e.g. 'off'")
    c.add_argument("--think", choices=("true", "false"), help="Ollama reasoning switch; default: not sent")
    c.add_argument("--host", help="loopback Ollama address")
    c.add_argument("--confirm-isolation", action="store_true")
    c.add_argument("--notes")

    for name, text in (("status", "show progress"), ("next", "manual: show the next prompt to send"),
                       ("verify", "check stored files against their hashes")):
        sub.add_parser(name, help=text).add_argument("--run", required=True)

    for name, text in (("submit", "manual: store a reply"), ("mark-missing", "record that there is no reply")):
        c = sub.add_parser(name, help=text)
        c.add_argument("--run", required=True)
        c.add_argument("--sample", required=True)
        c.add_argument("--trial", required=True, type=int)
        c.add_argument("--stage", required=True, type=int, choices=STAGES)
        c.add_argument("--note")
        if name == "submit":
            c.add_argument("--response-file", required=True)
            c.add_argument("--conversation-ref", required=True,
                           help="unique label or ID of the chat; same for both stages")
            c.add_argument("--outcome", default="complete", choices=("complete", "truncated", "refusal"))
            c.add_argument("--accept-as-is", action="store_true")
        else:
            c.add_argument("--reason", required=True,
                           choices=[r for r in MISSING_REASONS if r != "no_stage1_reply"])

    c = sub.add_parser("run", help="Ollama: send pending trials to the local model")
    c.add_argument("--run", required=True)
    c.add_argument("--limit", type=int, help="stop after this many trials")
    c.add_argument("--max-attempts", type=int, default=3)
    c.add_argument("--retry-wait", type=float, default=10.0)

    c = sub.add_parser("export", help="copy a finished run into the layout score.py reads")
    c.add_argument("--run", required=True)
    c.add_argument("--dest")

    a = ap.parse_args(argv)
    paths = Paths(a.eval_dir, a.runs_dir)
    try:
        if a.command == "init":
            options = {k: v for k, v in vars(a).items() if k not in ("command", "eval_dir", "runs_dir")}
            options["think"] = None if a.think is None else a.think == "true"
            config = init_run(paths, **options)
            largest = max(s["stage1_characters"] for s in config["samples"].values())
            print(f"created run {config['run_id']}: {len(config['order'])} trials, "
                  f"{2 * len(config['order'])} requests")
            print(f"largest Stage 1 prompt: {largest} characters; confirm the model can take it")
            if config["purpose"] == "study" and config["trials"] != PROTOCOL_TRIALS:
                print(f"note: the protocol proposes {PROTOCOL_TRIALS} trials")
        elif a.command == "status":
            config = load_run(paths, a.run)
            done = [load_meta(paths, a.run, *x) for x in steps(config)]
            counts = {s: sum(bool(m) and m["status"] == s for m in done) for s in STATUSES}
            print(f"{a.run} ({config['purpose']}, {config['provider']} {config['model']})")
            print(", ".join([f"steps: {len(done)}", f"pending: {len(pending(paths, config))}"]
                            + [f"{k}: {v}" for k, v in counts.items() if v]))
        elif a.command == "next":
            step = next_step(paths, a.run)
            if not step:
                print("nothing pending")
                return 0
            print(f"{step['sample']} trial {step['trial']} Stage {step['stage']}")
            print("Open a NEW conversation." if step["stage"] == 1 else
                  f"Continue the same conversation: {step['conversation_ref']!r}")
            print(f"Send the whole file, unchanged, as one message:\n  pbcopy < '{step['prompt']}'")
            print("Save the reply to a file, then:\n  "
                  f"run_eval.py submit --run {a.run} --sample {step['sample']} --trial {step['trial']} "
                  f"--stage {step['stage']} --conversation-ref <ref> --response-file <file>")
        elif a.command == "submit":
            m = submit(paths, a.run, a.sample, a.trial, a.stage, a.response_file, a.conversation_ref,
                       outcome=a.outcome, accept_as_is=a.accept_as_is, note=a.note)
            print(f"stored {m['response_file']} ({m['status']})")
        elif a.command == "mark-missing":
            mark_missing(paths, a.run, a.sample, a.trial, a.stage, a.reason, a.note)
            print("recorded")
        elif a.command == "run":
            n = collect(paths, a.run, limit=a.limit, max_attempts=a.max_attempts, retry_wait=a.retry_wait)
            print(f"worked on {n} trials; {len(pending(paths, load_run(paths, a.run)))} steps pending")
        elif a.command == "verify":
            problems = verify(paths, a.run)
            print("\n".join(problems) if problems else "no problems found")
            return 1 if problems else 0
        elif a.command == "export":
            print(f"exported to {export(paths, a.run, a.dest)}")
        return 0
    except (RunnerError, FileNotFoundError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
