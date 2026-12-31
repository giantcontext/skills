#!/usr/bin/env python3
"""Checks each skill in skills/. Prints the problems and exits 1 if there are any.

Run from anywhere: python3 ci/check_skills.py

The three lists beside this file are written from the server's own routes on
each release: tools.txt is every tool the server serves, ask-before.txt every
one that sends, publishes or has no undo, and never.txt every one no skill may
name.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = set((ROOT / "ci/tools.txt").read_text().split())
PREFIX = "giantcontext:"

ASK_BEFORE = set((ROOT / "ci/ask-before.txt").read_text().split())
NEVER = set((ROOT / "ci/never.txt").read_text().split())

UUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
DATE = re.compile(r"\b20\d\d-\d\d-\d\d\b")
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip("\"'")
    return fields


def check(folder, readme):
    problems = []
    skill = folder / "SKILL.md"
    if not skill.exists():
        return ["no SKILL.md"]
    text = skill.read_text()
    fields = frontmatter(text)
    if fields is None:
        return ["no frontmatter"]

    name = fields.get("name", "")
    if name != folder.name:
        problems.append(f"name '{name}' differs from the folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        problems.append("name needs lowercase letters, digits and hyphens, 64 at most")
    if name != "giant-context" and not name.startswith("giant-context-"):
        problems.append("name doesn't start with 'giant-context-'")
    if "claude" in name or "anthropic" in name:
        problems.append("name holds a reserved word")

    description = fields.get("description", "")
    if not description or len(description) > 1024:
        problems.append(f"description has {len(description)} characters (1 to 1024)")
    if re.search(r"[<>]", description):
        problems.append("description has an angle bracket")
    if "Use when" not in description:
        problems.append("description doesn't say 'Use when'")
    if re.search(r"\b(I|you|your|we|our)\b", description):
        problems.append("description isn't in the third person")
    if ": " in description:
        problems.append("description holds ': ', which breaks unquoted YAML")

    if len(text.splitlines()) >= 500:
        problems.append("SKILL.md has 500 lines or more")

    named = set()
    for path in sorted(folder.rglob("*")):
        if not path.is_file():
            continue
        where = path.relative_to(folder)
        if len(where.parts) > 2:
            problems.append(f"{where} sits more than one level down")
        if path.suffix != ".md":
            continue
        body = path.read_text()
        for tool in re.findall(re.escape(PREFIX) + r"(\w+)", body):
            if tool == "toolName":
                continue
            named.add(tool)
            if tool not in TOOLS:
                problems.append(f"{where}: no such tool, {tool}")
        for word in set(re.findall(r"`(\w+)`", body)) & TOOLS:
            problems.append(f"{where}: {word} is written without {PREFIX}")
        if UUID.search(body):
            problems.append(f"{where}: holds an id")
        if DATE.search(body):
            problems.append(f"{where}: holds a date")
        for link in LINK.findall(body):
            if "://" not in link and not (path.parent / link).exists():
                problems.append(f"{where}: broken link, {link}")

    for tool in sorted(named & NEVER):
        problems.append(f"names {tool}, which deletes for good")
    if named & ASK_BEFORE and not re.search(r"^## Ask ", text, re.M):
        problems.append("uses " + ", ".join(sorted(named & ASK_BEFORE)) + " and has no '## Ask' section")

    evals = ROOT / "evals" / f"{folder.name}.json"
    try:
        tasks = json.loads(evals.read_text())
        good = [t for t in tasks if t.get("query") and t.get("expected_behavior")]
        if len(good) < 3:
            problems.append(f"{len(good)} complete test tasks, 3 needed")
        for task in tasks:
            for given in task.get("files", []):
                if not (ROOT / given).is_file():
                    problems.append(f"a test task hands over {given}, which isn't there")
    except (OSError, ValueError) as error:
        problems.append(f"test tasks: {error}")

    if f"skills/{folder.name}/SKILL.md" not in readme:
        problems.append("missing from the README's table")
    return problems


def main():
    readme = (ROOT / "README.md").read_text()
    folders = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    bad = 0
    for folder in folders:
        problems = check(folder, readme)
        bad += bool(problems)
        print(("FAIL " if problems else "ok   ") + folder.name)
        for problem in problems:
            print("     " + problem)
    print(f"{len(folders)} skills, {bad} with problems")
    return 1 if bad or not folders else 0


if __name__ == "__main__":
    sys.exit(main())
