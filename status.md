# Project status

## Current state

- The user confirms an M0 PR already exists; implementation and build changes are pushed to its `init` head branch.
- Added `JobInsightsAPI` as an importable library façade and reduced `server.py` to a FastMCP adapter.
- Added `pyproject.toml`, Python 3.12 pin, `uv.lock`, generated requirements export, Makefile/targets.mk, and unit/integration/e2e workflows.
- Verification passed: 5 offline unit tests, 1 MCP stdio integration test, and live e2e smoke against public Blind pages.

## Active work

- No implementation work is currently pending.

## Next steps

1. Review CI and respond to any feedback on the existing PR.

## Key decisions

- Blind access is limited to public topic and post pages; `/search/`, authentication, and access-control workarounds are excluded.
- Empty search results are reported as lack of matching public evidence, never as proof that a policy does not exist.
- The follow-on checklist begins after M2–M4 because the M2 source tool is not yet implemented.
- The current library API is `job_insights.JobInsightsAPI`; the MCP transport delegates to it.
