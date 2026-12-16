"""Run the same starter quality checks locally and in CI."""

from __future__ import annotations

import subprocess
import sys

CHECKS = (
    ("Ruff lint", ("ruff", "check", ".")),
    ("Ruff format", ("ruff", "format", "--check", ".")),
    ("mypy strict", ("mypy", "src")),
    ("pytest", ("pytest",)),
)


def main() -> int:
    for label, command in CHECKS:
        print(f"\n==> {label}", flush=True)
        result = subprocess.run([sys.executable, "-m", *command], check=False)
        if result.returncode:
            return result.returncode
    print("\nAll quality checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
