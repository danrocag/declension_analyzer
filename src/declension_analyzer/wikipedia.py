"""Fetch the plain text of a German Wikipedia article through the MediaWiki API (TextExtracts)."""
import requests

API = "https://de.wikipedia.org/w/api.php"
#: A descriptive User-Agent, as Wikimedia asks of automated clients. It carries no personal data.
USER_AGENT = "declension-analyzer/0.1"
TIMEOUT = 30  # seconds


class ArticleNotFound(Exception):
    """The German Wikipedia has no article of that title."""


def fetch_extract(title: str) -> tuple[str, str]:
    """The article's title (after redirects) and its plain-text extract."""
    response = requests.get(
        API,
        params={
            "action": "query",
            "prop": "extracts",
            "explaintext": 1,
            "redirects": 1,
            "titles": title,
            "format": "json",
            "formatversion": 2,
        },
        headers={"User-Agent": USER_AGENT},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    pages = response.json().get("query", {}).get("pages", [])
    if not pages or pages[0].get("missing") or pages[0].get("invalid") or "extract" not in pages[0]:
        raise ArticleNotFound(title)
    return pages[0]["title"], pages[0]["extract"]
