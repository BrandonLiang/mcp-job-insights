# Design principles

## Two interfaces, one implementation

The project keeps the public MCP interface separate from the internal Python
library API. The library owns the actual company research behavior; the MCP
server is a transport adapter that validates tool inputs, calls the library,
and returns results to an agent. This lets the same functionality serve both
agents through MCP tools and downstream Python code through importable library
APIs, without duplicating behavior or making library callers depend on MCP.

In M0, `job_insights.JobInsightsAPI` is the reusable orchestration API,
`blind_client.BlindClient` handles public Blind page access and parsing, and
`server.py` exposes those operations as FastMCP tools. Injecting a
`BlindClient` into `JobInsightsAPI` keeps the source boundary replaceable and
makes the library straightforward to test without network access.

```python
from job_insights import JobInsightsAPI

insights = JobInsightsAPI()
evidence = insights.research_company(
    "Tekion Corp", "culture and work-life balance", max_posts=5
)
```

M2 adds ``MyVisaJobsClient`` for public H-1B LCA and green-card LC employer
filing evidence. ``JobInsightsAPI.visa_sponsorship`` shapes the reusable
result and ``server.py`` exposes it as one MCP tool. As with Blind, the source
client owns HTTP policy, caching, request spacing, and HTML parsing. It checks
robots.txt before searching and returns a browser fallback when access is
blocked, permission cannot be verified, or the page layout is unknown. Counts
are historical filing records, not hires or a guarantee for a role; L-1/O-1
are explicitly outside the public filing data returned here.

Add future sources as separate clients and library services. Keep source
selection and research orchestration in the library layer; MCP wrappers
should stay thin and should not contain source-specific business logic.
