# Copyright (c) Jupyter Development Team.
# Distributed under the terms of the Modified BSD License.

import json
import os
import sys
from pathlib import Path
from subprocess import run

import pytest

from jupyter_builder.jlpm import _which_node_js


@pytest.mark.skipif(sys.platform == "win32", reason="requires POSIX symlinks")
def test_which_node_js_returns_symlink_path_unresolved(tmp_path):
    # Mimic a Volta-style setup where `node` is a symlink to a dispatcher
    # binary.
    dispatcher = tmp_path / "dispatcher"
    dispatcher.write_text("#!/bin/sh\n")
    dispatcher.chmod(0o755)

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    node_shim = bin_dir / "node"
    node_shim.symlink_to(dispatcher)

    assert _which_node_js(env={"PATH": str(bin_dir)}) == str(node_shim)


def _jlpm(project, *args):
    env = {**os.environ, "YARN_ENABLE_NETWORK": "0", "YARN_ENABLE_COLORS": "0"}
    command = [sys.executable, "-m", "jupyter_builder.jlpm", *args]
    return run(command, cwd=project, env=env, capture_output=True, encoding="utf-8", check=False)


def test_jlpm_runs_the_yarn_version_of_the_package_manager_field(tmp_path):
    package_json = Path(__file__).parents[1] / "package.json"
    package_manager = json.loads(package_json.read_text())["packageManager"]

    result = _jlpm(tmp_path, "--version")

    assert f"yarn@{result.stdout.strip()}" == package_manager


def test_jlpm_supports_a_minimal_age_gate(tmp_path):
    (tmp_path / "package.json").write_text("{}")
    (tmp_path / "yarn.lock").touch()
    (tmp_path / ".yarnrc.yml").write_text("npmMinimalAgeGate: 3d\n")

    result = _jlpm(tmp_path, "config", "get", "npmMinimalAgeGate")

    assert result.returncode == 0
    # In minutes
    assert result.stdout.strip() == "4320"


def test_jlpm_runs_a_command_in_each_workspace(tmp_path):
    (tmp_path / "package.json").write_text(json.dumps({"name": "root", "workspaces": ["a"]}))
    (tmp_path / "a").mkdir()
    (tmp_path / "a" / "package.json").write_text(json.dumps({"name": "a"}))
    (tmp_path / "yarn.lock").touch()
    assert _jlpm(tmp_path, "install", "--no-immutable").returncode == 0

    result = _jlpm(tmp_path, "workspaces", "foreach", "--all", "--verbose", "exec", "echo", "hello")

    assert result.returncode == 0
    assert "[root]: hello" in result.stdout
    assert "[a]: hello" in result.stdout
