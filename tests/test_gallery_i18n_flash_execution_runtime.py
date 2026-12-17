"""Flash-Next execution page: runtime-only EN dictionary (no byte changes to the pinned page).

The page flash-next-execution-20261124/index.html is a published model-authored artifact whose
sha256 is fixed by tests/test_flash_next_ec64_update.py. English is applied at runtime by
shared/nav.js through window.fjsonRegisterPhrases + PAGE_DICTIONARIES, never by editing the page.
"""
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "flash-next-execution-20261124/index.html"
NAV = ROOT / "shared/nav.js"
DICT = ROOT / "shared/l10n/flash-next-execution-20261124.en.js"
LEGACY_TEST = ROOT / "tests/test_flash_next_ec64_update.py"


def _node():
    return os.environ.get("NODE") or shutil.which("node") or str(Path.home() / ".hermes/node/bin/node")


def _pinned():
    spec = importlib.util.spec_from_file_location("legacy_flash_next", LEGACY_TEST)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod._data()["agent_authored_summary"]


def test_pinned_page_sha256_is_still_the_published_artifact():
    pinned = _pinned()
    page = PAGE.read_bytes()
    assert hashlib.sha256(page).hexdigest() == pinned["published_sha256"], "pinned page was modified"
    import subprocess
    manifest=json.loads((PAGE.parent/'PUBLISHER-ATTRIBUTION.json').read_text())
    original=subprocess.run(['git','show',manifest['source_revision']+':'+manifest['file']],cwd=ROOT,capture_output=True,check=True).stdout
    assert hashlib.sha256(original).hexdigest()==manifest['source_published_sha256']
    page=original  # source/native identity; the exact public redaction is covered by the projection test
    start = page.index(b"<!-- fjson-gallery-integration:start -->")
    end = page.index(b"<!-- fjson-gallery-integration:end -->\n")
    document = page[:start] + page[end + len(b"<!-- fjson-gallery-integration:end -->\n"):]
    assert hashlib.sha256(document).hexdigest() == pinned["final_sha256"], "document portion was modified"


def test_dictionary_registers_well_formed_pairs():
    js = DICT.read_text(encoding="utf-8")
    assert "window.fjsonRegisterPhrases(pairs)" in js
    probe = (
        "global.window={fjsonRegisterPhrases:function(p){"
        "var bad=p.filter(function(x){return !Array.isArray(x)||x.length!==2||typeof x[0]!=='string'||typeof x[1]!=='string'||!x[0]||!x[1];});"
        "console.log(JSON.stringify({n:p.length,bad:bad.length,dup:p.length-new Set(p.map(function(x){return x[0];})).size}));"
        "}};require(process.argv[process.argv.length-1]);"
    )
    r = subprocess.run([_node(), "-e", probe, "--", str(DICT)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    data = json.loads(r.stdout)
    assert data["n"] > 400, data
    assert data["bad"] == 0 and data["dup"] == 0, data


def test_no_pair_has_identical_sides_except_deliberate():
    # The dictionary is generated to never carry symmetric pairs; enforce it.
    probe = (
        "global.window={fjsonRegisterPhrases:function(p){"
        "console.log(JSON.stringify(p.filter(function(x){return x[0]===x[1];})));"
        "}};require(process.argv[process.argv.length-1]);"
    )
    r = subprocess.run([_node(), "-e", probe, "--", str(DICT)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout) == []


def test_nav_exposes_hook_route_and_reapplies_translation_on_added_nodes():
    nav = NAV.read_text(encoding="utf-8")
    assert "window.fjsonRegisterPhrases = function(pairs)" in nav
    assert "PAGE_DICTIONARIES" in nav
    assert "'flash-next-execution-20261124/index.html': 'shared/l10n/flash-next-execution-20261124.en.js'" in nav
    assert "PHRASES.en[es] = en;" in nav and "translatePhrases(currentLang);" in nav
    assert "script.src = prefix + file;" in nav
    assert "translatePhrases(currentLang); decorateTables(currentLang);" in nav, "observer must re-translate added nodes"


def test_js_syntax_of_nav_and_dictionary():
    for path in (NAV, DICT):
        r = subprocess.run([_node(), "--check", str(path)], capture_output=True, text=True, timeout=60)
        assert r.returncode == 0, f"{path}: {r.stderr}"
