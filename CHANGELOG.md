# Changelog

<!-- <START NEW CHANGELOG ENTRY> -->

## 1.4.0

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.3.1...3ac7ea3e7aa2bca806242088cfef66e49720a902))

### Enhancements made

- Add a `fewerHighest` strategy to `jlpm dedupe` [#224](https://github.com/jupyterlab/jupyter-builder/pull/224) ([@krassowski](https://github.com/krassowski), [@Darshan808](https://github.com/Darshan808))

### Maintenance and upkeep improvements

- Make watch tests verify rebuilds and avoid redundant test fixture copies [#223](https://github.com/jupyterlab/jupyter-builder/pull/223) ([@mayooreshmoodanwal](https://github.com/mayooreshmoodanwal), [@krassowski](https://github.com/krassowski))
- Make license header workflow a read-only check [#218](https://github.com/jupyterlab/jupyter-builder/pull/218) ([@jasongrout](https://github.com/jasongrout), [@krassowski](https://github.com/krassowski))

### Other merged PRs

- Bump @jupyterlab/core-meta from 4.6.4 to 4.6.6 [#222](https://github.com/jupyterlab/jupyter-builder/pull/222) ([@Darshan808](https://github.com/Darshan808))
- Bump @rspack/core from 2.3.0 to 2.3.4 [#221](https://github.com/jupyterlab/jupyter-builder/pull/221) ([@Darshan808](https://github.com/Darshan808))
- Bump ruff from 0.17.3 to 0.17.6 in the pip group [#220](https://github.com/jupyterlab/jupyter-builder/pull/220) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-11-27&to=2026-12-12&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-11-27..2026-12-12&type=Issues)) | @jasongrout ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Ajasongrout+updated%3A2026-11-27..2026-12-12&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-11-27..2026-12-12&type=Issues)) | @mayooreshmoodanwal ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Amayooreshmoodanwal+updated%3A2026-11-27..2026-12-12&type=Issues))

<!-- <END NEW CHANGELOG ENTRY> -->

## 1.3.1

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.3.0...68f40af0084679794919898297dab0675f8981e4))

### Bugs fixed

- Fix version range overlap bounds [#215](https://github.com/jupyterlab/jupyter-builder/pull/215) ([@Darshan808](https://github.com/Darshan808), [@KUMAR-AKASH-M](https://github.com/KUMAR-AKASH-M), [@chrikrah](https://github.com/chrikrah), [@krassowski](https://github.com/krassowski))
- Make `develop_labextension_py` path-only [#200](https://github.com/jupyterlab/jupyter-builder/pull/200) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Maintenance and upkeep improvements

- Drop Python 3.10 [#217](https://github.com/jupyterlab/jupyter-builder/pull/217) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-11-11&to=2026-11-27&type=c))

@chrikrah ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Achrikrah+updated%3A2026-11-11..2026-11-27&type=Issues)) | @Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-11-11..2026-11-27&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-11-11..2026-11-27&type=Issues)) | @KUMAR-AKASH-M ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3AKUMAR-AKASH-M+updated%3A2026-11-11..2026-11-27&type=Issues))

## 1.3.0

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.2.4...e7729f2590146595ffd617933363d3307436dc20))

### Bugs fixed

- Skip jlpm only for installed workspace members [#208](https://github.com/jupyterlab/jupyter-builder/pull/208) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Skip redundant jlpm installs in workspaces [#207](https://github.com/jupyterlab/jupyter-builder/pull/207) ([@lresende](https://github.com/lresende), [@Darshan808](https://github.com/Darshan808))
- Fix schema validation for sharedPackages in metadata_schema.json [#202](https://github.com/jupyterlab/jupyter-builder/pull/202) ([@Yash990-bit](https://github.com/Yash990-bit), [@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Make `--development` and `--source-map` work without a value [#199](https://github.com/jupyterlab/jupyter-builder/pull/199) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- fix: support file: protocol in \_ensure_builder [#195](https://github.com/jupyterlab/jupyter-builder/pull/195) ([@Yash990-bit](https://github.com/Yash990-bit), [@Darshan808](https://github.com/Darshan808))

### Maintenance and upkeep improvements

- Delete `tmp_path` directories of passing tests [#198](https://github.com/jupyterlab/jupyter-builder/pull/198) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Documentation improvements

- Link announcement blog post and acknowledgement section in README [#192](https://github.com/jupyterlab/jupyter-builder/pull/192) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Other merged PRs

- Bump @rspack/core from 2.2.8 to 2.3.0 [#205](https://github.com/jupyterlab/jupyter-builder/pull/205) ([@Darshan808](https://github.com/Darshan808))
- Bump ruff from 0.16.9 to 0.17.3 in the pip group [#204](https://github.com/jupyterlab/jupyter-builder/pull/204) ([@Darshan808](https://github.com/Darshan808))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-10-27&to=2026-11-11&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-10-27..2026-11-11&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-10-27..2026-11-11&type=Issues)) | @lresende ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Alresende+updated%3A2026-10-27..2026-11-11&type=Issues)) | @Yash990-bit ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3AYash990-bit+updated%3A2026-10-27..2026-11-11&type=Issues))

## 1.2.4

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.2.3...4978d1b850f0857c5c8aea25782f4aac48d0f6e3))

### Enhancements made

- Add a `jupyterlab.rspackConfig` alias [#167](https://github.com/jupyterlab/jupyter-builder/pull/167) ([@agriyakhetarpal](https://github.com/agriyakhetarpal), [@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Bugs fixed

- Fix UTF-8 decoding in captured build tests [#184](https://github.com/jupyterlab/jupyter-builder/pull/184) ([@rastagan-git](https://github.com/rastagan-git), [@Darshan808](https://github.com/Darshan808))
- Fix TypeError when package.json omits dependencies field (#182) [#183](https://github.com/jupyterlab/jupyter-builder/pull/183) ([@Yash990-bit](https://github.com/Yash990-bit), [@Darshan808](https://github.com/Darshan808))
- Fix \_resolve_core_path_for_jupyterlab_builder overwriting installed package.json [#181](https://github.com/jupyterlab/jupyter-builder/pull/181) ([@agu2347](https://github.com/agu2347), [@Darshan808](https://github.com/Darshan808))

### Maintenance and upkeep improvements

- Pass `GITHUB_TOKEN` to the minimum-versions and prerelease test jobs [#186](https://github.com/jupyterlab/jupyter-builder/pull/186) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Fix flaky macOS CI tests by authenticating GitHub API calls [#178](https://github.com/jupyterlab/jupyter-builder/pull/178) ([@Yash990-bit](https://github.com/Yash990-bit), [@krassowski](https://github.com/krassowski))

### Other merged PRs

- Bump @rspack/core from 2.2.1 to 2.2.8 [#190](https://github.com/jupyterlab/jupyter-builder/pull/190) ([@Darshan808](https://github.com/Darshan808))
- Bump @jupyterlab/core-meta from 4.6.3 to 4.6.4 [#189](https://github.com/jupyterlab/jupyter-builder/pull/189) ([@Darshan808](https://github.com/Darshan808))
- Bump ruff from 0.16.5 to 0.16.9 in the pip group [#188](https://github.com/jupyterlab/jupyter-builder/pull/188) ([@Darshan808](https://github.com/Darshan808))
- Bump @rspack/core from 2.1.7 to 2.2.1 [#173](https://github.com/jupyterlab/jupyter-builder/pull/173) ([@Darshan808](https://github.com/Darshan808))
- Bump @jupyterlab/core-meta from 4.6.2 to 4.6.3 [#172](https://github.com/jupyterlab/jupyter-builder/pull/172) ([@Darshan808](https://github.com/Darshan808))
- Bump apache/skywalking-eyes/header from 0.8.0 to 0.9.0 in the actions group [#171](https://github.com/jupyterlab/jupyter-builder/pull/171) ([@Darshan808](https://github.com/Darshan808))
- Bump ruff from 0.16.0 to 0.16.5 in the pip group [#170](https://github.com/jupyterlab/jupyter-builder/pull/170) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-09-04&to=2026-10-27&type=c))

@agriyakhetarpal ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Aagriyakhetarpal+updated%3A2026-09-04..2026-10-27&type=Issues)) | @agu2347 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Aagu2347+updated%3A2026-09-04..2026-10-27&type=Issues)) | @Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-09-04..2026-10-27&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-09-04..2026-10-27&type=Issues)) | @rastagan-git ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Arastagan-git+updated%3A2026-09-04..2026-10-27&type=Issues)) | @Yash990-bit ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3AYash990-bit+updated%3A2026-09-04..2026-10-27&type=Issues))

## 1.2.3

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.2.2...1ea4d94719d6c4d384fa5b195383e4f34e56f123))

### Bugs fixed

- Support npm range specifiers in the `@jupyterlab/builder` version pin [#166](https://github.com/jupyterlab/jupyter-builder/pull/166) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Maintenance and upkeep improvements

- Allow Node.js prereleases in the version check [#176](https://github.com/jupyterlab/jupyter-builder/pull/176) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Generate license report for the bundled `yarn.js` and correct license in `pyproject.toml` [#175](https://github.com/jupyterlab/jupyter-builder/pull/175) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Remove licence classifier (PEP 639) [#168](https://github.com/jupyterlab/jupyter-builder/pull/168) ([@mwtoews](https://github.com/mwtoews), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-08-06&to=2026-09-04&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-08-06..2026-09-04&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-08-06..2026-09-04&type=Issues)) | @mwtoews ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Amwtoews+updated%3A2026-08-06..2026-09-04&type=Issues))

## 1.2.2

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.2.1...96bec6a7aee17b4c2e5c41d3e5edeaa0cc6b406b))

### Bugs fixed

- Fix path issues when building on Windows [#164](https://github.com/jupyterlab/jupyter-builder/pull/164) ([@krassowski](https://github.com/krassowski), [@Darshan808](https://github.com/Darshan808))

### Other merged PRs

- Bump @rspack/core from 2.1.2 to 2.1.7 [#162](https://github.com/jupyterlab/jupyter-builder/pull/162) ([@Darshan808](https://github.com/Darshan808))
- Bump the actions group with 2 updates [#161](https://github.com/jupyterlab/jupyter-builder/pull/161) ([@Darshan808](https://github.com/Darshan808))
- Bump ruff from 0.15.20 to 0.16.0 in the pip group [#160](https://github.com/jupyterlab/jupyter-builder/pull/160) ([@Darshan808](https://github.com/Darshan808))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-07-31&to=2026-08-06&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-07-31..2026-08-06&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-07-31..2026-08-06&type=Issues))

## 1.2.1

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.2.0...23227033b9c1715da1bb201d97d4f04d97778688))

### Bugs fixed

- Support partial version specifiers (`4`, `4.5`) [#159](https://github.com/jupyterlab/jupyter-builder/pull/159) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-07-30&to=2026-07-31&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-07-30..2026-07-31&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-07-30..2026-07-31&type=Issues))

## 1.2.0

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.1.1...d758a97ca92f056747e57d5b419a70fecc6c6870))

### Bugs fixed

- Switch back to Module Federation v1 [#155](https://github.com/jupyterlab/jupyter-builder/pull/155) ([@krassowski](https://github.com/krassowski), [@dlqqq](https://github.com/dlqqq), [@jtpio](https://github.com/jtpio))
- Improve fallback resolution [#153](https://github.com/jupyterlab/jupyter-builder/pull/153) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Maintenance and upkeep improvements

- Fix flaky `test_builder_version_mismatch` [#151](https://github.com/jupyterlab/jupyter-builder/pull/151) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Add deptry to CI to catch missing/transitive dependencies [#150](https://github.com/jupyterlab/jupyter-builder/pull/150) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Improve Coverage Accuracy and Speed Up Tests [#144](https://github.com/jupyterlab/jupyter-builder/pull/144) ([@Darshan808](https://github.com/Darshan808), [@Copilot](https://github.com/Copilot), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-07-17&to=2026-07-30&type=c))

@Copilot ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ACopilot+updated%3A2026-07-17..2026-07-30&type=Issues)) | @Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-07-17..2026-07-30&type=Issues)) | @dlqqq ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Adlqqq+updated%3A2026-07-17..2026-07-30&type=Issues)) | @jtpio ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Ajtpio+updated%3A2026-07-17..2026-07-30&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-07-17..2026-07-30&type=Issues))

## 1.1.1

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.1.0...778b3b2e02f3534c767c4b1319e4eb27f5d5bd37))

### Bugs fixed

- Do not resolve symlinks when locating `node`, fixing Volta-style shims [#149](https://github.com/jupyterlab/jupyter-builder/pull/149) ([@jtpio](https://github.com/jtpio), [@Darshan808](https://github.com/Darshan808))
- Add `py.typed` [#147](https://github.com/jupyterlab/jupyter-builder/pull/147) ([@bollwyvl](https://github.com/bollwyvl), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-07-11&to=2026-07-17&type=c))

@bollwyvl ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Abollwyvl+updated%3A2026-07-11..2026-07-17&type=Issues)) | @Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-07-11..2026-07-17&type=Issues)) | @jtpio ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Ajtpio+updated%3A2026-07-11..2026-07-17&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-07-11..2026-07-17&type=Issues))

## 1.1.0

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.0.2...1020be871266359a05a830be9c6882e2de49fe37))

### Enhancements made

- Improve packages discovery [#138](https://github.com/jupyterlab/jupyter-builder/pull/138) ([@Darshan808](https://github.com/Darshan808), [@Copilot](https://github.com/Copilot), [@krassowski](https://github.com/krassowski))
- Fail fast with a clear error on unsupported Node.js and remove hard-coded `node` [#135](https://github.com/jupyterlab/jupyter-builder/pull/135) ([@Darshan808](https://github.com/Darshan808), [@Copilot](https://github.com/Copilot), [@krassowski](https://github.com/krassowski))
- Raise an error when a requested core version can't be found (and accept v-prefixed versions) [#121](https://github.com/jupyterlab/jupyter-builder/pull/121) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Maintenance and upkeep improvements

- Pin packageManager to yarn 3.5.0 [#143](https://github.com/jupyterlab/jupyter-builder/pull/143) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Bump `@jupyterlab/core-meta` to v4.6.1 [#142](https://github.com/jupyterlab/jupyter-builder/pull/142) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Upgrade glob dependency [#136](https://github.com/jupyterlab/jupyter-builder/pull/136) ([@fleming79](https://github.com/fleming79), [@Darshan808](https://github.com/Darshan808))
- Upgrade style-loader and css-loader [#134](https://github.com/jupyterlab/jupyter-builder/pull/134) ([@fleming79](https://github.com/fleming79), [@krassowski](https://github.com/krassowski))
- Replace source-map-loader with rspack equivalent [#132](https://github.com/jupyterlab/jupyter-builder/pull/132) ([@fleming79](https://github.com/fleming79), [@krassowski](https://github.com/krassowski))
- Bump rspack to 2.1 [#131](https://github.com/jupyterlab/jupyter-builder/pull/131) ([@Darshan808](https://github.com/Darshan808), [@fleming79](https://github.com/fleming79), [@krassowski](https://github.com/krassowski))
- Drop worker-loader dependency [#130](https://github.com/jupyterlab/jupyter-builder/pull/130) ([@fleming79](https://github.com/fleming79), [@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Bump `@jupyterlab/core-meta` to v4.6.0 [#125](https://github.com/jupyterlab/jupyter-builder/pull/125) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Add Dependabot npm config to keep core-meta evergreen [#119](https://github.com/jupyterlab/jupyter-builder/pull/119) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Disable Yarn telemetry by default in `jlpm` [#118](https://github.com/jupyterlab/jupyter-builder/pull/118) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Other merged PRs

- Bump @rspack/core from 2.1.1 to 2.1.2 [#140](https://github.com/jupyterlab/jupyter-builder/pull/140) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Bump ruff from 0.15.18 to 0.15.20 in the pip group [#133](https://github.com/jupyterlab/jupyter-builder/pull/133) ([@krassowski](https://github.com/krassowski))
- Bump the actions group with 3 updates [#123](https://github.com/jupyterlab/jupyter-builder/pull/123) ([@Darshan808](https://github.com/Darshan808))
- Bump ruff from 0.15.11 to 0.15.18 in the pip group across 1 directory [#92](https://github.com/jupyterlab/jupyter-builder/pull/92) ([@Darshan808](https://github.com/Darshan808))
- Bump the actions group across 1 directory with 3 updates [#66](https://github.com/jupyterlab/jupyter-builder/pull/66) ([@Copilot](https://github.com/Copilot), [@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-06-12&to=2026-07-11&type=c))

@Copilot ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ACopilot+updated%3A2026-06-12..2026-07-11&type=Issues)) | @Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-06-12..2026-07-11&type=Issues)) | @fleming79 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Afleming79+updated%3A2026-06-12..2026-07-11&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-06-12..2026-07-11&type=Issues))

## 1.0.2

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.0.1...4709f8bb4f1ebf1f46525e08459296dc444338d9))

### Maintenance and upkeep improvements

- Update template tests for new `@jupyter/builder` default [#115](https://github.com/jupyterlab/jupyter-builder/pull/115) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Remove `setuptools` dependency [#108](https://github.com/jupyterlab/jupyter-builder/pull/108) ([@Darshan808](https://github.com/Darshan808), [@bollwyvl](https://github.com/bollwyvl), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-06-08&to=2026-06-12&type=c))

@bollwyvl ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Abollwyvl+updated%3A2026-06-08..2026-06-12&type=Issues)) | @Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-06-08..2026-06-12&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-06-08..2026-06-12&type=Issues))

## 1.0.1

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.0.0...d861177e23459b80f17798e33b434d17ba59101f))

### Enhancements made

- Bundle `yarn.js` with `workspaces foreach` support [#109](https://github.com/jupyterlab/jupyter-builder/pull/109) ([@Darshan808](https://github.com/Darshan808), [@bollwyvl](https://github.com/bollwyvl), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-05-22&to=2026-06-08&type=c))

@bollwyvl ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Abollwyvl+updated%3A2026-05-22..2026-06-08&type=Issues)) | @Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-05-22..2026-06-08&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-05-22..2026-06-08&type=Issues))

## 1.0.0

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.0.0beta1...8551e15a622c2a50d846b37966ba84eff76c30ab))

### Enhancements made

- Switch to stdlib HTTP + npm registry tarball fetching [#102](https://github.com/jupyterlab/jupyter-builder/pull/102) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Maintenance and upkeep improvements

- Bump `@jupyterlab/core-meta` [#103](https://github.com/jupyterlab/jupyter-builder/pull/103) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-05-15&to=2026-05-22&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-05-15..2026-05-22&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-05-15..2026-05-22&type=Issues))

## 1.0.0beta1

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v1.0.0b0...c20e90108c076b401f5b772fa616a952cdbb5e2c))

### Maintenance and upkeep improvements

- Adds version bump script [#101](https://github.com/jupyterlab/jupyter-builder/pull/101) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-05-08&to=2026-05-15&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-05-08..2026-05-15&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-05-08..2026-05-15&type=Issues))

## 1.0.0b0

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.0.9...7b1ec5b09d96be3b8632d610b82900b309cef391))

### Maintenance and upkeep improvements

- Enforce stricter linting across the entire codebase, covering both TypeScript and Python files. [#96](https://github.com/jupyterlab/jupyter-builder/pull/96) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Bump rspack to `v2.0.0` [#93](https://github.com/jupyterlab/jupyter-builder/pull/93) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-05-06&to=2026-05-08&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-05-06..2026-05-08&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-05-06..2026-05-08&type=Issues))

## 0.0.9

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.0.8...7614c1b125820f35a8e46d2c110688662de2599a))

### Enhancements made

- Patch to fully support `@jupyterlab/builder` [#98](https://github.com/jupyterlab/jupyter-builder/pull/98) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Maintenance and upkeep improvements

- Update build badge in README.md [#97](https://github.com/jupyterlab/jupyter-builder/pull/97) ([@krassowski](https://github.com/krassowski), [@Darshan808](https://github.com/Darshan808))
- Fix CI: remove duplicate jobs (check release and check link), detect typescript build issues early [#94](https://github.com/jupyterlab/jupyter-builder/pull/94) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Add downstream build tests [#91](https://github.com/jupyterlab/jupyter-builder/pull/91) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-04-23&to=2026-05-06&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-04-23..2026-05-06&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-04-23..2026-05-06&type=Issues))

## 0.0.8

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.0.7...ecb1905d60b66fbef6e46de00134b353bfae3260))

### Enhancements made

- Handle both `@jupyter/builder` and `@jupyterlab/builder` [#87](https://github.com/jupyterlab/jupyter-builder/pull/87) ([@jtpio](https://github.com/jtpio), [@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Bugs fixed

- Fix missing `tomli` dependency for Python \< 3.11 [#83](https://github.com/jupyterlab/jupyter-builder/pull/83) ([@jtpio](https://github.com/jtpio), [@krassowski](https://github.com/krassowski))

### Maintenance and upkeep improvements

- Require Python 3.10+, bump `ruff` [#85](https://github.com/jupyterlab/jupyter-builder/pull/85) ([@jtpio](https://github.com/jtpio), [@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-04-11&to=2026-04-23&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-04-11..2026-04-23&type=Issues)) | @jtpio ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Ajtpio+updated%3A2026-04-11..2026-04-23&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-04-11..2026-04-23&type=Issues))

## 0.0.7

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.0.6...8b01993d382cb366dd367caa6178d049025f2182))

### Maintenance and upkeep improvements

- Add Licenses [#79](https://github.com/jupyterlab/jupyter-builder/pull/79) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-04-10&to=2026-04-11&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-04-10..2026-04-11&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-04-10..2026-04-11&type=Issues))

## 0.0.6

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.0.5...14238e2b794d812309b68d597f5a7e6f0179e6f0))

### Maintenance and upkeep improvements

- Remove `jupyterlab` from test dependencies and drop `jupyter_sever` usage. [#78](https://github.com/jupyterlab/jupyter-builder/pull/78) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-04-10&to=2026-04-10&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-04-10..2026-04-10&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-04-10..2026-04-10&type=Issues))

## 0.0.5

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.0.4...2d1c4632d7fb21c3868e20d0fdd785d579b6dd96))

### Maintenance and upkeep improvements

- Add `jupyter-core` as a dependency [#74](https://github.com/jupyterlab/jupyter-builder/pull/74) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Documentation improvements

- Update project URLs in pyproject.toml [#75](https://github.com/jupyterlab/jupyter-builder/pull/75) ([@krassowski](https://github.com/krassowski), [@Darshan808](https://github.com/Darshan808))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-04-10&to=2026-04-10&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-04-10..2026-04-10&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-04-10..2026-04-10&type=Issues))

## 0.0.4

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.0.3...a3fd3ceec6d67a426e94f7077b5bf46786470c82))

### Maintenance and upkeep improvements

- Restore `core-path` flag as mark it as deprecated. [#73](https://github.com/jupyterlab/jupyter-builder/pull/73) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Remove `jupyterlab-server` as a dependency [#72](https://github.com/jupyterlab/jupyter-builder/pull/72) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Documentation improvements

- Setup Proper Documentation [#69](https://github.com/jupyterlab/jupyter-builder/pull/69) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-04-01&to=2026-04-10&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-04-01..2026-04-10&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-04-01..2026-04-10&type=Issues))

## 0.0.3

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.0.2...123e1ff1cb70765da40487f3b435a70d8a6c58da))

### Maintenance and upkeep improvements

- Fix version bump of `@jupyter/builder` npm package [#68](https://github.com/jupyterlab/jupyter-builder/pull/68) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Remove default value for `steps_to_skip` in publish release [#65](https://github.com/jupyterlab/jupyter-builder/pull/65) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-03-31&to=2026-04-01&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-03-31..2026-04-01&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-03-31..2026-04-01&type=Issues))

## 0.0.2

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.1.0a5...5d328483cbf722a959a10876b56e04ddb8fc2a5b))

### Enhancements made

- Rename Package [#60](https://github.com/jupyterlab/jupyter-builder/pull/60) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Build NPM package via releaser [#59](https://github.com/jupyterlab/jupyter-builder/pull/59) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Use `@jupyterlab/core-meta` package [#57](https://github.com/jupyterlab/jupyter-builder/pull/57) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Maintenance and upkeep improvements

- Add build and version badges to README [#63](https://github.com/jupyterlab/jupyter-builder/pull/63) ([@krassowski](https://github.com/krassowski), [@Darshan808](https://github.com/Darshan808))
- Make builder public and fix URLs in package.json [#62](https://github.com/jupyterlab/jupyter-builder/pull/62) ([@krassowski](https://github.com/krassowski), [@Darshan808](https://github.com/Darshan808))
- Workaround to make pre-releases check green [#56](https://github.com/jupyterlab/jupyter-builder/pull/56) ([@krassowski](https://github.com/krassowski), [@Darshan808](https://github.com/Darshan808))
- Clean and rename to `BuilderApp` [#55](https://github.com/jupyterlab/jupyter-builder/pull/55) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Migrate to `rspack` [#54](https://github.com/jupyterlab/jupyter-builder/pull/54) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-02-22&to=2026-03-31&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-02-22..2026-03-31&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-02-22..2026-03-31&type=Issues))

## 0.1.0a5

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.1.0a4...88ec34f5d3708e44b2f84a922a0a4f2e612f57f9))

### Enhancements made

- Use github to get core meta [#51](https://github.com/jupyterlab/jupyter-builder/pull/51) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2026-02-05&to=2026-02-22&type=c))

@Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2026-02-05..2026-02-22&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2026-02-05..2026-02-22&type=Issues))

## 0.1.0a4

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.1.0a3...2e9b6382798d488315617750333cc50f5a445b5c))

### Enhancements made

- Sync `yarn.js` with core [#47](https://github.com/jupyterlab/jupyter-builder/pull/47) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Add `jupyterlab_server` and update some dependencies [#44](https://github.com/jupyterlab/jupyter-builder/pull/44) ([@Darshan808](https://github.com/Darshan808), [@krassowski](https://github.com/krassowski))
- Migrated Builder Folder to jupyter-builder [#29](https://github.com/jupyterlab/jupyter-builder/pull/29) ([@Darshan808](https://github.com/Darshan808), [@fcollonval](https://github.com/fcollonval), [@jtpio](https://github.com/jtpio))

### Maintenance and upkeep improvements

- Bump the actions group across 1 directory with 6 updates [#39](https://github.com/jupyterlab/jupyter-builder/pull/39) ([@krassowski](https://github.com/krassowski))
- Bump ruff from 0.9.9 to 0.11.2 in the pip group [#36](https://github.com/jupyterlab/jupyter-builder/pull/36) ([@krassowski](https://github.com/krassowski))
- Bump ruff from 0.9.4 to 0.9.9 in the pip group [#35](https://github.com/jupyterlab/jupyter-builder/pull/35) ([@fcollonval](https://github.com/fcollonval))
- Bump apache/skywalking-eyes from 0.6.0 to 0.7.0 in the actions group [#34](https://github.com/jupyterlab/jupyter-builder/pull/34) ([@fcollonval](https://github.com/fcollonval))
- Bump ruff from 0.8.4 to 0.9.4 in the pip group [#33](https://github.com/jupyterlab/jupyter-builder/pull/33) ([@jtpio](https://github.com/jtpio))
- Bump ruff from 0.8.1 to 0.8.4 in the pip group [#32](https://github.com/jupyterlab/jupyter-builder/pull/32) ([@fcollonval](https://github.com/fcollonval))
- Bump ruff from 0.7.1 to 0.8.1 in the pip group [#31](https://github.com/jupyterlab/jupyter-builder/pull/31) ([@jtpio](https://github.com/jtpio))
- Bump ruff from 0.6.8 to 0.7.1 in the pip group [#30](https://github.com/jupyterlab/jupyter-builder/pull/30) ([@fcollonval](https://github.com/fcollonval))
- Bump ruff from 0.5.5 to 0.6.8 in the pip group across 1 directory [#28](https://github.com/jupyterlab/jupyter-builder/pull/28) ([@fcollonval](https://github.com/fcollonval))

### Documentation improvements

- Update README.md 2 [#26](https://github.com/jupyterlab/jupyter-builder/pull/26) ([@cronan03](https://github.com/cronan03), [@fcollonval](https://github.com/fcollonval))

### Contributors to this release

The following people contributed discussions, new ideas, code and documentation contributions, and review.
See [our definition of contributors](https://github-activity.readthedocs.io/en/latest/use/#how-does-this-tool-define-contributions-in-the-reports).

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2024-07-30&to=2026-02-05&type=c))

@cronan03 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Acronan03+updated%3A2024-07-30..2026-02-05&type=Issues)) | @Darshan808 ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3ADarshan808+updated%3A2024-07-30..2026-02-05&type=Issues)) | @fcollonval ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Afcollonval+updated%3A2024-07-30..2026-02-05&type=Issues)) | @jtpio ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Ajtpio+updated%3A2024-07-30..2026-02-05&type=Issues)) | @krassowski ([activity](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akrassowski+updated%3A2024-07-30..2026-02-05&type=Issues))

## 0.1.0a3

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/v0.1.0a2...464a12d6a8288e06646f0c364ee1477d643c7261))

### Maintenance and upkeep improvements

- Bump ruff from 0.4.7 to 0.5.5 in the pip group across 1 directory [#24](https://github.com/jupyterlab/jupyter-builder/pull/24) ([@dependabot](https://github.com/dependabot))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2024-07-29&to=2024-07-30&type=c))

[@dependabot](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Adependabot+updated%3A2024-07-29..2024-07-30&type=Issues)

## 0.1.0a2

([Full Changelog](https://github.com/jupyterlab/jupyter-builder/compare/ac6bb51518d309b96658dc45784f4d47a7cd559c...02764ce51fd919bdb5739e06d545656ee0e5b2c9))

### Enhancements made

- Include jlpm within this package (Issue #15) [#20](https://github.com/jupyterlab/jupyter-builder/pull/20) ([@cronan03](https://github.com/cronan03))
- Watch feature and tests [#18](https://github.com/jupyterlab/jupyter-builder/pull/18) ([@cronan03](https://github.com/cronan03))
- Build feature and Tests [#13](https://github.com/jupyterlab/jupyter-builder/pull/13) ([@cronan03](https://github.com/cronan03))
- Develop command working [#11](https://github.com/jupyterlab/jupyter-builder/pull/11) ([@cronan03](https://github.com/cronan03))

### Bugs fixed

- Comment npm related release hook [#25](https://github.com/jupyterlab/jupyter-builder/pull/25) ([@fcollonval](https://github.com/fcollonval))

### Maintenance and upkeep improvements

- Scaffolding for adding a npm package and setting up the releaser [#23](https://github.com/jupyterlab/jupyter-builder/pull/23) ([@fcollonval](https://github.com/fcollonval))
- Bump ruff from 0.4.2 to 0.4.7 in the pip group [#9](https://github.com/jupyterlab/jupyter-builder/pull/9) ([@dependabot](https://github.com/dependabot))
- Bump ruff from 0.3.4 to 0.4.2 in the pip group [#7](https://github.com/jupyterlab/jupyter-builder/pull/7) ([@dependabot](https://github.com/dependabot))
- Bump apache/skywalking-eyes from 97538682f556b56cc7422ece660d8d7e6c4fb013 to cd7b195c51fd3d6ad52afceb760719ddc6b3ee91 in the actions group [#6](https://github.com/jupyterlab/jupyter-builder/pull/6) ([@dependabot](https://github.com/dependabot))
- Bump the pip group with 1 update [#5](https://github.com/jupyterlab/jupyter-builder/pull/5) ([@dependabot](https://github.com/dependabot))
- Bump the actions group with 1 update [#4](https://github.com/jupyterlab/jupyter-builder/pull/4) ([@dependabot](https://github.com/dependabot))
- Add skeleton [#2](https://github.com/jupyterlab/jupyter-builder/pull/2) ([@fcollonval](https://github.com/fcollonval))

### Documentation improvements

- Documentation  [#22](https://github.com/jupyterlab/jupyter-builder/pull/22) ([@cronan03](https://github.com/cronan03))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/jupyterlab/jupyter-builder/graphs/contributors?from=2024-03-04&to=2024-07-29&type=c))

[@cronan03](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Acronan03+updated%3A2024-03-04..2024-07-29&type=Issues) | [@dependabot](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Adependabot+updated%3A2024-03-04..2024-07-29&type=Issues) | [@fcollonval](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Afcollonval+updated%3A2024-03-04..2024-07-29&type=Issues) | [@kloczek](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Akloczek+updated%3A2024-03-04..2024-07-29&type=Issues) | [@welcome](https://github.com/search?q=repo%3Ajupyterlab%2Fjupyter-builder+involves%3Awelcome+updated%3A2024-03-04..2024-07-29&type=Issues)
