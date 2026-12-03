"""Synthetic tests for ../run_eval.py. No model is queried.

The "Ollama" used here is a stand-in HTTP server started by this file on a random loopback port; it
returns made-up text. The real Ollama port is never contacted.

Usage, from the repository root:  .venv/bin/python -B dataset/evaluation/tests/test_run_eval.py
Everything is written to temporary directories.
"""
import contextlib
import csv
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

E = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, E)
import run_eval as R  # noqa: E402

SAMPLES = ["S%02d" % i for i in range(1, 19)]


class Fake:
    """State of the stand-in server."""

    def reset(self):
        self.requests, self.failures, self.digest = [], [], "digest-1"
        self.show = {"model_info": {"x.context_length": 200000}, "template": "T"}
        self.finish, self.prompt_tokens, self.reply = "stop", 10, None


FAKE = Fake()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/tags":
            self.send(200, {"models": [{"name": "fake:1b", "digest": FAKE.digest, "details": {}}]})
        else:
            self.send(200, {"version": "0.0-fake"})

    def do_POST(self):
        payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/api/show":
            return self.send(200, FAKE.show)
        if FAKE.failures:
            return self.send(FAKE.failures.pop(0), {"error": "synthetic"})
        FAKE.requests.append(payload)
        n = len(FAKE.requests)
        sample = payload["messages"][0]["content"].split("Sample ID: ")[1].split(".")[0]
        text = FAKE.reply if FAKE.reply is not None else \
            f'  ```json\n{{"sample_id": "{sample}", "marker": "REPLY-{n}-é"}}\n```\r\n\n'
        self.send(200, {"message": {"role": "assistant", "content": text}, "done": True,
                        "done_reason": FAKE.finish, "prompt_eval_count": FAKE.prompt_tokens,
                        "eval_count": 5})


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.host = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        FAKE.reset()
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)
        # A copy of the evaluation folder, so tampering tests never touch the real prompts.
        self.eval = os.path.join(self.tmp, "evaluation")
        shutil.copytree(os.path.join(E, "inputs"), os.path.join(self.eval, "inputs"))
        os.makedirs(os.path.join(self.eval, "private"))
        shutil.copy(os.path.join(E, "private", "sample_key.csv"), os.path.join(self.eval, "private"))
        self.p = R.Paths(self.eval)

    def api(self, **kw):
        options = dict(purpose="pilot", provider="ollama", model="fake:1b", trials=1, samples=["S15"],
                       host=self.host, context_limit=100000, max_output_tokens=1000, seed=1)
        options.update(kw)
        return R.init_run(self.p, **options)["run_id"]

    def manual(self, **kw):
        options = dict(purpose="pilot", provider="someprovider", model="m", model_version="v1",
                       interface="chat", trials=1, samples=["S15", "S06"], seed=1,
                       confirm_isolation=True)
        options.update(kw)
        return R.init_run(self.p, **options)["run_id"]

    def collect(self, run, **kw):
        return R.collect(self.p, run, retry_wait=0, say=lambda *a: None, **kw)

    def reply_file(self, text):
        path = os.path.join(self.tmp, f"reply{len(os.listdir(self.tmp))}.txt")
        with open(path, "wb") as fh:
            fh.write(text if isinstance(text, bytes) else text.encode())
        return path

    def prompt(self, sample, stage):
        return R.read_bytes(self.p.prompt(sample, stage)).decode()

    def tree(self):
        found = {}
        for folder, _, files in os.walk(os.path.join(self.p.runs, "raw_responses")):
            for f in files:
                found[os.path.join(folder, f)] = R.read_bytes(os.path.join(folder, f))
        return found


class Planning(Base):
    def test_real_inputs_full_study(self):
        """Read-only check against the real prompts and sample key."""
        real = R.Paths(E, os.path.join(self.tmp, "runs"))
        kw = dict(purpose="study", provider="x", model="m", model_version="v", interface="i",
                  trials=5, confirm_isolation=True, seed=7)
        a = R.init_run(real, run_id="a", **kw)
        b = R.init_run(real, run_id="b", **kw)
        self.assertEqual(a["order"], b["order"])
        self.assertEqual(len(a["order"]), 90)
        self.assertEqual(sorted(map(tuple, a["order"])),
                         [(s, t) for s in SAMPLES for t in range(1, 6)])
        self.assertNotEqual(a["order"], sorted(a["order"]))
        with open(real.sample_key) as fh:
            for row in csv.DictReader(fh):
                entry = a["samples"][row["sample_id"]]
                self.assertEqual(entry["condition"], row["condition"])
                self.assertEqual(entry["stage1_sha256"], row["stage1_sha256"])
        self.assertNotIn("artifact", json.dumps(a))

    def test_refusals(self):
        for kw in (dict(samples=["S99"]), dict(samples=["S15", "S15"]), dict(trials=0),
                   dict(purpose="study"), dict(confirm_isolation=False), dict(model_version=None),
                   dict(run_id="../x")):
            with self.subTest(kw), self.assertRaises(R.RunnerError):
                self.manual(**kw)
        self.manual(run_id="once")
        with self.assertRaises(R.RunnerError):
            self.manual(run_id="once")

    def test_changed_prompt_refused(self):
        run = self.api()
        with open(self.p.prompt("S15", 2), "a") as fh:
            fh.write("changed")
        with self.assertRaises(R.RunnerError):
            self.collect(run)
        self.assertEqual(FAKE.requests, [])
        with open(self.p.prompt("S06", 1), "a") as fh:
            fh.write("changed")
        with self.assertRaises(R.RunnerError):
            self.manual()

    def test_provider_safety(self):
        for host in ("http://example.com:11434", "https://10.0.0.2"):
            with self.assertRaises(R.RunnerError):
                R.Ollama(host)
        for kw in (dict(model="big:cloud"), dict(model="absent:1b"), dict(context_limit=None),
                   dict(context_limit=999999), dict(model_version="other")):
            with self.subTest(kw), self.assertRaises(R.RunnerError):
                self.api(**kw)
        for show in ({"system": "be helpful"}, {"remote_host": "https://elsewhere"}):
            FAKE.show = show
            with self.subTest(show), self.assertRaises(R.RunnerError):
                self.api()


class Automated(Base):
    def test_isolation_and_exact_content(self):
        run = self.api(samples=["S15", "S06", "S03"], trials=2, temperature=0.5)
        self.assertEqual(self.collect(run), 6)
        self.assertEqual(len(FAKE.requests), 12)
        config = R.load_run(self.p, run)
        seen = []
        for i, (sample, trial) in enumerate(config["order"]):
            one, two = FAKE.requests[2 * i], FAKE.requests[2 * i + 1]
            self.assertEqual(one["messages"], [{"role": "user", "content": self.prompt(sample, 1)}])
            stored = R.read_bytes(self.p.raw(run, sample, trial, 1)).decode()
            self.assertIn(f"REPLY-{2 * i + 1}-", stored)
            self.assertEqual(two["messages"], [
                {"role": "user", "content": self.prompt(sample, 1)},
                {"role": "assistant", "content": stored},
                {"role": "user", "content": self.prompt(sample, 2)}])
            whole = json.dumps(two, ensure_ascii=False)
            self.assertFalse([m for m in seen if m in whole], "an earlier trial's reply leaked")
            seen += [f"REPLY-{2 * i + 1}-", f"REPLY-{2 * i + 2}-"]
        for request in FAKE.requests:
            self.assertEqual(set(request), {"model", "messages", "stream", "options", "truncate", "shift"})
            self.assertEqual(request["options"], {"num_ctx": 100000, "num_predict": 1000,
                                                  "temperature": 0.5})
            self.assertIs(request["truncate"], False)
        ids = {R.load_meta(self.p, run, s, t, 1)["conversation_id"] for s, t in config["order"]}
        self.assertEqual(len(ids), 6)
        self.assertEqual(R.verify(self.p, run), [])

    def test_raw_bytes_and_metadata(self):
        FAKE.reply = "\n\n Preamble.\r\n{not json}\t é 中 \n\n"
        run = self.api()
        self.collect(run)
        for stage in (1, 2):
            self.assertEqual(R.read_bytes(self.p.raw(run, "S15", 1, stage)), FAKE.reply.encode())
            m = R.load_meta(self.p, run, "S15", 1, stage)
            for field in ("provider", "model", "model_version", "condition", "sample_id", "trial",
                          "timestamp", "prompt_sha256", "response_file"):
                self.assertTrue(m[field], field)
            self.assertEqual(m["model_version"], "digest-1")
            self.assertEqual(m["prompt_sha256"], R.sha256(self.prompt("S15", stage).encode()))
            envelope = json.loads(R.read_bytes(os.path.join(self.p.runs, m["provider_response_file"])))
            self.assertEqual(envelope["message"]["content"], FAKE.reply)

    def test_never_overwrites(self):
        run = self.api(trials=2)
        self.assertEqual(self.collect(run, limit=1), 1)
        before = self.tree()
        self.assertEqual(self.collect(run), 1)
        self.assertEqual(self.collect(run), 0)
        self.assertEqual(len(FAKE.requests), 4)
        for path, data in before.items():
            self.assertEqual(R.read_bytes(path), data)
            self.assertFalse(os.stat(path).st_mode & 0o222)
            with self.assertRaises(R.RunnerError):
                R.write_once(path, b"new")
            self.assertEqual(R.read_bytes(path), data)
        with self.assertRaises(R.RunnerError):
            R.mark_missing(self.p, run, "S15", 1, 1, "other")

    def test_resume_keeps_conversation(self):
        run = self.api()
        FAKE.reply = "first"
        provider = R.Ollama(self.host)
        real = provider.chat
        calls = []

        def flaky(*a):
            calls.append(1)
            if len(calls) > 1:
                raise R.RunnerError("synthetic stop")
            return real(*a)
        provider.chat = flaky
        with self.assertRaises(R.RunnerError):
            self.collect(run, provider=provider)
        self.assertIsNotNone(R.load_meta(self.p, run, "S15", 1, 1))
        self.assertIsNone(R.load_meta(self.p, run, "S15", 1, 2))
        FAKE.reply = "second"
        self.collect(run)
        self.assertEqual(FAKE.requests[-1]["messages"][1]["content"], "first")
        self.assertEqual(R.verify(self.p, run), [])

    def test_retries_only_transport(self):
        run = self.api()
        FAKE.failures = [503, 500]
        self.collect(run)
        self.assertEqual(R.load_meta(self.p, run, "S15", 1, 1)["attempts"], 3)
        self.assertEqual(R.read_bytes(self.p.log(run)).count(b"transport_error"), 2)
        for failures, left in (([503, 503, 503, 503], 1), ([400, 400], 1)):
            run = self.api()
            FAKE.failures = list(failures)
            with self.assertRaises(R.RunnerError):
                self.collect(run)
            self.assertEqual(len(FAKE.failures), left)  # three tries for 5xx, exactly one for 4xx
            self.assertIsNone(R.load_meta(self.p, run, "S15", 1, 1))
            self.assertFalse(os.path.exists(self.p.raw(run, "S15", 1, 1)))

    def test_unreachable_server(self):
        with self.assertRaises(R.TransportError):
            R.Ollama("http://127.0.0.1:1", timeout=2).call("/api/tags")

    def test_changed_model_refused(self):
        run = self.api()
        FAKE.digest = "digest-2"
        with self.assertRaises(R.RunnerError):
            self.collect(run)
        self.assertEqual(FAKE.requests, [])

    def test_cut_off_replies_are_flagged_and_not_exported(self):
        for finish, tokens, status in (("length", 10, "truncated"), ("stop", 100000, "context_overflow")):
            FAKE.finish, FAKE.prompt_tokens = finish, tokens
            run = self.api()
            self.collect(run)
            self.assertEqual(R.load_meta(self.p, run, "S15", 1, 1)["status"], status)
            folder = os.path.join(R.export(self.p, run), "S15", "trial1")
            self.assertEqual(os.listdir(folder), [])
            self.assertTrue(os.path.exists(self.p.raw(run, "S15", 1, 1)))

    def test_lock(self):
        run = self.api()
        with R.locked(self.p, run), self.assertRaises(R.RunnerError):
            self.collect(run)

    def test_reads_nothing_private_but_the_sample_key(self):
        opened = []
        watching = [True]

        def hook(event, args):
            if watching and event == "open" and isinstance(args[0], str):
                opened.append(os.path.abspath(args[0]))
        sys.addaudithook(hook)
        run = self.api()
        self.collect(run)
        R.verify(self.p, run)
        R.export(self.p, run)
        watching.clear()
        # Only the evaluation's own private/ folders count; the checkout itself may sit under a
        # directory named "private" (on macOS, /tmp is /private/tmp).
        folders = [os.path.realpath(os.path.join(root, "private")) + os.sep for root in (E, self.eval)]
        private = {os.path.basename(x) for x in opened
                   if os.path.realpath(x).startswith(tuple(folders))}
        self.assertEqual(private, {"sample_key.csv"})
        self.assertFalse([x for x in opened if "ground_truth" in x or "answer_key" in x])


class Manual(Base):
    def submit(self, run, sample, stage, text, ref, **kw):
        return R.submit(self.p, run, sample, 1, stage, self.reply_file(text), ref, **kw)

    def test_workflow_and_contamination_guards(self):
        run = self.manual()
        step = R.next_step(self.p, run)
        a = step["sample"]
        b = {"S15": "S06", "S06": "S15"}[a]
        ok = lambda s, n: json.dumps({"sample_id": s, "n": n})
        self.assertEqual(step["stage"], 1)
        with self.assertRaises(R.RunnerError):  # Stage 2 first
            self.submit(run, a, 2, ok(a, 2), "chat-1")
        with self.assertRaises(R.RunnerError):  # wrong sample pasted
            self.submit(run, a, 1, ok(b, 1), "chat-1")
        with self.assertRaises(R.RunnerError):
            self.submit(run, a, 1, "   ", "chat-1")
        with self.assertRaises(R.RunnerError):
            self.submit(run, a, 1, b"\xff\xfe", "chat-1")
        self.assertEqual(self.tree(), {})
        raw = b"```json\r\n" + ok(a, 1).encode() + b"\r\n```\r\n"
        self.submit(run, a, 1, raw, "chat-1")
        self.assertEqual(R.read_bytes(self.p.raw(run, a, 1, 1)), raw)
        self.assertEqual(R.next_step(self.p, run)["stage"], 2)
        with self.assertRaises(R.RunnerError):  # second answer for a final step
            self.submit(run, a, 1, ok(a, 9), "chat-1")
        with self.assertRaises(R.RunnerError):  # Stage 2 from another chat
            self.submit(run, a, 2, ok(a, 2), "chat-2")
        with self.assertRaises(R.RunnerError):  # chat reused for another sample
            self.submit(run, b, 1, ok(b, 1), "chat-1")
        self.submit(run, a, 2, ok(a, 2), "chat-1")
        meta = self.submit(run, b, 1, ok(a, 3), "chat-2", accept_as_is=True)
        self.assertTrue(meta["flags"])
        self.submit(run, b, 2, "I cannot help.", "chat-2", outcome="refusal")
        self.assertIsNone(R.next_step(self.p, run))
        self.assertEqual(R.verify(self.p, run), [])

    def test_missing_cascades(self):
        run = self.manual()
        R.mark_missing(self.p, run, "S15", 1, 1, "input_too_long", "synthetic")
        self.assertEqual(R.load_meta(self.p, run, "S15", 1, 2)["missing_reason"], "no_stage1_reply")
        with self.assertRaises(R.RunnerError):
            self.submit(run, "S15", 2, "x", "c")
        self.assertEqual(R.verify(self.p, run), [])

    def test_manual_and_api_are_separate(self):
        with self.assertRaises(R.RunnerError):
            self.collect(self.manual())
        with self.assertRaises(R.RunnerError):
            self.submit(self.api(), "S15", 1, "x", "c")


class Integrity(Base):
    def done(self):
        run = self.api()
        self.collect(run)
        return run

    def tamper(self, path, data):
        os.chmod(path, 0o644)
        with open(path, "wb") as fh:
            fh.write(data)
        os.chmod(path, 0o444)

    def test_detects_edits(self):
        for target in ("raw", "envelope", "meta", "run"):
            run = self.done()
            path = {"raw": lambda: self.p.raw(run, "S15", 1, 1),
                    "envelope": lambda: self.p.envelope(run, "S15", 1, 1),
                    "meta": lambda: self.p.meta(run, "S15", 1, 1),
                    "run": lambda: self.p.run_file(run)}[target]()
            self.tamper(path, R.read_bytes(path) + b" ")
            with self.subTest(target):
                self.assertTrue(R.verify(self.p, run))
                with self.assertRaises(R.RunnerError):
                    R.export(self.p, run)

    def test_detects_deletion_writable_and_extra_files(self):
        run = self.done()
        os.chmod(self.p.raw(run, "S15", 1, 1), 0o644)
        self.assertTrue(any("writable" in x for x in R.verify(self.p, run)))
        os.chmod(self.p.raw(run, "S15", 1, 1), 0o444)
        extra = os.path.join(self.p.raw_dir(run, "S15", 1), "edited.txt")
        open(extra, "w").close()
        self.assertTrue(any("unrecorded" in x for x in R.verify(self.p, run)))
        os.remove(extra)
        os.remove(self.p.meta(run, "S15", 1, 2))
        self.assertTrue(any("gone" in x for x in R.verify(self.p, run)))

    def test_orphan_is_not_overwritten(self):
        run = self.api()
        R.write_once(self.p.raw(run, "S15", 1, 1), b"left over")
        with self.assertRaises(R.RunnerError):
            self.collect(run)
        self.assertEqual(R.read_bytes(self.p.raw(run, "S15", 1, 1)), b"left over")


class Export(Base):
    def test_pilot_kept_out_of_results(self):
        run = self.api()
        with self.assertRaises(R.RunnerError):  # incomplete
            R.export(self.p, run)
        self.collect(run)
        for dest in (self.p.responses, os.path.join(self.p.responses, "sub")):
            with self.assertRaises(R.RunnerError):
                R.export(self.p, run, dest)
        self.assertFalse(os.path.exists(self.p.responses))
        target = R.export(self.p, run)
        self.assertIn("pilot_exports", target)
        with self.assertRaises(R.RunnerError):
            R.export(self.p, run)

    def test_scorer_reads_an_export(self):
        """End to end with the real score.py, on made-up replies."""
        run = self.api(purpose="study", allow_subset=True, samples=["S15", "S06"])
        self.collect(run, limit=1)
        left = R.pending(self.p, R.load_run(self.p, run))[0][0]
        R.mark_missing(self.p, run, left, 1, 1, "refusal", "synthetic")
        target = R.export(self.p, run)
        self.assertEqual(os.path.dirname(target), self.p.responses)
        out = os.path.join(self.tmp, "scores")
        done = subprocess.run([sys.executable, "-B", os.path.join(E, "score.py"), self.p.responses, out],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        with open(os.path.join(out, "response_scores.csv")) as fh:
            rows = {r["sample_id"]: r for r in csv.DictReader(fh)}
        self.assertEqual(rows[left]["stage1_status"], "missing")
        other = ({"S15", "S06"} - {left}).pop()
        self.assertEqual(rows[other]["stage1_status"], "ok")  # fenced JSON is accepted by the scorer


class CommandLine(Base):
    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = R.main(["--eval-dir", self.eval, *args])
        return code, out.getvalue() + err.getvalue()

    def test_commands(self):
        code, text = self.cli("init", "--purpose", "pilot", "--provider", "ollama", "--model", "fake:1b",
                              "--trials", "1", "--samples", "S15", "--host", self.host,
                              "--context-limit", "50000", "--max-output-tokens", "100", "--run-id", "cli")
        self.assertEqual(code, 0, text)
        for args in (("run",), ("status",), ("verify",), ("export",), ("next",)):
            code, text = self.cli(*args, "--run", "cli")
            self.assertEqual(code, 0, text)
        self.assertEqual(self.cli("status", "--run", "nope")[0], 2)
        code, text = self.cli("init", "--purpose", "pilot", "--provider", "p", "--model", "m",
                              "--model-version", "v", "--interface", "chat", "--confirm-isolation",
                              "--trials", "1", "--samples", "S15", "--run-id", "hand")
        self.assertEqual(code, 0, text)
        self.assertIn("pbcopy", self.cli("next", "--run", "hand")[1])
        self.assertEqual(self.cli("submit", "--run", "hand", "--sample", "S15", "--trial", "1",
                                  "--stage", "1", "--conversation-ref", "c1", "--response-file",
                                  self.reply_file('{"sample_id": "S15"}'))[0], 0)
        self.assertEqual(self.cli("mark-missing", "--run", "hand", "--sample", "S15", "--trial", "1",
                                  "--stage", "2", "--reason", "other")[0], 0)


if __name__ == "__main__":
    unittest.main()
