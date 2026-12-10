# Releasing

A tag releases: `py-v<version>` the Python package (wheel and sdist),
`ts-v<version>` the TypeScript package (`npm pack` tarball), as files of the
GitHub Release of that tag, with a `SHA256SUMS` beside them. Public PyPI and
npm come later (ADR-186, amendment of 2026-12-10). The version in the tag must
equal the one in `python/pyproject.toml` or `typescript/package.json`, and the
tagged commit must be on `main`. Only the DevOps Team may create these tags (a
tag ruleset), and a DevOps Team member other than the one who pushed it
approves the run (environment `release`).

The workflows (`ci`, `publish`), the rulesets and the environment are managed
by Scribbitt/infrastructure (`nix/github/`, ADR-186) and written here by its
estate. Change them there, not here.

`publish` has two jobs. `build` holds no credential: it checks the tag, reruns
the drift check and tests, builds, keeps only the tag's packages and writes
`SHA256SUMS`. `release`, after the approval, is the only job that may write
(`contents: write`): it never checks out the repository, checks the files
against `SHA256SUMS`, refuses any file it does not list, and creates the
Release with `gh` from a pinned nixpkgs. It fails if the tag already has a
Release, so a published file is never replaced: fix forward with a new
version.

Installing and verifying a release: the "Install" sections of `README.md`.

## Contract updates

`just update-contract <backend-core ref>` vendors a new contract (needs read
access to Scribbitt/backend-core) and regenerates. CI checks only that the
generated code matches the vendored contract; that the vendored contract is
backend-core's at `contract/SOURCE` is checked by the reviewer of the pull
request (`git diff` of `contract/`).
