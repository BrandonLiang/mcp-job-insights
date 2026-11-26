# Project status

## Current state

- M0 Blind core is implemented, live-verified, and pushed on branch `init`.
- The README roadmap now distinguishes implemented M0 tools from later planned milestones.
- Added the public Blind client and five FastMCP tools.
- Verified all five tools over stdio, live topic/post reads, comments, and a three-area deep dive.

## Active work

- Open a PR targeting `main`.

## Next steps

1. Open a PR targeting `main`.

## Key decisions

- Blind access is limited to public topic and post pages; `/search/`, authentication, and access-control workarounds are excluded.
- Empty search results are reported as lack of matching public evidence, never as proof that a policy does not exist.
- The follow-on checklist begins after M2–M4 because the M2 source tool is not yet implemented.
