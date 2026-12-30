#!/usr/bin/env python3
"""Validate the LeetCode solutions archive.

Checks every top-level problem folder for:
  * a valid `<id>-<slug>` name and unique numeric ID
  * a non-empty README.md
  * non-empty solution files from a known language set
  * valid Python syntax for .py solutions

Folders with no solution are reported as warnings. Pass --strict to make
warnings fail the run.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

PROBLEM_DIR = re.compile(r"^(?P<id>\d+)-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)$")
IGNORED_DIRS = {"scripts", "tests", "docs", "data", "node_modules"}
LANGUAGE_BY_SUFFIX = {
    ".py": "Python",
    ".java": "Java",
    ".cpp": "C++",
    ".cc": "C++",
    ".c": "C",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".sql": "SQL",
    ".go": "Go",
    ".rs": "Rust",
    ".kt": "Kotlin",
}


def validate(root: Path, strict: bool = False) -> dict:
    root = Path(root)
    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: dict[int, str] = {}
    languages: Counter[str] = Counter()
    problem_dirs = []
    solution_files = 0

    entries = sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith("."))
    for folder in entries:
        if folder.name in IGNORED_DIRS:
            continue
        match = PROBLEM_DIR.match(folder.name)
        if not match:
            errors.append(f"{folder.name}: folder name is not <id>-<slug>")
            continue
        problem_id = int(match.group("id"))
        if problem_id in seen_ids:
            errors.append(f"{folder.name}: duplicate problem id {problem_id} (also {seen_ids[problem_id]})")
        else:
            seen_ids[problem_id] = folder.name
        problem_dirs.append(folder)

        readme = folder / "README.md"
        if not readme.is_file():
            errors.append(f"{folder.name}: missing README.md")
        elif not readme.read_text(encoding="utf-8", errors="replace").strip():
            errors.append(f"{folder.name}: empty README.md")

        found_in_folder = 0
        for item in sorted(folder.iterdir()):
            if item.is_dir():
                errors.append(f"{folder.name}/{item.name}: unexpected nested directory")
                continue
            if item.name == "README.md":
                continue
            suffix = item.suffix.lower()
            language = LANGUAGE_BY_SUFFIX.get(suffix)
            if language is None:
                if not item.name.startswith("."):
                    warnings.append(f"{folder.name}/{item.name}: unrecognized file type")
                continue
            found_in_folder += 1
            solution_files += 1
            languages[language] += 1
            try:
                text = item.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                errors.append(f"{folder.name}/{item.name}: not valid UTF-8")
                continue
            if not text.strip():
                errors.append(f"{folder.name}/{item.name}: empty solution file")
                continue
            if suffix == ".py":
                try:
                    compile(text, f"{folder.name}/{item.name}", "exec")
                except SyntaxError as exc:
                    errors.append(f"{folder.name}/{item.name}: Python syntax error at line {exc.lineno}: {exc.msg}")
        if found_in_folder == 0:
            warnings.append(f"{folder.name}: no solution file")

    if strict and warnings:
        errors.extend(f"strict: {w}" for w in warnings)

    return {
        "root": str(root),
        "problem_dirs": len(problem_dirs),
        "solution_files": solution_files,
        "languages": dict(sorted(languages.items(), key=lambda kv: (-kv[1], kv[0]))),
        "errors": errors,
        "warnings": warnings,
        "ok": not errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="repository root (default: current directory)")
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args(argv)

    report = validate(Path(args.root), strict=args.strict)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Problem folders: {report['problem_dirs']}")
        print(f"Solution files: {report['solution_files']}")
        print("Languages: " + ", ".join(f"{k} {v}" for k, v in report["languages"].items()))
        for warning in report["warnings"]:
            print(f"WARNING {warning}")
        for error in report["errors"]:
            print(f"ERROR {error}")
        print("OK" if report["ok"] else f"FAILED with {len(report['errors'])} error(s)")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
