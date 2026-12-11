"""Deterministic entry generator for the make.fun 'The 3 A.M. Refactor Commit Message, in One Line' contest.

Reads the competition line from ``line.txt`` located beside this script and writes
an identical, world-readable ``entry.txt`` into the configured output directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Prefer a non-empty MAKEFUN_OUTPUT_DIR override; otherwise fall back to /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the co-located line.txt verbatim into the output directory as entry.txt."""
    # Resolve line.txt relative to this script so invocation works from any working directory.
    source = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy bytes verbatim for deterministic UTF-8 output with world-readable 0644 permissions.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
