"""Local release check: unit tests followed by a Bandit security gate."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def run_stage(name: str, command: list[str]) -> bool:
    print(f"\n{'=' * 52}", flush=True)
    print(f"STAGE: {name}", flush=True)
    print(f"{'=' * 52}", flush=True)
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode != 0:
        print(f"\nFAILED: {name}. Release check stopped.", flush=True)
        return False
    print(f"PASSED: {name}", flush=True)
    return True


def main() -> int:
    if not run_stage(
        "Unit tests", [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]
    ):
        return 1
    # -l includes low-severity findings, including hard-coded credentials.
    if not run_stage(
        "Security scan", [sys.executable, "-m", "bandit", "-r", "app", "-l"]
    ):
        return 1
    print("\nRELEASE CHECK: PASSED. All required checks passed.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
