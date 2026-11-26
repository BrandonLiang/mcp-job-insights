# Project status

## Current state

- M0 Blind core is implemented and live-verified on branch `init`.
- The README roadmap now distinguishes implemented M0 tools from later planned milestones.
- Added the public Blind client and five FastMCP tools.
- Verified all five tools over stdio, live topic/post reads, comments, and a three-area deep dive.

## Active work

- Commit, push, and open a PR.

## Next steps

1. Commit and push `init`.
2. Open a PR targeting `main`.

## Key decisions

- Blind access is limited to public topic and post pages; `/search/`, authentication, and access-control workarounds are excluded.
- Empty search results are reported as lack of matching public evidence, never as proof that a policy does not exist.
