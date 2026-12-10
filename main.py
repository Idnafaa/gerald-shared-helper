"""Emit a single 3 A.M. refactor commit message as entry.txt."""

import os
from pathlib import Path

# Billing, login and search now share one helper. It works
# beautifully. The worrying part is the signature it added.
LINE = (
    "refactor: taught billing, login, and search to share one helper; "
    "it works beautifully and has started signing its work 'Gerald'."
)


def target_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.getenv(name)
        if chosen:
            return Path(chosen)
    return Path("/output")


def run() -> None:
    folder = target_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    run()
