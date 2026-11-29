# Project status

## Current state

- Fixed PR #1 CI setup failure: `astral-sh/setup-uv@v10` is not a resolvable Git tag; CI and release workflows now pin the published `v10.4.0` tag.

- The user confirms an M0 PR already exists; implementation and build changes are pushed to its `init` head branch.
- Added `JobInsightsAPI` as an importable library façade and reduced `server.py` to a FastMCP adapter.
- Added `pyproject.toml`, Python 3.12 pin, `uv.lock`, generated requirements export, Makefile/targets.mk, and unit/integration/e2e workflows.
- Verification passed: 5 offline unit tests, 1 MCP stdio integration test, and live e2e smoke against public Blind pages.
- Self-review fixes are implemented: the roadmap exercise uses only M0 tools, and topic-card company matching is a contiguous normalized token sequence that supports acronyms and fails closed if no usable token exists.
- Added regression coverage for HP, 3M, AT&T, and an unmatchable one-character company name.
- Verification passed: 9 offline unit tests, 1 MCP stdio integration test, and fresh-cache live e2e smoke against public Blind pages.
- Self-review finding addressed: the live e2e smoke check now requires non-empty post text and respects the 6,000-character cap without assuming every chosen public post has comments.
- README now documents the free Levels.fyi individual MCP setup for Claude Code, and distinguishes it from the separate employer benchmark MCP endpoint.
- Added planned M5 for packaging and publishing `mcp-job-insights` to the official MCP Registry, and documented registry-based installation as the planned end-user path while retaining local setup instructions for contributors.
- Added `update-requirements` as the shared prerequisite for documented make commands. It creates or validates the Python 3.12 venv, then synchronizes `requirements.txt` into it before running the requested task.
- Expanded M5 in README with registry identity and PyPI ownership marker, versioned PyPI release, `server.json` packaging/validation, `mcp-publisher` publishing, and registry verification/install-guide updates.
- Added GitHub Actions CI for unit/integration checks on pushes and pull requests, plus a version-checked tagged release pipeline for PyPI Trusted Publishing and MCP Registry OIDC publication. Added the registry listing draft and `server.json` metadata to the repo. External setup remains: configure PyPI Trusted Publishing and confirm the package name is available.
- Release preparation checks now also ensure `server.json` references the pyproject PyPI name and that the README's `mcp-name` marker matches the Registry identity.

## Active work

- CI workflows and the Registry manifest draft are implemented; first package/Registry publication is still pending external account configuration.

## Next steps

1. Configure PyPI Trusted Publishing for `BrandonLiang/mcp-job-insights` with workflow `.github/workflows/release.yml` and environment `pypi`.
2. Confirm the PyPI distribution name `job-insights` is available/owned, then publish a version-matched `vX.Y.Z` tag after CI is green.

## Key decisions

- Blind access is limited to public topic and post pages; `/search/`, authentication, and access-control workarounds are excluded.
- Empty search results are reported as lack of matching public evidence, never as proof that a policy does not exist.
- The follow-on checklist begins after M2–M4 because the M2 source tool is not yet implemented.
- The current library API is `job_insights.JobInsightsAPI`; the MCP transport delegates to it.
