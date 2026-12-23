# Releasing

Branches: `unstable` is the default branch; every pull request lands there.
`stable` is the release branch. It takes pull requests from `unstable` only,
and only the DevOps Team merges them.

To release:

1. On `unstable` (a pull request as always), bump the version of each SDK
   that changed (at least one): `python/pyproject.toml` and/or
   `typescript/package.json` (and their lockfiles).
2. Open a pull request from `unstable` into `stable`. Its check `promotion`
   fails unless it comes from `unstable`, at least one version is bumped, and
   every SDK whose directory changed has a new version.
   CI (drift check, tests, builds) must be green too.
3. A DevOps Team member merges it. The workflow `release` builds, then waits
   in environment `release` until another DevOps Team member approves.
4. It creates, for each SDK whose version has no Release yet, `py-vX.Y.Z`
   (wheel and sdist) or `ts-vX.Y.Z` (the `npm pack` tarball), each with a
   `SHA256SUMS`; then `sdks-py-v<py>-ts-v<ts>` with both SDKs' current files
   and one `SHA256SUMS`, marked as GitHub's latest Release; then it moves the
   tag `latest` to the released commit. `sdks-*` always carries this run's
   approved build of both SDKs; no version is ever released twice.

Releases are immutable (a repository setting): no file of a published
Release can be replaced, and its tag never moves. That is why `latest` is a
plain tag and GitHub's "latest" marker, not a Release of its own. Fix
forward with a new version. Versions with a pre-release part (`0.1.0b1`,
`0.1.0-beta.1`) make `py-v*`/`ts-v*` pre-releases; `sdks-*` is never one.

The build job holds no credential. The release job is the only one that may
write (`contents: write`); it never checks out the repository, checks every
file against `SHA256SUMS`, refuses files it does not list, and stops if
`stable` moved while it waited. Only the DevOps Team and the repository's
deploy key create, move or delete the release tags (a tag ruleset); the key
is a secret of environment `release` alone, so only an approved run pushes
them.

The workflows (`ci`, `release`, `contract-sync`), the rulesets and the
environments are managed by Scribbitt/infrastructure (`nix/github/`,
ADR-186) and written here by its estate. Change them there, not here.

Installing and verifying a release: the "Install" sections of `README.md`.

## Contract updates

Every night `contract-sync` compares `contract/platform.openapi.yaml` with
backend-core `unstable` and, when they differ, opens a pull request (one per
backend-core commit) into `unstable` that vendors the new contract and regenerates both SDKs (it needs
the sync App's secrets in environment `contract-sync`; without them it only
says so). By hand: `just update-contract <backend-core ref>` (needs read
access to BLOCKdotSPACE/backend-core). CI checks that the generated code matches
the vendored contract; that the vendored contract is backend-core's at
`contract/SOURCE` is checked by the reviewer of the pull request (`git diff`
of `contract/`).
