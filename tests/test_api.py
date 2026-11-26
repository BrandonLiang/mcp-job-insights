"""Offline tests for the reusable library API."""

from __future__ import annotations

import pytest

from blind_client import BlindPost, TOPIC_SLUGS
from job_insights import JobInsightsAPI


class FakeBlindClient:
    """Small in-memory source client so API tests never access the network."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, str, int, str]] = []

    def get_company_topics(self, company: str) -> list[dict[str, str]]:
        return [
            {"topic": topic, "url": f"https://blind.invalid/{company}/{topic}"}
            for topic in TOPIC_SLUGS
        ]

    def search_blind(
        self, company: str, topic: str, limit: int = 10, query: str = ""
    ) -> list[BlindPost]:
        self.calls.append((company, topic, limit, query))
        if topic in {"culture", "work-life-balance"}:
            return [BlindPost("Tekion work culture", "https://blind.invalid/post/1", "culture and wlb", score=2)]
        return []

    def read_blind_post(self, url: str) -> dict[str, str]:
        return {"url": url, "title": "Example", "text": "post and comments"}


@pytest.mark.unit
def test_library_api_returns_company_topics_without_mcp() -> None:
    api = JobInsightsAPI(FakeBlindClient())

    topics = api.get_company_topics("Tekion")

    assert len(topics) == 10
    assert topics[0]["topic"] == "immigration-sponsorship"


@pytest.mark.unit
def test_search_and_read_methods_delegate_to_the_source_client() -> None:
    client = FakeBlindClient()
    api = JobInsightsAPI(client)

    posts = api.search_blind("Tekion", "culture", limit=3)
    post = api.read_blind_post("https://blind.invalid/post/1")

    assert posts[0]["url"] == "https://blind.invalid/post/1"
    assert client.calls == [("Tekion", "culture", 3, "")]
    assert post["text"] == "post and comments"


@pytest.mark.unit
def test_research_company_deduplicates_posts_across_topics() -> None:
    client = FakeBlindClient()
    api = JobInsightsAPI(client)

    result = api.research_company("Tekion", "culture and work-life balance")

    assert result["topics_searched"] == ["culture", "work-life-balance"]
    assert len(result["posts"]) == 1
    assert result["posts"][0]["url"] == "https://blind.invalid/post/1"
    assert result["posts"][0]["score"] > 2
    assert len(client.calls) == 2


@pytest.mark.unit
def test_deep_dive_preserves_empty_areas_as_empty_evidence() -> None:
    api = JobInsightsAPI(FakeBlindClient())

    result = api.deep_dive_company(
        "Tekion", areas=["immigration-sponsorship", "culture"]
    )

    assert result["areas"]["immigration-sponsorship"] == []
    assert len(result["areas"]["culture"]) == 1
    assert "not that the company has no such policy" in result["evidence_note"]


@pytest.mark.unit
def test_research_rejects_empty_question() -> None:
    api = JobInsightsAPI(FakeBlindClient())

    with pytest.raises(ValueError, match="question must not be empty"):
        api.research_company("Tekion", " ")
