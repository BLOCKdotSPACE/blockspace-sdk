# Releasing

A tag publishes. `py-v<version>` publishes the Python package to PyPI,
`ts-v<version>` the TypeScript package to npm; the version in the tag must
equal the one in `python/pyproject.toml` or `typescript/package.json`.

The workflows (CI and publish) are not in this repository's hands: they are
managed by Scribbitt/infrastructure (`nix/github/workflows/blockspace-sdk/`)
and written here by its estate. Change them there.

What publishes, and with which credential:

| Registry | Credential | Set up by |
|---|---|---|
| PyPI `blockspace` | Trusted publishing (OIDC): no token. PyPI trusts workflow `publish.yml`, environment `release`, of BLOCKdotSPACE/blockspace-sdk. | A PyPI owner adds the (pending) trusted publisher once. |
| npm `@blockdotspace/sdk` | A granular access token limited to this one package, publish only, from Infisical, delivered as the Actions secret `NPM_TOKEN` of environment `release` by the estate. npm's own trusted publishing and provenance need GitHub-hosted runners, which this organisation does not use (ADR-144). | An npm owner creates the `blockdotspace` organisation, publishes nothing by hand, mints the token, stores it in Infisical; the estate wires it. |

Releases are built on our self-hosted runners only, from a tag on `main`.
