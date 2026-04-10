#!/usr/bin/env python3
"""
Scaffold ToM files into a target workspace.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Initialize ToM files in a workspace.")
    parser.add_argument("--workspace", required=True, help="Target workspace path.")
    parser.add_argument(
        "--target-dir",
        default=".tom",
        help="Directory created inside the workspace. Default: .tom",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skill_dir = Path(__file__).resolve().parent.parent
    template_dir = skill_dir / "assets" / "templates"
    workspace = Path(args.workspace).resolve()
    target_dir = workspace / args.target_dir

    if not workspace.exists():
        print(f"[ERROR] Workspace does not exist: {workspace}")
        return 1

    target_dir.mkdir(parents=True, exist_ok=True)
    created = []
    skipped = []

    for source in sorted(template_dir.iterdir()):
        destination = target_dir / source.name
        if destination.exists() and not args.force:
            skipped.append(destination)
            continue
        shutil.copy2(source, destination)
        created.append(destination)

    print(f"[OK] Initialized ToM files in: {target_dir}")
    if created:
        print("Created or updated:")
        for path in created:
            print(f"  - {path}")
    if skipped:
        print("Skipped existing files:")
        for path in skipped:
            print(f"  - {path}")
        print("Use --force to overwrite skipped files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
