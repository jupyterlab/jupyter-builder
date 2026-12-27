# Jupyter Builder

[![Jupyter Builder Tests](https://github.com/jupyterlab/jupyter-builder/actions/workflows/builder-tests.yml/badge.svg)](https://github.com/jupyterlab/jupyter-builder/actions/workflows/builder-tests.yml)
[![version on npm](https://img.shields.io/npm/v/@jupyter/builder.svg)](https://www.npmjs.com/package/@jupyter/builder)
[![version on PyPI](https://img.shields.io/pypi/v/jupyter-builder.svg)](https://pypi.org/project/jupyter-builder/)
[![version on conda-forge](https://img.shields.io/conda/vn/conda-forge/jupyter-builder.svg)](https://anaconda.org/conda-forge/jupyter-builder)

Build tools for JupyterLab extensions — extracted from the core [JupyterLab](https://github.com/jupyterlab/jupyterlab) codebase to be maintained and used independently.

## Installation

```bash
pip install jupyter_builder
```

## CLI

### `build`

Compile the extension JavaScript assets for consumption by a Jupyter app.

```bash
jupyter-builder build <path/to/extension>
```

### `develop`

Install extension assets in development mode (analogous to `pip install -e`). Uses a symlink by default.

```bash
jupyter-builder develop <path/to/extension>
```

### `watch`

Automatically rebuild development assets when source files change.

```bash
jupyter-builder watch <path/to/extension>
```

> For advanced configuration, see the [Advanced](#advanced) section for available flags.

## `jlpm`

`jupyter-builder` ships `jlpm`, a Jupyter-aware Node.js package manager wrapper:

```bash
jlpm install
jlpm build
```

`jlpm dedupe --strategy fewerHighest` locks fewer versions of each package than `yarn dedupe`, as the `fewerHighest` strategy of [yarn-berry-deduplicate](https://www.npmjs.com/package/yarn-berry-deduplicate) does. It keeps the versions that satisfy the most ranges and gives each range the highest of them that satisfies it, so a range can move to a lower version that another range already uses. Aliases and tags keep their version. It takes the options of `yarn dedupe`, such as `--check`, but no package patterns.

### Upgrading to Yarn 4

`jupyter-builder` 2 bundles Yarn 4, which needs Node.js 18.12 or later. To upgrade a project that uses `jlpm`:

1. Set a minimum age for new releases in `.yarnrc.yml`, so that `jlpm` does not install a malicious release before it is reported. If your releases install your own packages right after publishing them, exempt those:

   ```yaml
   npmMinimalAgeGate: 3d

   npmPreapprovedPackages:
     - '@my-scope/*'
   ```

1. Run `jlpm install` and commit `yarn.lock` and `.yarnrc.yml`. Other `jlpm` commands and installs on CI fail until the lockfile has the new format. The locked versions stay the same. For settings that `.yarnrc.yml` does not have, Yarn writes the values that match the behavior of Yarn 3, including `npmMinimalAgeGate: 0` and `enableScripts: true`, so review them.

1. Add `--all` (or `--worktree`) to `jlpm workspaces foreach`, which requires it now.

1. Require `jupyter-builder>=2` wherever the project uses it, including `build-system.requires` in `pyproject.toml`. Otherwise `pip install` can build the project with an older `jlpm`, which fails on the new settings or writes `yarn.lock` back in the old format.

## Advanced

### CLI flags

<details>
<summary><code>build</code></summary>

| Flag                         | Description                                                            |
| ---------------------------- | ---------------------------------------------------------------------- |
| `--development`              | Build in development mode (default: `False`)                           |
| `--source-map`               | Generate source maps (default: `False`)                                |
| `--static-url=<url>`         | Set the URL for static assets                                          |
| `--core-version=<version>`   | JupyterLab core version to build against                               |
| `--core-package-file=<path>` | Path to a core application `package.json` (overrides `--core-version`) |

</details>

<details>
<summary><code>develop</code></summary>

| Flag                         | Description                                  |
| ---------------------------- | -------------------------------------------- |
| `--overwrite`                | Overwrite existing files                     |
| `--user`                     | Install to the user's directory              |
| `--sys-prefix`               | Install under `sys.prefix` (default: `True`) |
| `--labextensions-dir=<path>` | Install to a custom labextensions directory  |

</details>

<details>
<summary><code>watch</code></summary>

| Flag                         | Description                                                            |
| ---------------------------- | ---------------------------------------------------------------------- |
| `--development`              | Build in development mode (default: `True`)                            |
| `--source-map`               | Generate source maps (default: `False`)                                |
| `--core-version=<version>`   | JupyterLab core version to build against                               |
| `--core-package-file=<path>` | Path to a core application `package.json` (overrides `--core-version`) |

</details>

### Python API

```python
from jupyter_builder.federated_extensions import (
    build_labextension,
    develop_labextension_py,
    watch_labextension,
)

build_labextension(
    "/path/to/extension",
    development=False,
    source_map=False,
    static_url=None,
    core_version=None,
    core_package_file=None,
)

develop_labextension_py(
    "/path/to/extension",
    overwrite=True,
    symlink=True,
    user=False,
    sys_prefix=True,
)

watch_labextension(
    "/path/to/extension",
    labextensions_path=[...],
    development=True,
    source_map=False,
)
```

### Environment variables

jupyter-builder supports the following environment variables to override network URLs —
for example, to point at an internal mirror or a local proxy. A warning is emitted at startup
whenever a variable is set.

| Variable               | Default                             | Purpose                                                           |
| ---------------------- | ----------------------------------- | ----------------------------------------------------------------- |
| `JPBLD_NPM_URL`        | `https://registry.npmjs.org`        | npm registry used to resolve and download `@jupyterlab/core-meta` |
| `JPBLD_RAW_GITHUB_URL` | `https://raw.githubusercontent.com` | Raw GitHub content URL used as a fallback when npm is unavailable |

**Example — redirect to a corporate npm mirror:**

```bash
export JPBLD_NPM_URL=https://npm.internal.example.com
jupyter-builder build /path/to/extension
```

**Core metadata resolution order**

When no explicit `--core-version` is given, jupyter-builder looks for
`@jupyterlab/core-meta` in the extension's `node_modules` first (no network
required). If the package is not found there a warning is printed and the
metadata is fetched from the npm registry, falling back to raw GitHub if npm
is unreachable.

## Uninstall

```bash
pip uninstall jupyter_builder
```

## Learn more

- [Announcing jupyter-builder: A Standalone Build System for JupyterLab Extensions](https://blog.jupyter.org/posts/2026/announcing-jupyter-builder-a-standalone-build-system/) - the announcement post on the Jupyter Blog, covering the motivation, how compatibility is checked without JupyterLab installed, and how to migrate existing extensions.

## Acknowledgments

This package was initially created during [GSoC 2024](https://summerofcode.withgoogle.com) by [@cronan03](https://github.com/cronan03), mentored by [@fcollonval](https://github.com/fcollonval).

Further work on this package was funded by the Jupyter Foundation through its Community Funding program. See the [Finish Jupyter Build System Separation](https://jupyter-governance.github.io/funding-proposals/projects/2025/finish-jupyter-build-system-separation/) funding report for a summary of the work completed.
