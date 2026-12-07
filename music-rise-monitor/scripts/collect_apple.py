"""Collect Apple Music's public, storefront-specific Top Songs feeds."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
import re
from urllib.error import HTTPError
from urllib.request import urlopen

BEIJING = timezone(timedelta(hours=8))
DEFAULT_MARKETS = "cn hk tw us ca gb de jp kr in id br mx ae ng au".split()


def read_feed(url):
    for attempt in range(2):
        try:
            with urlopen(url, timeout=12) as response:
                return json.load(response)["feed"]
        except OSError as error:
            if attempt or (isinstance(error, HTTPError) and error.code not in {502, 503, 504}):
                raise


def collect(market):
    url = f"https://rss.marketingtools.apple.com/api/v2/{market}/music/most-played/100/songs.json"
    result = {
        "platform": "Apple Music",
        "chart": "Top Songs",
        "market": market,
        "url": url,
    }
    try:
        feed = read_feed(url)
        if feed["country"].lower() != market or not feed["results"]:
            raise ValueError("返回的市场不符或榜单为空")
        rows = [
            {
                "rank": rank,
                "id": song["id"],
                "title": song["name"],
                "artists": [song["artistName"]],
                "url": song["url"],
            }
            for rank, song in enumerate(feed["results"], start=1)
        ]
        result.update(status="ok", feed_updated=feed["updated"], rows=rows)
    except (OSError, ValueError, TypeError, KeyError) as error:
        result.update(status="unavailable", error=str(error))
    result["collected_at"] = datetime.now(BEIJING).isoformat(timespec="seconds")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markets", nargs="*", help="Two-letter Apple storefront codes")
    args = parser.parse_args()
    markets = list(dict.fromkeys(code.lower() for code in (args.markets or DEFAULT_MARKETS)))
    if any(not re.fullmatch("[a-z]{2}", market) for market in markets):
        parser.error("Use two-letter storefront codes, such as us or jp.")
    with ThreadPoolExecutor(max_workers=8) as pool:
        charts = list(pool.map(collect, markets))
    print(json.dumps(charts, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
