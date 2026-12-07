"""Install the standalone adoption guide at a Git worktree root."""

import argparse
import os
from pathlib import Path
import subprocess
import tempfile

GUIDE = "PROJECT-ADOPTION.md"


def install(target: Path) -> str:
    root = target.resolve()
    git = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
    )
    if git.returncode or Path(git.stdout.rstrip("\n")).resolve() != root:
        raise ValueError(f"Use the root of a Git worktree: {target}")

    guide = Path(__file__).with_name(GUIDE).read_bytes()
    with tempfile.TemporaryDirectory(dir=root) as scratch:
        draft = Path(scratch) / GUIDE
        draft.write_bytes(guide)
        try:
            os.link(draft, root / GUIDE)
        except FileExistsError:
            return f"Kept existing {GUIDE}"
    return f"Installed {GUIDE}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    try:
        print(install(args.target))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
