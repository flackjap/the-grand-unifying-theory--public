# Linux replay of the F1, H1 and I1 regression suite, 2027-01-01

NUMERICAL_OBSERVATION. On Linux x86-64 with GCC 14.2.0, `replay_f1_h1_i1_fixed_tqli --check` passed 65 of its 82 checks and failed 17. This reproduces the tally that the main README reported from an earlier review without a stored log. The reference platform is Apple Clang 21 on macOS arm64, where all 82 pass.

Eleven failures are printed values that differ in the last digits. Six check how the preserved defective `tqli` routine behaves, five against an exact value and one against a range.

| File | What it is |
|---|---|
| `env.txt` | System, compiler, C library, commit, command and exit codes |
| `build.txt` | Compiler command with flags |
| `replay.txt` | Full output |
| `run.sh` | The script that ran inside the container |

The run used the `debian:trixie` image for `linux/amd64` in Docker on an Apple silicon Mac, so the x86-64 processor was emulated. `/src` held `Makefile`, `sim` and `data/antigravity` from the commit in `env.txt`. No check, threshold or source file was changed. An operator made this run, and nobody has reviewed it independently. It concerns the portability of old code and says nothing about the physics.
