"""Build the byst.life static pages from content/*.md.

Usage (from the repository root):
    python3 tools/build.py

Needs the `markdown` package (pip install markdown). Writes index.html,
privacy/index.html, terms/index.html and account-deletion/index.html.
content/privacy.md and content/terms.md are copies of the app repository's
legal/privacy/privacy-policy.ko.md and legal/terms/terms-of-service.ko.md;
copy them again whenever those change.
"""

from html import escape
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent

PAGES = [
    # (source, output directory, page title)
    ("index.md", "", "BYST 사주코드"),
    ("privacy.md", "privacy", "개인정보 처리방침"),
    ("terms.md", "terms", "이용약관"),
    ("account-deletion.md", "account-deletion", "계정 삭제 안내"),
]

NAV = [
    ("/privacy/", "개인정보 처리방침"),
    ("/terms/", "이용약관"),
    ("/account-deletion/", "계정 삭제"),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="site-header">
  <a class="brand" href="/"><img src="/assets/emblem.png" alt="" width="36" height="36">BYST</a>
  <nav>{nav}</nav>
</header>
<main class="{main_class}">
{body}
</main>
<footer class="site-footer">
  <p>64비트(주) · 대표자 이동원</p>
  <p>인천광역시 영종구 영종대로162번길 20, 305호 F06 (운서동, 스타힐스빌딩)</p>
  <p>문의 <a href="mailto:64bitcorp.dev@gmail.com">64bitcorp.dev@gmail.com</a></p>
  <p>© 64BIT Corp.</p>
</footer>
</body>
</html>
"""


def render(source: str, out_dir: str, title: str) -> None:
    text = (ROOT / "content" / source).read_text(encoding="utf-8")
    # The legal documents carry an internal "> 상태: ..." note; keep it off the site.
    text = "\n".join(
        line for line in text.splitlines() if not line.startswith("> 상태:")
    )
    body = markdown.markdown(text, extensions=["tables", "sane_lists"])
    # Wrap tables so wide ones scroll on phones instead of breaking the layout.
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace(
        "</table>", "</table></div>"
    )
    current = ' aria-current="page"'
    nav = "".join(
        f'<a href="{href}"{current if href == f"/{out_dir}/" else ""}>{label}</a>'
        for href, label in NAV
    )
    page_title = title if source == "index.md" else f"{title} | BYST"
    html = TEMPLATE.format(
        title=escape(page_title),
        description=escape(f"BYST 사주코드 {title}" if source != "index.md" else "타고난 나와 지금의 나를 함께 보는 사주 앱, BYST"),
        nav=nav,
        main_class="home" if source == "index.md" else "doc",
        body=body,
    )
    target = ROOT / out_dir / "index.html" if out_dir else ROOT / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    print(f"wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    for page in PAGES:
        render(*page)
