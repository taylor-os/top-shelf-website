"""Post-deploy check against PRODUCTION. Run ONLY after the merge (Task 18): python scripts/sitegen/postdeploy.py
Old URLs: keep must be 200, 410 must be 410, 301 must point at the target and the target must answer 200.
Then every sitemap <loc> and every llms.txt link must answer 200, and /preview/index.html must be 410. Exit 1 on any failure.
Any argument (such as --help) prints this text and exits without touching the network."""
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # so `python scripts/sitegen/postdeploy.py` works
from sitegen import build, redirects  # noqa: E402

SITE = "https://www.topshelfsolutions.io"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def head(url):
    """(status, Location) without following redirects."""
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "topshelf-postdeploy"})
    try:
        r = _opener.open(req, timeout=20)
        return r.status, r.headers.get("Location")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location")
    except Exception as e:  # network trouble is a failure, not a pass
        return f"ERR {e}", None


def main():
    bad = []

    def want(url, code, label):
        s, _ = head(url)
        if s != code:
            bad.append(f"{label}: {url} -> {s}, wanted {code}")

    for path in sorted(redirects.OLD_URLS):
        kind, target = redirects.decide(path)
        s, loc = head(SITE + path)
        if kind == "keep":
            if s != 200:
                bad.append(f"keep {path} -> {s}")
        elif kind == "410":
            if s != 410:
                bad.append(f"gone {path} -> {s}")
        else:
            if s != 301 or loc not in (SITE + target, target):
                bad.append(f"301 {path} -> {s} Location={loc}, wanted {SITE}{target}")
            want(SITE + target, 200, f"target of {path}")
    sitemap = (build.ROOT / "sitemap.xml").read_text(encoding="utf-8")
    llms = (build.ROOT / "llms.txt").read_text(encoding="utf-8")
    urls = set(re.findall(r"<loc>([^<]+)</loc>", sitemap)) | set(re.findall(r"\]\((https?://[^)\s]+)\)", llms))
    for u in sorted(urls):
        want(u, 200, "listed")
    want(SITE + "/preview/index.html", 410, "preview")
    print("\n".join(bad) or "all clear")
    print(f"checked {len(redirects.OLD_URLS)} old URLs, {len(urls)} listed URLs")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(__doc__)
        sys.exit(0)
    sys.exit(main())
