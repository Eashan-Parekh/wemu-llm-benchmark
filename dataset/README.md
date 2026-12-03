# Microarchitectural Weird Machine Artifact Dataset

## Overview
This dataset organizes ELF artifacts and available source-code and disassembly representations from the Flexo and GITM frameworks.

## Dataset contents
- : portable catalog of 25 ELF artifact records, including framework, operation, binary path, and verification status.
- : maps artifacts and shared support files to their included representations.
- : catalog enriched with binary metadata and SHA-256 hashes.
- : ELF metadata and SHA-256 hashes for the original repository binaries.
- : inventory of source, disassembly, and support files.
- : summary counts for the dataset.
- : copied ELF binaries, organized by framework.
- : copied source, disassembly, and support files, preserving their original directory structure.
-  and : original repository inventory and binary metadata records.

## Coverage
- 25 ELF files: 17 Flexo and 8 GITM.
- 23 artifacts have a separately cataloged disassembly.
- 6 artifacts have conservatively associated source files.
- 20 artifacts are marked as passing active emulator tests.
- 33 representation and support files are included.

## Verification and limitations
The  status means the artifact passed the active test(s) recorded for it in the WeMu emulator test suite. It does not establish native physical-CPU execution or independent reproduction on hardware. Test coverage varies by artifact; a pass should not be interpreted as exhaustive validation.

The 25 ELF files are local binary records, not necessarily 25 distinct or independently confirmed weird machines. Some entries are auxiliary, disabled, untested, or lack an identified emulator wrapper. Consult the catalog status and notes.

Source associations are conservative links based on the repository file organization and naming. They do not independently prove that a source file produced a particular binary. Shared headers and support files are labeled separately.

Two cataloged binaries currently lack their own separate disassembly files:  and . Nearby disassembly files were not assigned to them without evidence that they describe those exact binaries.

All binary paths in the release catalog and representation paths in the release mapping are relative to this dataset directory.

## Suggested use
The artifacts can support exploratory LLM evaluations under different information conditions: binary-only, binary plus disassembly, and source plus binary. Keep these conditions separate and record the exact inputs and test procedures used.
