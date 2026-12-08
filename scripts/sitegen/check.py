"""Helpers the site tests share: the built page list, page text, sentences, JS without comments."""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # so `python scripts/sitegen/<x>.py` can import sitegen
from sitegen import build  # noqa: E402

_HIDDEN = re.compile(r"<(script|style)\b[^>]*>.*?</\1>|<!--.*?-->", re.S | re.I)
_BLOCK = re.compile(r"</?(?:p|li|h[1-6]|td|th|dt|dd|summary|figcaption|br|div)\b[^>]*>", re.I)
_TAG = re.compile(r"<[^>]+>")
_META_DESC = re.compile(r'<meta\s+name="description"\s+content="([^"]*)"', re.I)
_ALT = re.compile(r'\balt="([^"]*)"', re.I)
_JS_COMMENT = re.compile(
    r"""("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`)|//[^\n]*|/\*.*?\*/""", re.S)


def page_paths():
    return sorted(build.PAGES)


def read(path):
    return (build.ROOT / path).read_text(encoding="utf-8")


def visible_text(page_html):
    """What a visitor or a search result shows: body text, title, meta description and every alt.
    Block-level tags become line breaks so neighbouring list items never merge into one sentence."""
    extras = _META_DESC.findall(page_html) + _ALT.findall(page_html)
    text = _TAG.sub(" ", _BLOCK.sub("\n", _HIDDEN.sub(" ", page_html)))
    text = html.unescape(text + "\n" + "\n".join(extras))
    lines = (re.sub(r"[ \t\r\f\v]+", " ", ln).strip() for ln in text.split("\n"))
    return "\n".join(ln for ln in lines if ln)


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def js_strings(js):
    """The JS with its comments stripped (strings and URLs inside them are kept)."""
    return _JS_COMMENT.sub(lambda m: m.group(1) or "", js)
