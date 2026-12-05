"""One keyless lookup against FoxAPIs. No Home Assistant imports, so it can be tested alone."""

from __future__ import annotations

import json
from typing import Any

from .const import ENDPOINT


class LookupFailed(Exception):
    """The lookup did not produce a result (refused, daily limit, or unreachable)."""


def parse(raw: str) -> dict[str, Any]:
    """Read a plain or event-stream answer and return the matches."""
    lines = [line[5:] for line in raw.splitlines() if line.startswith("data:")]
    try:
        result = json.loads(lines[-1] if lines else raw)["result"]
        if result.get("isError") or "structuredContent" not in result:
            content = result.get("content") or [{}]
            raise LookupFailed(str(content[0].get("text", "refused")).split("\n")[0])
        data = result["structuredContent"]
        matches = data["results"]
    except (ValueError, KeyError, TypeError, IndexError, AttributeError) as err:
        raise LookupFailed("unreadable answer") from err
    return {"matches": matches, "more": bool(data.get("more")), "lookups_left": data.get("lookups_left")}


async def search(session: Any, company: str) -> dict[str, Any]:
    """Look up layoff notices by employer name."""
    body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": "free_warn_search", "arguments": {"company": company}},
    }
    headers = {"Accept": "application/json, text/event-stream", "User-Agent": "ha-foxapis-layoffs"}
    try:
        async with session.post(ENDPOINT, json=body, headers=headers, timeout=_timeout()) as response:
            response.raise_for_status()
            raw = await response.text()
    except Exception as err:  # network and HTTP errors are all "no result"
        raise LookupFailed("FoxAPIs could not be reached") from err
    return parse(raw)


def _timeout() -> Any:
    import aiohttp

    return aiohttp.ClientTimeout(total=60)


def latest_date(matches: list[dict[str, Any]]) -> str | None:
    """Return the newest notice date among the matches."""
    dates = [m["date"] for m in matches if isinstance(m.get("date"), str) and len(m["date"]) == 10]
    return max(dates) if dates else None
