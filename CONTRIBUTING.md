# Contributing

Useful corrections, clearer explanations, new algorithms and test cases are welcome.

1. Create a branch from `main`.
2. Place a standalone C11 example in the appropriate topic folder. Use a descriptive, nonconflicting filename such as `02_breadth_first_search.c`.
3. Explain the algorithm, input, expected output and time/auxiliary-space complexity in comments or the study notes.
4. Validate input and bounds; release allocated memory before exiting.
5. Run `python3 scripts/check.py` (GCC required). Add a smoke test for a new example where practical.
6. Regenerate the index with `python3 scripts/update-progress.py`.
7. Open a pull request describing the actual change and tests run.

Do not commit compiled executables, secrets, or duplicate practice examples solely to increase file counts. Preserve attribution for any borrowed material. Existing examples may contain incomplete edge-case handling; specific reproducible fixes are welcome.
