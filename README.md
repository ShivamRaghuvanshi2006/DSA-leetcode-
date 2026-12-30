# DSA LeetCode Solutions

A personal archive of LeetCode solutions, organized into one folder per problem by problem ID and title. It is used to practise data structures and algorithms, revisit approaches, and prepare for technical interviews.

## Snapshot

| Metric | Count |
|---|---:|
| Problem folders | 771 |
| Folders with a solution file | 750 |
| Folders with only a README (no solution yet) | 21 |
| Solution files | 762 |
| Python / Java / SQL / C++ / JavaScript files | 604 / 104 / 36 / 14 / 4 |

Exact counts can be reproduced with `python scripts/validate_solutions.py`.

## Structure

```text
<problem-id>-<problem-name>/
  README.md          # problem statement and examples (imported from LeetCode via LeetSync)
  <solution-file>    # implementation in Python, Java, SQL, C++, or JavaScript
```

Example: `1-two-sum/README.md` and `1-two-sum/two-sum.py`.

The language depends on the problem. Some folders currently contain only the problem README; these are reported as warnings by the validator.

## Validate the archive

No third-party packages are needed; Python 3.8+ is enough.

```bash
python scripts/validate_solutions.py
python scripts/validate_solutions.py --strict   # also fail on folders without a solution
python -m unittest discover -s tests -v
```

The validator checks folder naming, duplicate problem IDs, README presence, non-empty solution files, unexpected nested folders, and Python syntax. GitHub Actions runs it with the unit tests on every push and pull request.

## Running solutions

Files are written in LeetCode's expected format. Many rely on LeetCode-provided types such as `TreeNode` or `ListNode` and are not standalone programs. To run one locally, add a small driver and the required type definitions, or paste the solution into the corresponding LeetCode problem.

```bash
python 1-two-sum/two-sum.py   # only works if that file has a local driver
```

## Contributing

This is a personal practice archive, but corrections to a solution are welcome. Open an issue or pull request that names the problem and explains the failing case.

## License

MIT License. See [LICENSE](LICENSE) for details.
