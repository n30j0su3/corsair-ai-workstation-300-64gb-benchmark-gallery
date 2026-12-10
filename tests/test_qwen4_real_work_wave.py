"""2026-12-09 gallery wave: Qwen4-35B-A3B real-work session.

Guards eight contracts for the campaign page, the source sheet, the sanitized
artifacts, the shared navigation and the gallery's Fast uplift. The tests are
read-only: they never rewrite the evidence they check.
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WAVE_ID = "qwen4-35b-a3b-real-work-20261209"
WAVE_DIR = ROOT / WAVE_ID
WAVE_DATA = WAVE_DIR / "data.json"
WAVE_PAGE = WAVE_DIR / "index.html"
SHEET = WAVE_DIR / "SOURCE-SHEET.json"
ARTIFACTS = WAVE_DIR / "artifacts"
SHOTS = WAVE_DIR / "shots"
SUMS = WAVE_DIR / "SHA256SUMS"
NAV = ROOT / "shared" / "nav.js"
GALLERY = ROOT / "data" / "gallery-v2.json"
PREVIOUS_WAVE = "qwen4-inkling-wave-20261205"

# Pinned from the model host's SHA256SUMS receipt, never from the published copies.
ORIGINAL_SHA256 = {
    "qwen4-35b-a3b-landing.html": "03b1a2ab2a9a2a800096a7d73601e61fcfb7f60f8be42520da4bc31ac1fea359",
    "qwen4-35b-a3b-premium-2.html": "595de15ef009a1299f403fb86e1e54f631e155e674bf355fdcf2515c1fa1a99b",
    "qwen4-35b-a3b-premium-3.html": "fabc4944c43aa658df2087c7ba3a17d6472e26f2eaf12321c400ad8828a03577",
    "qwen4-35b-a3b-final-2027.html": "9307bf231a00c799c26fca131c0ae216e5e396658af81d639c32a832ec424280",
}
PUBLISHED_SHA256 = {
    "qwen4-35b-a3b-landing.html": "e84f69af98c464e736eafb7ff23506f6b5899b99afc0e6cff71f61de79eb1a1c",
    "qwen4-35b-a3b-premium-2.html": "ce597dd0345a82f949750b2e3aa95909235f95ecf0d8b3e0101d07115fe68ae4",
    "qwen4-35b-a3b-premium-3.html": "aa91cb4008a91e99a45635cdb13f01930da55bccf2997a5c9620e05e5af429c5",
    "qwen4-35b-a3b-final-2027.html": "d5ee3e9f56c3320d45ab9842a35af37c7042091e3afc01760925323e07407fa3",
}
FORBIDDEN = [
    re.compile(r"127\.0\.0\.1"),
    re.compile(r"\b9244\b"),
    re.compile("/" + "home/"),
    re.compile(r"\bjeik\b"),
    re.compile(r"\b10\.(?:[0-9]{1,3}\.){2}[0-9]{1,3}\b"),
    re.compile(r"\b192\.168\."),
    re.compile(r"\b172\.(?:1[6-9]|2[0-9]|3[01])\."),
]


def _data():
    return json.loads(WAVE_DATA.read_text(encoding="utf-8"))


def _sheet():
    return json.loads(SHEET.read_text(encoding="utf-8"))


def _gallery():
    return json.loads(GALLERY.read_text(encoding="utf-8"))


def _sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _sheet_numbers():
    numbers = set()
    for row in _sheet()["rows"]:
        value = row["value"]
        if isinstance(value, (int, float)):
            numbers.add(float(value))
        for token in re.findall(r"-?\d+(?:\.\d+)?", str(value)):
            numbers.add(float(token))
    return numbers


def _numeric_leaves(node, path=""):
    if isinstance(node, dict):
        for key, value in node.items():
            yield from _numeric_leaves(value, path + "." + key)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _numeric_leaves(value, path + "[%d]" % index)
    elif isinstance(node, bool):
        return
    elif isinstance(node, (int, float)):
        yield path, float(node)


def _lang_pairs(node, path=""):
    if isinstance(node, dict):
        if "es" in node or "en" in node:
            yield path, node
        else:
            for key, value in node.items():
                yield from _lang_pairs(value, path + "." + key)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _lang_pairs(value, path + "[%d]" % index)


def _relative_refs(text):
    refs = re.findall(r'(?:href|src)\s*=\s*["\']([^"\']+)["\']', text)
    return [r for r in refs if not re.match(r"^(?:#|https?:|mailto:|data:|javascript:)", r)]


def _raw_models(text):
    """Extract the models[] array text with bracket counting, keeping formatting."""
    start = text.index('"models": [') + len('"models": ')
    depth = 0
    in_string = False
    escape = False
    for index in range(start, len(text)):
        char = text[index]
        if in_string:
            if escape:
                escape = False
            elif char == "\\":
                escape = True
            elif char == '"':
                in_string = False
            continue
        if char == '"':
            in_string = True
        elif char == "[":
            depth += 1
        elif char == "]":
            depth -= 1
            if depth == 0:
                return text[start:index + 1]
    raise AssertionError("models[] array not closed")


def test_page_data_and_nav_entry_exist_and_wave_is_distinct():
    assert WAVE_DIR.is_dir() and WAVE_PAGE.is_file() and WAVE_DATA.is_file()
    assert SHEET.is_file() and SUMS.is_file()
    data = _data()
    assert data["schema"] == "fjson-gallery-campaign/v1"
    assert data["id"] == WAVE_ID and data["published_at"] == "2026-12-09"
    assert data["id"] != PREVIOUS_WAVE and data["published_at"] != "2026-12-05"
    nav = NAV.read_text(encoding="utf-8")
    assert WAVE_ID + "/index.html" in nav
    inkling = nav.index(PREVIOUS_WAVE + "/index.html")
    new_wave = nav.index(WAVE_ID + "/index.html")
    best_real = nav.index("best-real-bench/index.html")
    assert inkling < new_wave < best_real, "the new wave goes right after 2026-12-05"


def test_wave_is_registered_where_the_2026_12_05_wave_is_registered():
    gallery = _gallery()
    entry = next(e for e in gallery["evidence"] if e["id"] == WAVE_ID)
    assert entry["href"] == WAVE_ID + "/index.html" and entry["date"] == "2026-12-09"
    assert (ROOT / entry["href"]).is_file()
    assert gallery["updated"] >= "2026-12-09"
    assert WAVE_ID in (ROOT / "index.html").read_text(encoding="utf-8")
    assert "(%s/index.html)" % WAVE_ID in (ROOT / "README.md").read_text(encoding="utf-8")
    assert WAVE_ID in NAV.read_text(encoding="utf-8")


def test_every_numeric_leaf_in_the_dataset_traces_to_a_source_row():
    known = _sheet_numbers()
    sheet_ids = {row["id"] for row in _sheet()["rows"]}
    assert len(sheet_ids) == 170
    missing = [(path, value) for path, value in _numeric_leaves(_data()) if value not in known]
    assert not missing, "numbers without a source-sheet row: %r" % (missing,)
    # Structural figures named in the brief keep their own rows.
    for required in (
        "hardware_name",
        "hardware_gpu",
        "artifact_final_year",
        "sanitization_replacements_landing",
        "sanitization_replacements_per_file",
        "runtime_before_rev",
        "runtime_after_rev",
        "qa_seal_version",
        "fast_canary_decode_min_tps",
        "fast_canary_decode_max_tps",
    ):
        assert required in sheet_ids, required


def test_fast_lane_keeps_a_pending_human_qa_badge_in_both_languages():
    status = _data()["status"]
    assert status["fast_code"] == "STAGED_NOT_CERTIFIED"
    assert "pendiente" in status["fast"]["es"] and "staging" in status["fast"]["es"]
    assert "pending" in status["fast"]["en"] and "staged" in status["fast"]["en"]
    assert status["base_code"] == "CERTIFIED_ON_DEMAND_STANDALONE_AGENT_QWEN4"
    page = WAVE_PAGE.read_text(encoding="utf-8")
    assert "badge-pending" in page
    assert "d.status.fast" in page and "d.status.fast_code" in page
    assert "published this wave does not certify" in status["note"]["en"].lower() or \
        "does not certify the Fast lane" in status["note"]["en"]


def test_sanitized_artifacts_match_their_declared_hashes_and_carry_no_private_tokens():
    assert set(p.name for p in ARTIFACTS.glob("*.html")) == set(ORIGINAL_SHA256)
    published = {}
    original = {}
    for line in SUMS.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("# original "):
            digest, name = line[len("# original "):].split(None, 1)
            original[name.strip()] = digest
        elif not line.startswith("#"):
            digest, name = line.split(None, 1)
            published[name.strip()] = digest
    assert published == PUBLISHED_SHA256
    assert original == ORIGINAL_SHA256
    for name, expected in PUBLISHED_SHA256.items():
        path = ARTIFACTS / name
        assert _sha256(path) == expected, name
        text = path.read_text(encoding="utf-8", errors="replace")
        for pattern in FORBIDDEN:
            assert not pattern.search(text), (name, pattern.pattern)
        assert not re.search(r'(?:src|href)\s*=\s*["\']https?://', text), name
    data = _data()
    for card in data["artifacts"]:
        assert card["sha256_original"] == ORIGINAL_SHA256[card["href"].split("/")[-1]]
        assert card["sha256_published"] == PUBLISHED_SHA256[card["href"].split("/")[-1]]
        assert card["sha16_original"] == card["sha256_original"][:16]
        assert card["sha16_published"] == card["sha256_published"][:16]


def test_bilingual_coverage_has_no_missing_side_and_no_language_leak():
    data = _data()
    pairs = list(_lang_pairs(data))
    assert len(pairs) > 60, len(pairs)
    empty = [path for path, pair in pairs
             if not isinstance(pair.get("es"), str) or not isinstance(pair.get("en"), str)
             or not pair["es"].strip() or not pair["en"].strip()]
    assert not empty, empty

    english = (" the ", " and ", " of ", " with ", " from ", " this ", " that ", " are ", " is ", " not ")
    spanish = (" de ", " la ", " el ", " los ", " las ", " que ", " con ", " para ", " del ", " una ", " por ")
    leaks = []
    for path, pair in pairs:
        es, en = pair["es"], pair["en"]
        if len(es) < 80 or len(en) < 80:
            continue
        if sum(marker in (" " + es.lower() + " ") for marker in english) >= 2:
            leaks.append((path, "ES contains English", es[:90]))
        if sum(marker in (" " + en.lower() + " ") for marker in spanish) >= 2:
            leaks.append((path, "EN contains Spanish", en[:90]))
    assert not leaks, leaks


def test_page_links_resolve_and_the_page_uses_the_shared_bilingual_shell():
    page = WAVE_PAGE.read_text(encoding="utf-8")
    assert "fetch('data.json')" in page
    assert "fjson:langchange" in page
    assert "document.documentElement.lang" in page
    assert '<script src="../shared/nav.js" defer></script>' in page
    assert page.index('id="resumen"') < page.index('id="receta"')
    for section in ("resumen", "sesion", "throughput", "artefactos",
                    "simulacion", "publicacion", "limites", "receta"):
        assert 'id="' + section + '"' in page, section
    assert 'target="_blank"' in page and 'rel="noopener"' in page
    assert not re.search(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', page), "zero CDN"
    missing = []
    for ref in _relative_refs(page):
        target = (WAVE_DIR / ref.split("#")[0].split("?")[0]).resolve()
        if not target.exists():
            missing.append(ref)
    for card in _data()["artifacts"]:
        for ref in (card["href"], card["shot"], card["shot_mobile"]):
            if not (WAVE_DIR / ref).is_file():
                missing.append(ref)
    assert not missing, missing


def test_fast_uplift_is_registered_and_models_rows_are_byte_equal_to_origin_main():
    fast = _gallery()["latest"]["qwen4_fast"]
    uplift = fast["uplift_2026_12_09"]
    assert uplift["staged"] is True and uplift["human_qa"] == "pending"
    assert uplift["long_prefill"] == {"tokens": 119951, "before_s": 272.30,
                                      "after_s": 263.91, "delta_pct": -3.08}
    assert uplift["decode_2048"] == {"tokens": 2048, "before_tps": 58.40,
                                     "after_tps": 64.04, "delta_pct": 9.66}
    assert uplift["cold_start_decode_tps"] == [61.31, 62.77]
    assert uplift["measured"] == "2026-12-09"

    baseline = subprocess.run(
        ["git", "show", "origin/main:data/gallery-v2.json"],
        cwd=ROOT, check=True, capture_output=True, text=True).stdout
    current_text = GALLERY.read_text(encoding="utf-8")
    # Current status may supersede a historical pending label; never rewrite metrics.
    current_rows = {x["id"]: x for x in json.loads(current_text)["models"]}
    original_rows = {x["id"]: x for x in json.loads(baseline)["models"]}
    assert current_rows.keys() == original_rows.keys()
    for rid in original_rows:
        assert current_rows[rid]["metrics"] == original_rows[rid]["metrics"]
        if rid != "qwen4-35b-a3b-fast":
            assert current_rows[rid] == original_rows[rid]
    assert current_rows["qwen4-35b-a3b-fast"]["status"] == "certified"
    assert json.loads(current_text)["latest"]["default"] == "architect-35b-q6"


def test_mobile_cards_carry_column_labels_and_headline_is_not_auto_hyphenated():
    """The shared phone layout hides <thead> and prints each cell's column name from data-label."""
    html = WAVE_PAGE.read_text(encoding="utf-8")
    assert "setAttribute('data-label'" in html
    assert re.search(r"^\s*labelCards\(\);$", html, re.M)
    assert re.search(r"#app h1\{hyphens:manual\}", html)
