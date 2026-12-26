# Blockspace SDKs. Enter the dev shell first: `nix develop` (or prefix `nix develop -c`).
#   just generate        regenerate both SDKs from contract/platform.openapi.yaml
#   just check-drift     fail if the contract pin or the generated code is stale
#   just test            both SDKs' tests against the Prism mock, plus strict type checks (unit tier)
#   just test-unit | test-integration | test-e2e [pytest args]   one Python tier
#   just test-typescript-smoke                                    TypeScript reads against a live gateway
#   just mock            serve the contract on http://127.0.0.1:4010
#   just update-contract <backend-core ref>   vendor a new contract (needs gh access to backend-core)

set shell := ["bash", "-euo", "pipefail", "-c"]

default:
    @just --list

# The pinned generator (hash-checked) in .tools/.
tools:
    test -x .tools/bin/openapi-python-client || uv venv -q -p python3.13 .tools
    VIRTUAL_ENV=.tools uv pip install -q --require-hashes -r tools/generator-requirements.txt
    cd tools/mock && npm ci --no-audit --no-fund --ignore-scripts
    if [ -d typescript ]; then cd typescript && npm ci --no-audit --no-fund --ignore-scripts; fi

generate: tools
    if [ -d python ]; then rm -rf python/src/blockspace/_generated && PATH="$PWD/.tools/bin:$PATH" openapi-python-client generate \
      --path contract/platform.openapi.yaml --config tools/openapi-python-client.yaml --meta none \
      --output-path python/src/blockspace/_generated; fi
    if [ -d typescript ]; then cd typescript && npm run -s generate; fi
    .tools/bin/python tools/gen_operations.py contract/platform.openapi.yaml

check-drift: generate
    cd contract && sha256sum -c platform.openapi.yaml.sha256
    git add -N .
    git diff --exit-code --stat HEAD || { echo "::error::generated code is stale: run 'just generate' and commit"; exit 1; }

test-python:
    cd python && uv sync -q --frozen && uv run -q mypy && uv run -q pytest -q -m unit

# The Python test tiers (pytest markers; README "Tests"). Extra arguments go to
# pytest, relative to python/: `just test-integration --junitxml=../integration.xml`.
test-unit *args:
    cd python && uv sync -q --frozen && uv run -q pytest -m unit {{args}}

test-integration *args:
    cd python && uv sync -q --frozen && uv run -q pytest -m integration -rs {{args}}

test-e2e *args:
    cd python && uv sync -q --frozen && uv run -q pytest -m e2e -rs {{args}}

# The TypeScript smoke test of the reads (BLOCKSPACE_BASE_URL, BLOCKSPACE_API_KEY).
test-typescript-smoke:
    cd typescript && npm run -s test:integration

test-typescript:
    cd typescript && npm run -s build && npm test

test:
    if [ -d python ]; then just test-python; fi
    if [ -d typescript ]; then just test-typescript; fi

mock host="127.0.0.1" port="4010":
    tools/mock/node_modules/.bin/prism mock -h {{host}} -p {{port}} contract/platform.openapi.yaml

# Packages into dist/ (what the publish workflow uploads).
build:
    rm -rf dist && mkdir -p dist
    if [ -d python ]; then cd python && uv build -q --build-constraints build-constraints.txt --require-hashes --out-dir ../dist; fi
    if [ -d typescript ]; then cd typescript && npm run -s build && npm pack -q --pack-destination ../dist; fi

update-contract ref:
    gh api -H 'Accept: application/vnd.github.raw' "repos/BLOCKdotSPACE/backend-core/contents/contracts/platform.openapi.yaml?ref={{ref}}" > contract/platform.openapi.yaml
    sha=$(gh api "repos/BLOCKdotSPACE/backend-core/commits/{{ref}}" --jq .sha); printf 'repository: BLOCKdotSPACE/backend-core\npath: contracts/platform.openapi.yaml\nref: %s\n' "$sha" > contract/SOURCE
    cd contract && sha256sum platform.openapi.yaml > platform.openapi.yaml.sha256
    just generate
