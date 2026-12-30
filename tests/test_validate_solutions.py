import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import validate_solutions  # noqa: E402


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class ValidateSolutionsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_repository_passes_and_counts_languages(self):
        write(self.root / "1-two-sum" / "README.md", "<h2>Two Sum</h2>")
        write(self.root / "1-two-sum" / "two-sum.py", "class Solution:\n    pass\n")
        write(self.root / "2-add-two-numbers" / "README.md", "Add Two Numbers")
        write(self.root / "2-add-two-numbers" / "add-two-numbers.java", "class Solution {}\n")
        write(self.root / "README.md", "# Archive\n")

        report = validate_solutions.validate(self.root)
        self.assertTrue(report["ok"], report["errors"])
        self.assertEqual(report["problem_dirs"], 2)
        self.assertEqual(report["solution_files"], 2)
        self.assertEqual(report["languages"], {"Java": 1, "Python": 1})

    def test_empty_problem_folder_is_a_warning(self):
        write(self.root / "1-two-sum" / "README.md", "Two Sum")
        report = validate_solutions.validate(self.root)
        self.assertTrue(report["ok"])
        self.assertEqual(report["warnings"], ["1-two-sum: no solution file"])
        self.assertFalse(validate_solutions.validate(self.root, strict=True)["ok"])

    def test_bad_folder_name_duplicate_id_and_missing_readme(self):
        write(self.root / "1-two-sum" / "README.md", "ok")
        write(self.root / "1-two-sum" / "two-sum.py", "pass\n")
        write(self.root / "01-another" / "README.md", "duplicate numeric id")
        write(self.root / "3-no-readme" / "solution.py", "pass\n")
        write(self.root / "Not A Problem" / "README.md", "bad name")
        write(self.root / "scripts" / "tool.py", "pass\n")
        write(self.root / "tests" / "test_tool.py", "pass\n")
        report = validate_solutions.validate(self.root)
        self.assertFalse(report["ok"])
        joined = "\n".join(report["errors"])
        self.assertIn("duplicate problem id", joined)
        self.assertIn("3-no-readme: missing README.md", joined)
        self.assertIn("Not A Problem: folder name is not", joined)

    def test_empty_solution_and_python_syntax_error_fail(self):
        write(self.root / "1-two-sum" / "README.md", "ok")
        write(self.root / "1-two-sum" / "two-sum.py", "def broken(:\n")
        write(self.root / "2-empty" / "README.md", "ok")
        write(self.root / "2-empty" / "empty.py", "   \n")
        report = validate_solutions.validate(self.root)
        joined = "\n".join(report["errors"])
        self.assertIn("Python syntax error", joined)
        self.assertIn("empty solution file", joined)

    def test_unexpected_nested_directory_fails(self):
        write(self.root / "1-two-sum" / "README.md", "ok")
        write(self.root / "1-two-sum" / "nested" / "two-sum.py", "pass\n")
        report = validate_solutions.validate(self.root)
        self.assertIn("1-two-sum/nested: unexpected nested directory", "\n".join(report["errors"]))


if __name__ == "__main__":
    unittest.main()
