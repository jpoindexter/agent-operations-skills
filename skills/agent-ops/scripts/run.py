#!/usr/bin/env python3
"""Read one reviewed job from this checkout. No network, model calls or dispatch."""
import argparse
import json
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]


def jobs():
    return {folder.name[5:]: folder / "SKILL.md"
            for folder in sorted(SKILLS.glob("aops-*"))
            if folder.is_dir() and not folder.is_symlink()}


def card(path):
    if path.is_symlink():
        raise ValueError(f"Unexpected linked document: {path}")
    text = path.read_text(encoding="utf-8")
    top, *parts = text.split("\n## ")
    sections = dict(p.strip().split("\n", 1) for p in parts)
    steps = sections["Procedure"].strip().splitlines()
    if not steps or not all(line.startswith(f"{i}. ") for i, line in enumerate(steps, 1)):
        raise ValueError(f"Invalid procedure: {path}")
    _, heading, scope = top.strip().rsplit("\n\n", 2)
    return {
        "id": path.parent.name,
        "title": heading.removeprefix("# "),
        "scope": scope,
        "mode": "Advisory only. Use the return instruction within current authority. Design checks are not live actions.",
        "design_checks": [line.partition(". ")[2] for line in steps],
        "return": sections["Return"].strip(),
        "counterexample": sections["Failure to catch"].strip(),
        "sources": sections["Sources"].strip(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", nargs="?", help="Short job name. Omit to list jobs.")
    parser.add_argument("--find", metavar="WORDS", help="List jobs matching all terms in their name, title or description")
    parser.add_argument("--studio", action="store_true", help="Print one JSON instruction card")
    args = parser.parse_args()
    choices = jobs()
    if args.find is not None and (args.job or args.studio or not args.find.strip()):
        parser.error("--find needs search words and cannot be combined with a job or --studio")
    if not args.job and not args.studio:
        terms = (args.find or "").casefold().split()
        matches = 0
        for name, path in choices.items():
            title = card(path)["title"]
            description = path.read_text().split("---", 2)[1]
            if all(word in f"{name} {title} {description}".casefold() for word in terms):
                print(f"{name:22} {title}")
                matches += 1
        if not matches:
            parser.error("No job matched all terms. Try fewer words.")
        return
    if args.job:
        args.job = args.job.removeprefix("$").removeprefix("aops-")
    if args.job not in choices:
        parser.error("Choose one of " + ", ".join(choices))
    path = choices[args.job]
    result = card(path)
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.studio else path.read_text().strip())


if __name__ == "__main__":
    main()
