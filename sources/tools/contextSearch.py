"""Explicitly selected cloud search for the browser agent."""
import os
from urllib.parse import urlsplit

import requests

from sources.errors import AgenticSeekError
from sources.tools.tools import Tools
from sources.utility import pretty_print


def _text(value):
    # The browser agent reads one Title/Snippet/Link field per line.
    return " ".join(value.split()) if isinstance(value, str) else ""


class ContextSearch(Tools):
    def __init__(self, api_key: str | None = None):
        super().__init__()
        self.tag = "web_search"
        self.name = "ContextSearch"
        self.description = "Cloud web search via Context.dev; search queries leave this device."
        key = os.getenv("CONTEXT_DEV_API_KEY") if api_key is None else api_key
        if not isinstance(key, str) or not key.strip() or "${" in key or "<MISSING:" in key:
            raise AgenticSeekError(
                "Web search not configured", "Context.dev requires CONTEXT_DEV_API_KEY.",
                fixes=["Set CONTEXT_DEV_API_KEY before starting the backend, or select WEB_SEARCH_PROVIDER=searxng. Relaunch the process or recreate the Docker backend after changing its environment."])
        self.api_key = key.strip()
        self.request_timeout = 15
        pretty_print("Context.dev is a cloud search provider: search queries, including request details and earlier task results, leave this device. API usage may incur charges.", color="warning")

    def execute(self, blocks: list[str], safety: bool = False) -> str:
        if not blocks or not isinstance(blocks[0], str):
            return "Error: No search query provided."
        query = blocks[0].strip()
        if not query:
            return "Error: Empty search query provided."
        failure = None
        results = []
        try:
            response = requests.post(
                "https://api.context.dev/v1/search",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={"query": query, "index": {"id": "web", "highlights": {}}, "limit": 10},
                timeout=self.request_timeout, allow_redirects=False)
            if response.status_code != 200:
                failure = AgenticSeekError(
                    "Web search unavailable", f"Context.dev returned HTTP {response.status_code}.",
                    fixes=["Check the Context.dev API key, available credits and service status."])
            else:
                data = response.json()
                if not isinstance(data, dict) or not isinstance(data.get("results"), list):
                    raise ValueError("Unexpected search response")
                for item in data["results"][:10]:
                    if not isinstance(item, dict):
                        raise ValueError("Unexpected search result")
                    value = item.get("url")
                    url = value.strip() if isinstance(value, str) else ""
                    parsed = urlsplit(url)
                    if parsed.scheme not in ("https", "http") or not parsed.netloc or any(c.isspace() for c in url):
                        raise ValueError("Search result has no web URL")
                    title = _text(item.get("title")) or "No Title"
                    highlights = item.get("highlights")
                    snippet = " ".join(_text(h) for h in highlights if _text(h)) if isinstance(highlights, list) else ""
                    snippet = snippet or _text(item.get("description"))
                    results.append(f"Title:{title}\nSnippet:{snippet}\nLink:{url}")
        except (requests.RequestException, ValueError, TypeError):
            failure = AgenticSeekError(
                "Web search unavailable", "Context.dev did not return a usable search response.",
                fixes=["Check the network connection and Context.dev service status."])
        if failure is not None:
            raise failure from None
        if not results:
            raise AgenticSeekError("No search results", "Context.dev found no results for this query.")
        return "\n\n".join(results)

    def execution_failure_check(self, output: str) -> bool:
        return output.startswith("Error")

    def interpreter_feedback(self, output: str) -> str:
        if self.execution_failure_check(output):
            return f"Web search failed: {output}"
        return f"Web search result:\n{output}"


if __name__ == "__main__":
    print(ContextSearch().execute(["Python official documentation"]))
