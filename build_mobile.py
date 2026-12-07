"""Build the mobile entry page from a reviewed music report."""

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "music-rise-monitor" / "scripts"))
from render_report import render

HEAD = """
<meta name="theme-color" content="#f7f2e9">
<link rel="manifest" href="./manifest.webmanifest">
<link rel="apple-touch-icon" href="./icon-192.png">
"""
REGISTER = """
<script>
if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('./sw.js').catch(error => {
    console.warn('离线缓存暂不可用', error);
  });
}
</script>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Reviewed daily report JSON or rendered HTML")
    args = parser.parse_args()
    if args.report.suffix == ".html":
        html = args.report.read_text(encoding="utf-8")
    else:
        import json
        html = render(json.loads(args.report.read_text(encoding="utf-8")))
    if '<div class="boards">' not in html or "</head>" not in html or "</body>" not in html:
        parser.error("Provide a report produced by the music-rise-monitor renderer.")
    if '<link rel="manifest"' not in html:
        html = html.replace("</head>", HEAD + "</head>", 1)
        html = html.replace("</body>", REGISTER + "</body>", 1)
    (ROOT / "docs" / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
