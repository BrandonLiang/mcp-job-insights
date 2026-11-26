# Project status

## Current state

- M0 Blind core is implemented, live-verified, and pushed on branch `init`.
- The README roadmap now distinguishes implemented M0 tools from later planned milestones.
- Added the public Blind client and five FastMCP tools.
- Verified all five tools over stdio, live topic/post reads, comments, and a three-area deep dive.

## Active work

- PR creation is blocked because the connected GitHub app cannot access `BrandonLiang/mcp-job-insights`; the `init` branch is pushed and ready.

## Next steps

1. Connect `BrandonLiang/mcp-job-insights` to the GitHub integration, then open the PR from `init` to `main`.

## Key decisions

- Blind access is limited to public topic and post pages; `/search/`, authentication, and access-control workarounds are excluded.
- Empty search results are reported as lack of matching public evidence, never as proof that a policy does not exist.
- The follow-on checklist begins after M2–M4 because the M2 source tool is not yet implemented.
