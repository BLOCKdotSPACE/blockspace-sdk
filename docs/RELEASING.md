# Releasing

A tag publishes: `py-v<version>` the Python package to PyPI, `ts-v<version>`
the TypeScript package to npm. The version in the tag must equal the one in
`python/pyproject.toml` or `typescript/package.json`, and the tagged commit
must be on `main`. Only the DevOps Team may create these tags (a tag ruleset),
and a DevOps Team member other than the one who pushed it approves the run
(environment `release`).

The workflows (`ci`, `publish`), the rulesets and the environment are managed
by Scribbitt/infrastructure (`nix/github/`, ADR-186) and written here by its
estate. Change them there, not here.

How each registry is reached:

| Registry | Credential | One-time setup (an owner of the registry) |
|---|---|---|
| PyPI `blockspace` | Trusted publishing (OIDC), no token. | Add a pending trusted publisher: owner `BLOCKdotSPACE`, repository `blockspace-sdk`, workflow `publish.yml`, **environment `release` (mandatory: without it any workflow in the repository could publish)**. |
| npm `@blockdotspace/sdk` | A granular access token: publish on this one package only, short expiry. The `release` environment's secret `NPM_TOKEN`, from Infisical through the estate. npm's own trusted publishing and provenance need GitHub-hosted runners, which this organisation does not use (ADR-144). | Create the npm organisation `blockdotspace`; mint the token; store it in Infisical; the estate wires it. |

The publishing jobs never check out the repository: they upload the packages
the credential-free build job made, with `uv` and `npm` from a pinned nixpkgs,
from an empty directory, to the registries named explicitly.

## Contract updates

`just update-contract <backend-core ref>` vendors a new contract (needs read
access to Scribbitt/backend-core) and regenerates. CI checks only that the
generated code matches the vendored contract; that the vendored contract is
backend-core's at `contract/SOURCE` is checked by the reviewer of the pull
request (`git diff` of `contract/`).
