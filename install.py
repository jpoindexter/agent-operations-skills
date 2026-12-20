#!/usr/bin/env python3
"""Link local Agent Operations skills into Codex, or remove only our links."""
import argparse
import os
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--remove", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    source = Path(__file__).resolve().parent / "skills"
    home = Path(os.environ.get("CODEX_HOME") or "~/.codex").expanduser() / "skills"
    pending = []
    for folder in [source / "agent-ops", *sorted(source.glob("aops-*"))]:
        if folder.is_symlink() or not (folder / "SKILL.md").is_file():
            raise SystemExit(f"Invalid skill: {folder}")
        dest = home / folder.name
        owned = dest.is_symlink() and Path(os.readlink(dest)) == folder
        if args.remove:
            if owned:
                pending.append((folder, dest))
        elif not owned:
            if dest.exists() or dest.is_symlink():
                raise SystemExit(f"Already present, left untouched: {dest}")
            pending.append((folder, dest))
    if args.dry_run:
        for _, dest in pending:
            print("remove" if args.remove else "link", dest)
        return
    if pending and not args.remove:
        home.mkdir(parents=True, exist_ok=True)
    for folder, dest in pending:
        if args.remove:
            if dest.is_symlink() and Path(os.readlink(dest)) == folder:
                dest.unlink()
        else:
            dest.symlink_to(folder, target_is_directory=True)
    print(len(pending), "skill links changed")


if __name__ == "__main__":
    main()
