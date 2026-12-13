#!/usr/bin/env python3
"""Materialize the base and exactly one language profile."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent


def inventory(folder):
    return {
        p.relative_to(folder): p
        for p in sorted(folder.rglob("*"))
        if p.is_file() and p.name != ".DS_Store"
    }


def plan(profile):
    files = inventory(ROOT / "base")
    if profile != "none":
        overlay = inventory(ROOT / "profiles" / profile)
        if Path("PROFILE.md") not in overlay:
            raise ValueError(f"{profile}: missing PROFILE.md")
        overlap = files.keys() & overlay.keys()
        if overlap:
            raise ValueError(f"Profile paths conflict with base: {sorted(map(str, overlap))}")
        files.update(overlay)
    return files


def write_project(destination, files, name):
    if destination.is_symlink() or (
        destination.exists() and (not destination.is_dir() or any(destination.iterdir()))
    ):
        raise ValueError("Choose a new or empty directory (not a symlink).")
    destination.mkdir(exist_ok=True)
    for relative, source in files.items():
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if relative == Path("README.md"):
            target.write_text(
                source.read_text(encoding="utf-8").replace("@PROJECT_NAME@", name),
                encoding="utf-8",
            )
        elif relative == Path(".gitignore"):
            extra = files.get(Path(".gitignore-profile"))
            target.write_text(
                source.read_text(encoding="utf-8")
                + (extra.read_text(encoding="utf-8") if extra else ""),
                encoding="utf-8",
            )
        elif relative != Path(".gitignore-profile"):
            shutil.copyfile(source, target)


def main():
    profiles = sorted(
        p.name for p in (ROOT / "profiles").iterdir()
        if p.is_dir() and (p / "PROFILE.md").is_file()
    )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--profile", choices=["none", *profiles], required=True)
    parser.add_argument("--name")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    destination = args.destination.expanduser().absolute()
    name = args.name if args.name is not None else destination.name
    if not name.strip() or any(ord(char) < 32 or ord(char) == 127 for char in name):
        parser.error("Project name must be nonempty and on one line.")
    try:
        files = plan(args.profile)
        if args.dry_run:
            print(f"{destination} ({args.profile})")
            for path in sorted(files):
                if path != Path(".gitignore-profile"):
                    print(path)
        else:
            write_project(destination, files, name)
            print(f"Created {destination} ({args.profile})")
    except (OSError, ValueError) as error:
        print(f"setup: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
