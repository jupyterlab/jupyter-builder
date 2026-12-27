"""A Jupyter-aware wrapper for the yarn package manager."""

# Copyright (c) Jupyter Development Team.
# Distributed under the terms of the Modified BSD License.

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from shutil import which

from ._dedupe import keep_fewer_versions

HERE = str(Path(__file__).resolve().parent)
YARN_PATH = str(Path(__file__).resolve().parent / "yarn.js")
FEWER_HIGHEST = "fewerHighest"
# Yarn fixes the merge conflicts of a lockfile with this marker on install (YN0048).
_MERGE_CONFLICT_MARKER = "<<<<<<<"


def _which_node_js(env: dict[str, str] | None = None) -> str:
    """Get the full path to Node.js executable.

    Parameters
    ----------
    env: dict, optional
        The environment variables, defaults to `os.environ`.

    """
    env = env or os.environ  # type:ignore[assignment]
    path = env.get("PATH") or os.defpath  # type:ignore[union-attr]
    command_with_path = which("node", path=path)

    # Allow nodejs as an alias to node.
    if not command_with_path:
        command_with_path = which("nodejs", path=path)

    if not command_with_path:
        msg = (
            "Please install Node.js and npm before continuing installation. "
            "You may be able to install Node.js from your package manager, "
            "from conda, or directly from the Node.js website "
            "(https://nodejs.org)."
        )
        raise ValueError(msg)
    # Return the path as found on PATH, without resolving symlinks: version
    # managers such as Volta install `node` as a symlink to a dispatcher
    # binary that selects the tool from the name it is invoked under, so the
    # dispatch only works when the command keeps the `node` name.
    return command_with_path


def _execvp_node(argv: list[str]) -> None:
    """Execute node, using Popen on Windows due to Python bug #9148."""
    cmd = _which_node_js()
    if os.name == "nt":
        import signal  # noqa: PLC0415

        p = subprocess.Popen([cmd, *argv[1:]])  # noqa: S603
        # Don't raise KeyboardInterrupt in the parent process.
        # Set this after spawning, to avoid subprocess inheriting handler.
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        p.wait()
        sys.exit(p.returncode)
    else:
        os.execvp(cmd, argv)  # noqa: S606


def _split_strategy(args: list[str]) -> tuple[str | None, list[str]]:
    """Take the ``--strategy`` option out of the arguments of ``yarn dedupe``."""
    strategy = None
    rest = []
    args_iter = iter(args)
    for arg in args_iter:
        if arg in {"-s", "--strategy"}:
            strategy = next(args_iter, None)
        elif arg.startswith("--strategy="):
            strategy = arg.removeprefix("--strategy=")
        else:
            rest.append(arg)
    return strategy, rest


def _has_patterns(args: list[str]) -> bool:
    """Return whether the arguments of ``yarn dedupe`` include package patterns."""
    previous = ""
    for arg in args:
        # `--mode` is the only option left that takes a separate value.
        if not arg.startswith("-") and previous != "--mode":
            return True
        previous = arg
    return False


def _find_unknown_option(args: list[str]) -> str | None:
    """Return the first option that ``dedupe --strategy fewerHighest`` does not take."""
    for arg in args:
        known = arg in {"-c", "--check", "--json", "--mode"} or arg.startswith("--mode=")
        if arg.startswith("-") and not known:
            return arg
    return None


def _find_lockfile(start: Path) -> Path | None:
    """Find the lockfile of the project, as Yarn does."""
    for folder in (start, *start.parents):
        lockfile = folder / "yarn.lock"
        if lockfile.is_file():
            return lockfile
    return None


def _dedupe_fewer_highest(args: list[str]) -> int:
    """Keep fewer versions in the lockfile, then install, until no range moves.

    With ``--check``, return 1 when a range would move or the lockfile has merge
    conflict markers, without running Yarn.
    """
    if _has_patterns(args):
        sys.stderr.write(f"jlpm: dedupe --strategy {FEWER_HIGHEST} takes no patterns\n")
        return 1
    unknown = _find_unknown_option(args)
    if unknown is not None:
        sys.stderr.write(
            f"jlpm: dedupe --strategy {FEWER_HIGHEST} takes --check, --json and --mode,"
            f" but not {unknown}\n",
        )
        return 1
    check = "-c" in args or "--check" in args
    as_json = "--json" in args
    installed = False
    while True:
        lockfile = _find_lockfile(Path.cwd())
        moves: list[tuple[str, str, str]] = []
        if lockfile is not None and _MERGE_CONFLICT_MARKER in lockfile.read_text(encoding="utf-8"):
            if check:
                sys.stderr.write(
                    f"jlpm: {lockfile} has merge conflict markers; run jlpm install to fix them\n",
                )
                return 1
            # Yarn cannot fix the conflicts once the pass has sorted the marker lines as entries.
            sys.stderr.write(
                f"jlpm: {lockfile} has merge conflict markers; installing to fix them first\n",
            )
        elif lockfile is not None:
            moves = _move_ranges(lockfile, write=not check, as_json=as_json)
        if check:
            return 1 if moves else 0
        if installed and not moves:
            return 0
        # The install drops the entries that no range uses any more, so more ranges can move.
        # On CI, `yarn install` requires `--no-immutable` to change the lockfile.
        command = [_which_node_js(), YARN_PATH, "install", "--no-immutable", *args]
        code = subprocess.run(command, check=False).returncode  # noqa: S603
        if code != 0:
            return code
        installed = True


def _move_ranges(lockfile: Path, write: bool, as_json: bool) -> list[tuple[str, str, str]]:
    """Print the ranges that move to keep fewer versions, and write the lockfile."""
    content = lockfile.read_bytes()
    text, moves = keep_fewer_versions(content.decode("utf-8"))
    for descriptor, current, updated in moves:
        if as_json:
            # The keys and the separators of `yarn dedupe --json`.
            move = {
                "descriptor": descriptor,
                "currentResolution": current,
                "updatedResolution": updated,
            }
            sys.stdout.write(json.dumps(move, separators=(",", ":")) + "\n")
        else:
            sys.stdout.write(f"{descriptor} can be deduped from {current} to {updated}\n")
    # Print before the output of Yarn.
    sys.stdout.flush()
    if write and moves:
        # Keep the line endings of the lockfile, as Yarn does.
        newline = "\r\n" if b"\r\n" in content else "\n"
        lockfile.write_text(text, encoding="utf-8", newline=newline)
    return moves


def main(argv: list[str] | None = None) -> None:
    """Run node and return the result."""
    # Make sure node is available.
    argv = argv or sys.argv[1:]
    # Disable Yarn telemetry by default for jlpm
    os.environ.setdefault("YARN_ENABLE_TELEMETRY", "0")
    if argv[:1] == ["dedupe"]:
        strategy, dedupe_args = _split_strategy(argv[1:])
        if strategy == FEWER_HIGHEST:
            sys.exit(_dedupe_fewer_highest(dedupe_args))
    _execvp_node(["node", YARN_PATH, *argv])


if __name__ == "__main__":
    main()
