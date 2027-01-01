# AGENTS.md

Rules for everyone (humans and agents) working in this repository:

- **No comments in the code.** Do not write `#` comments in
  source or test files. Code must be self-explanatory through naming and
  structure. Docstrings on public classes and functions are acceptable.
- **No file over 300 LOC.** No file in the repository may exceed 300 lines.
  Split large files into smaller modules instead of letting them grow.
- **Unit tests with every feature and fix.** Every feature and every fix must
  come with unit tests in the same change. Run tests with:
  `python3 -m unittest discover -s captionstransformer/tests`
- **Over 80% coverage on modified files.** Unit test coverage must stay above
  80% on every modified file. Add tests for any modified file that falls
  below the threshold.
- **Pin every dependency for reproducible builds.** All packages must be
  pinned, whether through a lockfile or by referencing an immutable version
  (e.g. a commit SHA). This applies to code dependencies, tooling, and
  CI/CD workflow actions alike, so that every build and run is reproducible.
