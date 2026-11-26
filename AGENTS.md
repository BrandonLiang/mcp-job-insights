# Repository guidance

- Keep the MCP server focused on public, permitted company pages and official APIs.
- Do not fetch Blind `/search/` routes, use login cookies, impersonate a browser, or bypass access controls.
- Fetch and honor `robots.txt`; fail closed if permission cannot be determined.
- Identify requests honestly, space uncached requests, cache responses for six hours, and report access blocks clearly.
- Keep evidence and source URLs in results. Anonymous posts are self-selected and should not be presented as representative facts.
- Keep research logic in the importable `job_insights` library and keep `server.py` as a thin MCP transport adapter.
- Use Python 3.12 for the virtual environment; define dependencies in `pyproject.toml` and resolve them with `uv`.
- Use four-space Python indentation and keep documentation synchronized with tool behavior.
- Run `make unit`, `make integration`, and `make e2e` for their corresponding verification scopes. `make e2e` makes live Blind requests.
