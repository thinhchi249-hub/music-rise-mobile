"""Render a self-contained blue-ink music report from reviewed data."""

import argparse
from base64 import b64encode
from datetime import date
from html import escape
import json
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

ASSETS = Path(__file__).resolve().parents[1] / "assets"
BOARDS = (("ai", "AI 音乐飙升榜", "收录经核实有演唱或说唱的 AI 音乐"),
          ("original", "原创音乐飙升榜", "收录已核实原创来源的作品"))


def link(url, label):
    parsed = urlsplit(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError(f"链接须为公开网页地址：{url}")
    return f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(label)}</a>'


def table(label, headings, rows):
    cols = "".join(f'<th scope="col">{heading}</th>' for heading in headings)
    body = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows)
    return (
        f'<div class="scroll" role="region" aria-label="{label}" tabindex="0">'
        f"<table><thead><tr>{cols}</tr></thead><tbody>{body}</tbody></table></div>"
    )


def track_row(track):
    title = f"<strong>{escape(track['title'])}</strong>"
    title += f"<small>{escape(track['artist'])}</small>"
    if track.get("version"):
        title += f"<small>{escape(track['version'])}</small>"
    title += f"<small>{link(track['url'], track.get('link_label', '作品页'))}</small>"
    signals = "".join(f"<small>{escape(signal)}</small>" for signal in track["signals"])
    evidence = "".join(f"<small>{link(item['url'], item['label'])}</small>" for item in track["evidence"])
    return title, signals, evidence


def render_board(key, title, note, board):
    tracks = board["tracks"]
    content = (
        table(title, ("作品", "平台与变化", "入榜证据"), map(track_row, tracks))
        + '<p class="empty" data-no-match hidden>没有匹配的曲目。</p>'
        if tracks
        else f'<p class="empty">{escape(board["status"])}</p>'
    )
    return (
        f'<section class="panel" aria-labelledby="{key}">'
        f'<h2 id="{key}">{title}</h2><p class="note">{note}</p>{content}</section>'
    )


def render(data):
    sources = data["sources"]
    rows = [
        (
            link(source["url"], source["label"]) if source.get("url") else escape(source["label"]),
            escape(source["period"]),
            escape(source["status"]),
        )
        for source in sources
    ]
    template = Template((ASSETS / "report.html").read_text(encoding="utf-8"))
    paper = b64encode((ASSETS / "ink-paper.jpg").read_bytes()).decode("ascii")
    wash = b64encode((ASSETS / "panel-wash.webp").read_bytes()).decode("ascii")
    logo = b64encode((ASSETS / "header-logo.jpg").read_bytes()).decode("ascii")
    return template.substitute(
        date=date.fromisoformat(data["date"]).isoformat(),
        summary=escape(data["summary"]),
        paper=f"data:image/jpeg;base64,{paper}",
        wash=f"data:image/webp;base64,{wash}",
        logo=f"data:image/jpeg;base64,{logo}",
        boards="".join(render_board(key, title, note, data[key]) for key, title, note in BOARDS),
        source_count=len(sources),
        coverage=table("来源检查", ("平台与市场", "榜期／采集时间", "本轮状态"), rows)
        if rows else '<p class="empty">本轮暂无来源记录。</p>',
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    output = render(data)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
