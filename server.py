"""FastMCP server exposing public Blind company research evidence."""

from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from blind_client import BlindClient, BlindPost, post_to_dict, topics_for_question

SERVER_NAME = "job-insights"
DEFAULT_POST_LIMIT = 10
MAX_POSTS_PER_AREA = 20

mcp = FastMCP(SERVER_NAME)
blind = BlindClient()


def _rank_posts(posts: list[BlindPost], question: str, limit: int) -> list[dict[str, object]]:
    """Rank evidence for the question while preserving each post's source."""
    words = [word for word in question.lower().replace("?", " ").split() if len(word) > 2]
    ranked = []
    for post in posts:
        data = post_to_dict(post)
        text = f"{post.title} {post.text}".lower()
        data["score"] = post.score + sum(text.count(word) for word in set(words))
        ranked.append(data)
    return sorted(ranked, key=lambda row: int(row["score"]), reverse=True)[:limit]


@mcp.tool()
def get_company_topics(company: str) -> list[dict[str, str]]:
    """List the 10 known Blind topic page URLs for a company; makes no network request."""
    return blind.get_company_topics(company)


@mcp.tool()
def search_blind(company: str, topic: str, limit: int = DEFAULT_POST_LIMIT) -> list[dict[str, Any]]:
    """Search one public topic page locally for one company; never calls Blind /search/."""
    posts = blind.search_blind(company, topic, limit)
    return [post_to_dict(post) for post in posts]


@mcp.tool()
def read_blind_post(url: str) -> dict[str, str]:
    """Read one public post and its available comments, capped at about 6,000 characters."""
    return blind.read_blind_post(url)


@mcp.tool()
def research_company(
    company: str,
    question: str,
    max_posts: int = DEFAULT_POST_LIMIT,
) -> dict[str, Any]:
    """Return topic-matched Blind evidence for a natural-language question, not a verdict."""
    if not question.strip():
        raise ValueError("question must not be empty")
    if not 1 <= max_posts <= MAX_POSTS_PER_AREA:
        raise ValueError(f"max_posts must be between 1 and {MAX_POSTS_PER_AREA}")
    topics = topics_for_question(question)
    results = []
    seen_urls: set[str] = set()
    for topic in topics:
        posts = blind.search_blind(company, topic, max_posts, query=question)
        for result in _rank_posts(posts, question, max_posts):
            url = str(result["url"])
            if url not in seen_urls:
                seen_urls.add(url)
                results.append(result)
    results.sort(key=lambda row: int(row["score"]), reverse=True)
    return {
        "company": company,
        "question": question,
        "topics_searched": topics,
        "posts": results[:max_posts],
        "evidence_note": (
            "Blind posts are anonymous and self-selected; these results are leads, "
            "not a representative survey or a factual verdict. Cite the linked threads."
        ),
    }


@mcp.tool()
def deep_dive_company(
    company: str,
    areas: list[str] | None = None,
    max_posts_per_area: int = 5,
) -> dict[str, Any]:
    """Return public Blind evidence grouped by requested checklist areas (all 10 by default)."""
    if not 1 <= max_posts_per_area <= MAX_POSTS_PER_AREA:
        raise ValueError(f"max_posts_per_area must be between 1 and {MAX_POSTS_PER_AREA}")
    available = list(blind.get_company_topics(company))
    topic_names = [item["topic"] for item in available]
    selected = topic_names if areas is None else areas
    unknown = sorted(set(selected) - set(topic_names))
    if unknown:
        raise ValueError(f"Unknown areas: {', '.join(unknown)}. Choose from: {', '.join(topic_names)}")
    results = {}
    for topic in selected:
        posts = blind.search_blind(company, topic, max_posts_per_area)
        results[topic] = [post_to_dict(post) for post in posts]
    return {
        "company": company,
        "areas": results,
        "evidence_note": (
            "Blind posts are anonymous and self-selected. Empty areas mean no matching "
            "public posts were found on that topic page, not that the company has no such policy."
        ),
    }


if __name__ == "__main__":
    mcp.run()
