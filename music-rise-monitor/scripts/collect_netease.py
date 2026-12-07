"""Read public NetEase chart pages and match the same recording by song ID."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from html import unescape
import json
import re
from urllib.request import urlopen

BEIJING = timezone(timedelta(hours=8))
CHARTS = {"original": (2884035, "原创榜"), "rise": (19723756, "飙升榜")}


def collect(chart):
    chart_id, name = chart
    url = f"https://music.163.com/discover/toplist?id={chart_id}"
    result = {"chart": name, "chart_id": chart_id, "url": url}
    try:
        with urlopen(url, timeout=15) as response:
            page = response.read().decode("utf-8")
        title = re.search(r'<meta property="og:title" content="([^"]+)"', page)
        update = re.search(r'最近更新：(\d+月\d+日)（([^）]+)）', page)
        data = re.search(
            r'<textarea[^>]*id="song-list-pre-data"[^>]*>(.*?)</textarea>',
            page,
            re.DOTALL,
        )
        if not (title and title[1].startswith(name + " -") and update and data):
            raise ValueError("榜名、更新日期或曲目列表缺失")
        songs = json.loads(unescape(data[1]))
        if not songs:
            raise ValueError("曲目列表为空")
        rows = [
            {
                "rank": rank,
                "id": song["id"],
                "title": song["name"],
                "artists": [artist["name"] for artist in song["artists"]],
                "url": f"https://music.163.com/song?id={song['id']}",
            }
            for rank, song in enumerate(songs, start=1)
        ]
        result.update(
            status="ok",
            update_label=f"{update[1]}（{update[2]}）",
            rows=rows,
        )
    except (OSError, ValueError, TypeError, KeyError) as error:
        result.update(status="unavailable", error=str(error))
    result["collected_at"] = datetime.now(BEIJING).isoformat(timespec="seconds")
    return result


def main():
    with ThreadPoolExecutor(max_workers=2) as pool:
        original, rise = pool.map(collect, CHARTS.values())
    matches = None
    if original["status"] == rise["status"] == "ok":
        original_ranks = {row["id"]: row["rank"] for row in original["rows"]}
        matches = [
            {**row, "rise_rank": row["rank"], "original_rank": original_ranks[row["id"]]}
            for row in rise["rows"]
            if row["id"] in original_ranks
        ]
        for match in matches:
            del match["rank"]
    print(
        json.dumps(
            {"original": original, "rise": rise, "original_on_rise": matches},
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
