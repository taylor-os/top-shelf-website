"""Tests for the site's JS, run through node. Skipped when node isn't installed."""
import json
import re
import shutil
import subprocess

import pytest

from sitegen import build

pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")


def js(module, call):
    """Require `module` (a path from the repo root) in node and return JSON.parse of m.<call>."""
    path = (build.ROOT / module).as_posix()
    out = subprocess.run(["node", "-e", f"const m=require({json.dumps(path)});console.log(JSON.stringify(m.{call}))"],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


@pytest.mark.parametrize("args,total", [
    ({"users": "1-10"}, 99),
    ({"users": "1-10", "phone": True, "lines": 1}, 198),
    ({"users": "1-10", "phone": True, "lines": 1, "ledgerpro": True}, 248),
    ({"users": "11-25", "phone": True, "lines": 2, "ledgerpro": True}, 447),
    ({"users": "11-25", "ledgerpro": True}, 249),
    ({"users": "1-10", "phone": True, "lines": 0}, 198),
    ({"users": "1-10", "phone": True, "lines": -3}, 198),
    ({"users": "1-10", "phone": True, "lines": "2.7"}, 297),
    ({"users": "1-10", "phone": True, "lines": 99}, 99 + 99 * 20),
    ({"users": "1-10", "phone": False, "lines": 5}, 99),
    ({"users": "26+", "phone": True}, None),
    ({"users": "lots"}, None),
])
def test_bundle_total(args, total):
    assert js("assets/site/pricing.js", f"bundleTotal({json.dumps(args)})") == total


def test_prices_match_content():
    """pricing.js carries the price table once (Task 12 reuses it); it must equal the content values."""
    pr = build.C["pricing"]
    money = lambda s: int(re.sub(r"\D", "", s))
    tiers = pr["plan"]["tiers"]
    addons = {a["key"]: a["price"] for a in pr["addons"]}
    assert js("assets/site/pricing.js", "PRICES") == {
        "crm": {"1-10": money(tiers[0]["price"]), "11-25": money(tiers[1]["price"])},
        "phone": addons["phone"], "ledgerpro": addons["ledgerpro"]}


@pytest.mark.parametrize("raw,n", [(0, 1), (-3, 1), ("2.7", 2), ("x", 1), (99, 20), (7, 7)])
def test_clamp_lines(raw, n):
    assert js("assets/site/pricing.js", f"clampLines({json.dumps(raw)})") == n
