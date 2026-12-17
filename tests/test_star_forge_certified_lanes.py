"""2026-12-16 Visual 3D gallery: STAR FORGE artifacts of CERTIFIED MiniV lanes.

The page keeps its approved look & feel: the July 2026 block (banner, summary, 11 model cards and
footer) must stay byte-identical to the published main; the certified-lane section is inserted between
two explicit markers in front of the historical footer and reuses the existing card/tile markup.

Every claim on the page is pinned by a source row (SOURCE-SHEET.json) whose hashes come from the model
host's receipts, never from the published copy. The tests are read-only.
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "visual-3d-bench" / "index.html"
SHEET = ROOT / "visual-3d-bench" / "star-forge-2026-12" / "SOURCE-SHEET.json"
START = "<!-- star-forge-certified:start -->"
END = "<!-- star-forge-certified:end -->"
FOOTER_ANCHOR = '  <div class="footer" data-en="FreakingJSON · Historical visual artifact collection · 2026-07-08">'
FORBIDDEN = [
    re.compile(r"127\.0\.0\.1"),
    re.compile(r"\b92[0-9]{2}\b"),
    re.compile(r"\b180[0-9]{2}\b"),
    re.compile("/" + "home/"),
    re.compile(r"\bjeik\b"),
    re.compile(r"\b10\.(?:[0-9]{1,3}\.){2}[0-9]{1,3}\b"),
    re.compile(r"\b192\.168\."),
    re.compile(r"\b172\.(?:1[6-9]|2[0-9]|3[01])\."),
    re.compile(r"\bHermes-Stuff\b"),
    re.compile(r"\bminiv-router\b"),
]
SELF_CHECK_KEYS = ("node_check", "no_external_refs", "size", "headless_qa", "stats_alive", "controls_respond")


def _page():
    return PAGE.read_text(encoding="utf-8")


def _sheet():
    import json
    return json.loads(SHEET.read_text(encoding="utf-8"))


def _origin_main_page():
    # Immutable historical page, before the first certified section was published.
    # origin/main now contains that section and is not a historical oracle.
    return subprocess.run(["git", "show", "6e7a211c31cd72d04781157b66b8480caf02600d:visual-3d-bench/index.html"], cwd=ROOT, capture_output=True,
                          text=True, check=True).stdout


def _section(page=None):
    page = _page() if page is None else page
    assert page.count(START) == 1 and page.count(END) == 1, "section markers must appear exactly once"
    return page.split(START, 1)[1].split(END, 1)[0]


def _tiles(section):
    out = []
    for m in re.finditer(r'<a class="prompt-tile complete" href="([^"]+)" target="_blank" rel="noopener">(.*?)</a>', section, re.S):
        href, body = m.group(1), m.group(2)
        sha = re.search(r"sha256 ([0-9a-f]{12})…", body)
        size = re.search(r'data-en="(\d+)K chars">', body)
        out.append((href, sha.group(1) if sha else None, int(size.group(1)) if size else None, body))
    return out


def test_section_exists_once_and_the_historical_page_is_byte_identical_to_main():
    new, old = _page(), _origin_main_page()
    assert new.count(START) == 1 and new.count(END) == 1
    assert old.count(FOOTER_ANCHOR) == 1
    assert new[:new.index(START)] == old[:old.index(FOOTER_ANCHOR)], "everything before the new section must equal main"
    # only the section's own separating newline may sit between the end marker and the untouched historical footer
    after = new[new.index(END) + len(END):]
    assert after.lstrip("\n") == old[old.index(FOOTER_ANCHOR):], "footer and tail must equal main"
    assert len(after) - len(after.lstrip("\n")) <= 1, "no blank lines pile up between the section and the footer"


def test_source_sheet_exists_and_every_lane_is_certified_with_a_passing_technical_qa():
    sheet = _sheet()
    assert sheet["schema"] == "fjson/star-forge-certified-sheet/v1"
    lanes = sheet["lanes"]
    assert lanes, "at least one certified lane"
    for row in lanes:
        assert row["status"].startswith("CERTIFIED"), row["id"]  # the gallery publishes literal registry statuses
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", row["certified_utc"]), row["id"]
        assert row["certified_basis"] and row["authority"], row["id"]  # public wording; message ids stay in the private evidence
        assert row["tile_es"] and row["tile_en"], row["id"]
        qa = row["qa"]
        assert qa["verdict"] == "PASS", row["id"]
        expected_human = "APPROVED_N30" if row["id"] in ("qwen4-35b-a3b-gsq-max", "qwen4-35b-a3b-unc-ctx") else "PENDING_N30"
        assert qa["human_qa"] == expected_human, row["id"]
        assert qa["console_errors"] == 0 and not qa["glsl_errors"] and not qa["exceptions"], row["id"]
        assert all(qa["self_checks"].get(k) == "pass" for k in SELF_CHECK_KEYS), row["id"]
        assert isinstance(qa["iterations"], int) and qa["iterations"] >= 1, row["id"]
        assert row["artifact"]["original_sha256"] == row["artifact"]["published_sha256"], \
            "byte-identical publication expected; a sanitized copy must be declared explicitly"
        assert row["artifact"]["sanitization"] == [], row["id"]


def test_every_tile_links_a_tracked_file_whose_hash_and_size_match_the_sheet():
    import hashlib
    import json
    sheet_rows = {r["artifact"]["file"]: r for r in _sheet()["lanes"]}
    tiles = _tiles(_section())
    assert tiles, "the certified section must carry at least one STAR FORGE tile"
    assert sorted(t[0] for t in tiles) == sorted(sheet_rows), "one tile per certified lane, no extras"
    tracked = set(subprocess.run(["git", "ls-files", "visual-3d-bench/deliverables"], cwd=ROOT, capture_output=True,
                                 text=True, check=True).stdout.split())
    for href, sha, size_k, _body in tiles:
        rel = "visual-3d-bench/" + href
        assert rel in tracked, "artifact must be a tracked file: %s" % rel
        path = ROOT / rel
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        row = sheet_rows[href]
        assert digest == row["artifact"]["published_sha256"], rel
        assert sha == digest[:12], "tile shows the real file hash: %s" % rel
        assert path.stat().st_size == row["artifact"]["bytes"], rel
        chars_k = round(len(path.read_text(encoding="utf-8")) / 1000)
        assert size_k == chars_k, "tile size label must be the file's own char count in K: %s (%s vs %s)" % (rel, size_k, chars_k)


def test_no_private_tokens_in_the_section_or_in_the_published_artifacts():
    section = _section()
    for href, _sha, _size, _body in _tiles(section):
        text = (ROOT / "visual-3d-bench" / href).read_text(encoding="utf-8")
        hits = [(href, p.pattern) for p in FORBIDDEN if p.search(text)]
        assert not hits, hits
    hits = [("section", p.pattern) for p in FORBIDDEN if p.search(section)]
    assert not hits, hits


def test_published_artifacts_are_self_contained_and_render_the_star_forge_scene():
    for href, _sha, _size, _body in _tiles(_section()):
        text = (ROOT / "visual-3d-bench" / href).read_text(encoding="utf-8")
        assert not re.search(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', text), "zero CDN / external refs: %s" % href
        assert "WebGL" in text or "webgl" in text or "THREE" in text, "a 3D scene is expected: %s" % href
        assert "<html" in text.lower() and "</html>" in text.lower(), "complete document: %s" % href


def test_section_is_bilingual_and_keeps_each_human_qa_state_explicit():
    section = _section()
    without_en = re.sub(r'\sdata-en="[^"]*"', "", section)
    assert "data-en=" not in without_en  # sanity: the strip used below really removed every attribute
    # every element that carries an English text must show a non-empty Spanish text by default
    # (a leading child tag such as <strong> counts as content, exactly like the historical banner)
    for m in re.finditer(r"<(\w+)([^>]*?)\sdata-en=\"([^\"]+)\"([^>]*)>([^<]*)", section):
        es, en = m.group(5).strip(), m.group(3).strip()
        child_follows = section[m.end():m.end() + 1] == "<" and not section[m.end():m.end() + 2].startswith("</")
        assert en and (es or child_follows), (m.group(0)[:120])
    n_en = len(re.findall(r'data-en="', section))
    n_tags = len(re.findall(r"<(?:div|span|h2|a)\b[^>]*>\s*[A-Za-zÁÉÍÓÚáéíóúñ←★·]", section))
    assert n_en >= n_tags, "every visible string in the section needs its English twin (%d data-en for %d text nodes)" % (n_en, n_tags)
    assert "QA humana aprobada por Jeisson Rojas: 2/4" in section and "Human QA approved by Jeisson Rojas: 2/4" in section
    assert "QA humana pendiente" in section and "Human QA pending" in section


def test_section_states_what_is_and_is_not_claimed():
    section = _section()
    assert "STAR FORGE" in section
    assert re.search(r"t[eé]cnic", section) and "technical" in section
    assert "QA humana aprobada por Jeisson Rojas: 2/4" in section
    assert "QA humana aprobada por Jeisson Rojas: 4/4" not in section


def test_related_certified_wave_links_resolve():
    section = _section()
    for ref in re.findall(r'href="(\.\./[^"#]+)"', section):
        assert (ROOT / "visual-3d-bench" / ref).resolve().exists(), ref


def test_summary_has_six_stats_like_the_historical_one_and_its_zeroes_are_backed_by_the_sheet():
    section = _section()
    labels = re.findall(r'<div class="label" data-en="([^"]+)">', section.split('<div class="links">', 1)[0])
    assert labels == ["Lanes", "Artifacts", "Technical QA", "Console errors", "External refs", "Human QA"], labels
    vals = re.findall(r'<div class="val"(?: data-en="[^"]*")?>([^<]*)</div>', section.split('<div class="links"', 1)[0])
    assert vals[3:] == ["0", "0", "2/4"], vals
    assert all(r["qa"]["console_errors"] == 0 for r in _sheet()["lanes"])  # "Console errors 0" is a measured claim


def test_one_card_with_exactly_one_tile_per_certified_lane():
    section = _section()
    assert section.count('<section class="model-card">') == 1, "one card for the section, like a historical model card"
    names = re.findall(r'<div class="prompt-name" data-en="[^"]*">([^<]*)</div>', section)
    assert names == [r["tile_es"] for r in _sheet()["lanes"]], names
    assert 'data-en="CERTIFIED"' not in section.split('<div class="prompt-grid">', 1)[0], \
        "no status badge inside the card header: badges belong to tiles in this page"


def test_family_closure_adds_only_the_two_receipt_certified_artifacts():
    rows = {r["id"]: r for r in _sheet()["lanes"]}
    assert set(rows) == {
        "qwen4-35b-a3b", "qwen4-35b-a3b-fast",
        "qwen4-35b-a3b-gsq-max", "qwen4-35b-a3b-unc-ctx",
    }
    for lane in ("qwen4-35b-a3b-gsq-max", "qwen4-35b-a3b-unc-ctx"):
        row = rows[lane]
        assert row["context"] == 262144
        assert "210381" in row["certified_basis"]
        assert "owner waiver" in row["certified_basis"]
        assert row["qa"]["human_qa"] == "APPROVED_N30"
        assert row["qa"]["interaction_new_errors"] == 0
    for short in ("gsq-fast", "gsq-ctx", "unc-fast", "unc-max"):
        assert "qwen4-35b-a3b-" + short not in rows


def test_owner_approval_is_bound_to_exact_reviewed_artifacts_only():
    import hashlib
    import json
    record = json.loads((SHEET.parent / "HUMAN-APPROVAL-20261217.json").read_text())
    assert record["authority"] == "Jeisson Rojas"
    assert record["approved_on"] == "2026-12-17"
    reviewed = {r["lane"]: r for r in record["artifacts"]}
    assert set(reviewed) == {"qwen4-35b-a3b-gsq-max", "qwen4-35b-a3b-unc-ctx"}
    for row in _sheet()["lanes"]:
        lane = row["id"]
        if lane not in reviewed:
            assert row["qa"]["human_qa"] == "PENDING_N30"
            continue
        assert row["qa"]["human_qa"] == "APPROVED_N30"
        approval = row["qa"]["human_approval"]
        digest = hashlib.sha256((ROOT / "visual-3d-bench" / row["artifact"]["file"]).read_bytes()).hexdigest()
        assert digest == approval["artifact_sha256"] == reviewed[lane]["artifact_sha256"]
        original = subprocess.run(["git", "show", record["reviewed_commit"] + ":visual-3d-bench/" + row["artifact"]["file"]],
                                  cwd=ROOT, capture_output=True, check=True).stdout
        assert hashlib.sha256(original).hexdigest() == digest


def test_human_qa_labels_and_summary_match_scoped_owner_approval():
    section = _section()
    vals = re.findall(r'<div class="val"(?: data-en="[^"]*")?>([^<]*)</div>', section.split('<div class="links"', 1)[0])
    assert vals[-1] == "2/4"
    assert section.count('data-en="Human QA approved by Jeisson Rojas"') == 2
    assert section.count('data-en="Human QA pending"') == 2
    assert "para todos los artefactos" not in section
    assert "for every artifact" not in section


def _load_builder():
    import importlib.util
    spec = importlib.util.spec_from_file_location("star_forge_section_builder", SHEET.parent / "build_section.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("section builder import specification missing")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_builder_refuses_wrong_human_approval_artifact_hash():
    import pytest
    sheet = _sheet()
    row = next(r for r in sheet["lanes"] if r["id"] == "qwen4-35b-a3b-gsq-max")
    row["qa"]["human_qa"] = "APPROVED_N30"
    row["qa"]["human_approval"] = {"record": "HUMAN-APPROVAL-20261217.json", "artifact_sha256": "0" * 64}
    with pytest.raises(SystemExit):
        _load_builder().validate(sheet)


def test_builder_refuses_unknown_human_qa_status():
    import pytest
    sheet = _sheet()
    sheet["lanes"][0]["qa"]["human_qa"] = "UNRECOGNIZED"
    with pytest.raises(SystemExit):
        _load_builder().validate(sheet)


def test_section_markup_reuses_only_existing_component_classes():
    """Static guard: no new class names, so the shared responsive CSS keeps governing the new cards."""
    section = _section()
    used = set()
    for m in re.finditer(r'class="([^"]+)"', section):
        used.update(m.group(1).split())
    allowed = {"subtitle", "banner", "links", "button", "summary", "stat", "val", "label", "model-card",
               "model-header", "model-name", "model-stats", "prompt-grid", "prompt-tile", "complete",
               "prompt-name", "prompt-quality", "q-complete", "prompt-meta", "sha"}
    assert used <= allowed, used - allowed
