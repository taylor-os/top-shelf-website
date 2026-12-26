"""Every page a visitor can land on is tracked, so Taylor OS can show it. Run before each push that adds or changes a page:
python -m pytest scripts/tests/test_tracking.py"""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
NOT_OURS = {"demo", "websites", "assets", "docs", "renders-src", "scripts"}  # sample sites, app frames and working files
PAGES = sorted(p for p in ROOT.rglob("*.html")
               if p.relative_to(ROOT).parts[0] not in NOT_OURS and not p.relative_to(ROOT).parts[0].startswith((".", "google")))


def test_finds_the_main_pages():
    assert {"index.html", "crm.html", "contact.html", "thank-you.html"} <= {p.name for p in PAGES}


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.relative_to(ROOT).as_posix())
def test_page_is_tracked(page):
    s = page.read_text(encoding="utf-8")
    assert s.count("gtag('config', 'G-4QCCJ3HP11')") == 1
    assert s.count("googletagmanager.com/gtag/js?id=G-4QCCJ3HP11") == 1
    assert "window['ga-disable-G-4QCCJ3HP11'] = true" in s  # previews and tests stay out of the numbers
    assert s.count("assets/events.js?v=2") == 1
