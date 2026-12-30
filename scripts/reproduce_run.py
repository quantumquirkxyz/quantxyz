"""Run a declared command inside a fresh local virtual environment.

This is a reproducibility helper, not a deployment tool.  It installs the
repository into an isolated environment, verifies the supplied release
manifest, and then executes the command after ``--`` without invoking a shell.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.build_release_manifest import verify_manifest


def _python_in(environment: Path) -> Path:
    executable = "python.exe" if sys.platform == "win32" else "python"
    return environment / ("Scripts" if sys.platform == "win32" else "bin") / executable


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--manifest", type=Path, default=Path("release-manifest.json"))
    parser.add_argument(
        "--extra",
        action="append",
        default=[],
        metavar="NAME",
        help="optional pyproject extra to install; may be supplied more than once",
    )
    parser.add_argument("--keep-environment", action="store_true")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="command after --")
    args = parser.parse_args()
    root = args.root.resolve()
    command = args.command[1:] if args.command and args.command[0] == "--" else args.command
    if not command:
        parser.error("provide a command after --, for example: -- python -m pytest")
    manifest = args.manifest if args.manifest.is_absolute() else root / args.manifest
    errors = verify_manifest(root, manifest)
    if errors:
        print("manifest verification failed:", file=sys.stderr)
        print("\n".join(errors), file=sys.stderr)
        return 1

    if args.keep_environment:
        temporary_path = Path(tempfile.mkdtemp(prefix="quantxyz-reproduction-"))
        temporary = None
    else:
        temporary_context = tempfile.TemporaryDirectory(prefix="quantxyz-reproduction-")
        temporary_path = Path(temporary_context.name)
        temporary = temporary_context
    environment = temporary_path / "venv"
    try:
        venv.EnvBuilder(with_pip=True, clear=True).create(environment)
        python = _python_in(environment)
        package = "."
        if args.extra:
            package = f".[{','.join(args.extra)}]"
        subprocess.run(
            [
                str(python),
                "-m",
                "pip",
                "install",
                "--disable-pip-version-check",
                "-e",
                package,
            ],
            cwd=root,
            check=True,
        )
        environment_variables = os.environ.copy()
        environment_variables["PATH"] = (
            f"{python.parent}{os.pathsep}{environment_variables.get('PATH', '')}"
        )
        result = subprocess.run(command, cwd=root, env=environment_variables, check=False)
        return result.returncode
    finally:
        if args.keep_environment:
            print(f"reproduction environment retained at {environment}")
        elif temporary is not None:
            temporary.cleanup()


if __name__ == "__main__":
    raise SystemExit(main())
