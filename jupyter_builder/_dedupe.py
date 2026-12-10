"""Reduce the number of versions that a Yarn lockfile holds for each package."""

# Copyright (c) Jupyter Development Team.
# Distributed under the terms of the Modified BSD License.

from __future__ import annotations

import json
from dataclasses import dataclass
from functools import cmp_to_key

from .jupyterlab_semver import compare, parse, satisfies, valid_range

# Yarn writes a longer key as a YAML explicit key (`? "key"` then `:`).
_MAX_INLINE_KEY_LENGTH = 1024


@dataclass(eq=False)
class _Entry:
    """A top-level entry of the lockfile."""

    key: str
    key_lines: str
    body: str

    def get(self, name: str) -> str:
        """Return the value of a top-level field of the entry."""
        prefix = f"  {name}: "
        for line in self.body.splitlines():
            if line.startswith(prefix):
                return _load_string(line.removeprefix(prefix))
        return ""


@dataclass(eq=False)
class _LockedVersion:
    """A locked version of an npm package and the ranges that resolve to it."""

    entry: _Entry
    version: str
    ranges: list[str]


@dataclass(eq=False)
class _Request:
    """A range of a package and the locked version that it resolves to now."""

    version_range: str
    current: _LockedVersion


def keep_fewer_versions(text: str) -> tuple[str, list[str]]:
    """Resolve the ranges of each package to as few locked versions as possible.

    This is the ``fewerHighest`` strategy of yarn-berry-deduplicate. For
    example, when ``semver@npm:7.8.5`` is locked to 7.8.5 and
    ``semver@npm:^7.5.2`` to 7.8.6, both ranges get 7.8.5 and 7.8.6 leaves
    the lockfile.

    Parameters
    ----------
    text : str
        The content of a ``yarn.lock`` file written by Yarn 2 or later.

    Returns
    -------
    tuple[str, list[str]]
        The new content of the lockfile, and one line for each range that
        resolves to another version. The content is ``text`` itself when
        no range changes.

    """
    header, entries = _parse_lockfile(text)
    removed: set[_Entry] = set()
    added: list[_Entry] = []
    moves: list[str] = []
    for name, versions in _group_versions(entries).items():
        targets = _choose_targets(versions)
        if targets is None:
            continue
        ranges: dict[_LockedVersion, list[str]] = {}
        for request, target in targets:
            ranges.setdefault(target, []).append(request.version_range)
            if target is not request.current:
                moves.append(
                    f"{name}@npm:{request.version_range} can be deduped"
                    f" from {name}@npm:{request.current.version} to {name}@npm:{target.version}",
                )
        removed.update(locked.entry for locked in versions)
        for target, target_ranges in ranges.items():
            key = ", ".join(f"{name}@npm:{r}" for r in sorted(set(target_ranges)))
            added.append(_Entry(key, _format_key(key), target.entry.body))

    if not moves:
        return text, moves
    kept = [entry for entry in entries if entry not in removed]
    return _format_lockfile(header, kept + added), moves


def _group_versions(entries: list[_Entry]) -> dict[str, list[_LockedVersion]]:
    """Group the locked versions by package.

    Packages with fewer than two versions are left out, and so are packages
    with an entry that is not a plain npm version.
    """
    packages: dict[str, list[_LockedVersion]] = {}
    skipped: set[str] = set()
    for entry in entries:
        if entry.key == "__metadata":
            continue
        name, resolved = _parse_descriptor(entry.get("resolution"))
        descriptors = [_parse_descriptor(d.strip()) for d in entry.key.split(",")]
        # Patches, aliases and workspaces do not have plain semver ranges.
        is_plain = parse(resolved, False) is not None and all(  # type: ignore[no-untyped-call]
            d_name == name and valid_range(d_range, False) is not None  # type: ignore[no-untyped-call]
            for d_name, d_range in descriptors
        )
        if not is_plain:
            skipped.add(name)
            continue
        ranges = [d_range for _, d_range in descriptors]
        locked = _LockedVersion(entry, entry.get("version"), ranges)
        packages.setdefault(name, []).append(locked)
    return {
        name: versions
        for name, versions in packages.items()
        if len(versions) > 1 and name not in skipped
    }


def _choose_targets(
    versions: list[_LockedVersion],
) -> list[tuple[_Request, _LockedVersion]] | None:
    """Pick the locked version for each range of a package.

    Returns ``None`` when every range keeps its version.
    """
    requests = [_Request(r, current) for current in versions for r in current.ranges]

    def fits(locked: _LockedVersion, request: _Request) -> bool:
        if locked is request.current:
            return True
        result: bool = satisfies(locked.version, request.version_range)  # type: ignore[no-untyped-call]
        return result

    # Keep the version that satisfies the most ranges, the highest on a tie.
    count = {
        locked: sum(
            satisfies(locked.version, r.version_range)  # type: ignore[no-untyped-call]
            for r in requests
        )
        for locked in versions
    }

    def by_count(a: _LockedVersion, b: _LockedVersion) -> int:
        return count[b] - count[a] or _by_version(a, b)

    ranked = sorted(versions, key=cmp_to_key(by_count))
    # A dict keeps the order of the requests, so the output is the same in every run.
    kept = dict.fromkeys(next(v for v in ranked if fits(v, r)) for r in requests)

    # Give each range the highest kept version that satisfies it, even when every
    # version stays, as `yarn dedupe` would.
    highest_first = sorted(kept, key=cmp_to_key(_by_version))
    targets = [(r, next(v for v in highest_first if fits(v, r))) for r in requests]
    if all(target is r.current for r, target in targets):
        return None
    return targets


def _by_version(a: _LockedVersion, b: _LockedVersion) -> int:
    """Order locked versions from the highest to the lowest."""
    result: int = compare(b.version, a.version, False)  # type: ignore[no-untyped-call]
    return result


def _parse_descriptor(descriptor: str) -> tuple[str, str]:
    """Split a lockfile descriptor into the package name and the range.

    For example, ``@lumino/widgets@npm:^2.0.0`` gives ``@lumino/widgets``
    and ``^2.0.0``.
    """
    # Start after the first character, which is `@` for a scoped package.
    separator = descriptor.find("@", 1)
    name = descriptor[:separator]
    version_range = descriptor[separator + 1 :].removeprefix("npm:")
    return name, version_range


def _parse_lockfile(text: str) -> tuple[str, list[_Entry]]:
    """Split a lockfile into the comment lines at its top and its entries."""
    header = ""
    entries: list[_Entry] = []
    for line in text.splitlines():
        if line.startswith(" "):
            entries[-1].body += line + "\n"
        elif line == ":":
            # The second line of a long key.
            entries[-1].key_lines += "\n:"
        elif line and not line.startswith("#"):
            key = _load_string(line.removeprefix("? ").removesuffix(":"))
            entries.append(_Entry(key, line, ""))
        elif not entries:
            header += line + "\n"
    return header, entries


def _format_lockfile(header: str, entries: list[_Entry]) -> str:
    """Write the entries in the order of Yarn, with ``__metadata`` first."""
    ordered = sorted(entries, key=lambda e: (e.key != "__metadata", e.key))
    return header + "\n".join(f"{e.key_lines}\n{e.body}" for e in ordered)


def _format_key(key: str) -> str:
    """Write a key of the lockfile, which Yarn quotes because it has a colon."""
    quoted = json.dumps(key, ensure_ascii=False)
    if len(quoted) > _MAX_INLINE_KEY_LENGTH:
        return f"? {quoted}\n:"
    return f"{quoted}:"


def _load_string(value: str) -> str:
    """Read a plain or a double-quoted YAML string."""
    if value.startswith('"'):
        loaded: str = json.loads(value)
        return loaded
    return value
