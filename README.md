# shopvirge-client

API clients for the [ShopVirge](https://shopvirge.com) backend, generated from its OpenAPI spec.

| Path           | What                                                                          | Published as                                                                                            |
| -------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| `openapi.json` | The spec both clients are generated from (`https://api.shopvirge.com/openapi.json`) | —                                                                                                       |
| `npm/`         | TypeScript client, generated with `@hey-api/openapi-ts`                       | [`@shopvirge/shopvirge-client`](https://www.npmjs.com/package/@shopvirge/shopvirge-client) on npm       |
| `python/`      | Python client, generated with `openapi-python-client`                         | [`shop-virge-api-client`](https://pypi.org/project/shop-virge-api-client/) on PyPI                      |

## Releasing the npm client

Versions follow `info.version` in `openapi.json`, so a backend release that bumps the API version produces a client with the same version.

1. Update the spec and regenerate, from `npm/`:
    - `pnpm generate:live` fetches the live spec into `openapi.json`, regenerates `src/api/generated` and syncs `package.json` to the spec version, or
    - drop a spec into `openapi.json` yourself and run `pnpm generate && pnpm sync-version`.

    `pnpm generate` formats `openapi.json` with prettier, so a spec diff only shows real API changes.
2. Open a pull request. CI checks that the committed spec is formatted and the generated code and version match it, then typechecks, lints, builds and tests.
3. Merge. If the version in `npm/package.json` is not on npm yet, the publish workflow publishes it with provenance and creates a `npm-v<version>` GitHub release. Nothing is published when the version already exists.

Publishing authenticates with npm Trusted Publishing (OIDC), configured on npmjs.com for this repository and the `publish-npm.yml` workflow. No npm token is stored in GitHub.

## Releasing the Python client

The package version follows `info.version` in `openapi.json`, like the npm client. Both clients are generated from the same spec.

1. Update `openapi.json` (see above) and regenerate, from `python/`:
    - `uv sync`
    - `uv run python scripts/generate.py` regenerates `shop_virge_api_client/` and syncs the version in `pyproject.toml` to the spec version
    - `uv lock` updates the project version in `uv.lock`

    The generator gives FastAPI's `X-Input` / `X-Output` schema pairs distinct titles on a temporary copy of the spec; without that, `ShopConfig` and every schema referencing it disappear from the client.
2. Open a pull request. CI checks that the generated code and version match the committed spec, then lints, tests and builds.
3. Merge. If the version in `python/pyproject.toml` is not on PyPI yet, the publish workflow builds and publishes it and creates a `python-v<version>` GitHub release. Nothing is published when the version already exists.

Publishing authenticates with PyPI Trusted Publishing (OIDC), configured on pypi.org for this repository, the `publish-python.yml` workflow and the `pypi` GitHub environment. No PyPI token is stored in GitHub.

## Requirements

Node 22 (`.nvmrc`) and pnpm (`corepack enable` picks the version from `npm/package.json`).
