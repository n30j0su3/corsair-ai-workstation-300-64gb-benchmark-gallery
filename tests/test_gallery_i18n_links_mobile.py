"""i18n, link integrity and mobile table-card contracts for the public MiniV gallery."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
APP = ROOT / "shared" / "gallery-v2.js"
CSS = ROOT / "shared" / "gallery-v2.css"
NAV = ROOT / "shared" / "nav.js"
DATA = ROOT / "data" / "gallery-v2.json"
ACTIVE_PAGES = [
    ROOT / "qwen4-inkling-wave-20261205" / "index.html",
    ROOT / "flash-next-execution-20261124" / "index.html",
    ROOT / "flash-next-expert-cache-20260912" / "index.html",
]


def _object(text, marker):
    start = text.index(marker) + len(marker)
    depth = 1
    i = start
    while depth and i < len(text):
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    return text[start:i - 1]


def test_copy_dictionary_has_key_parity_between_es_and_en():
    src = APP.read_text(encoding="utf-8")
    es = _object(src, "    es: {")
    en = _object(src, "    en: {")
    es_keys = set(re.findall(r"^      (\w+):", es, re.M))
    en_keys = set(re.findall(r"^      (\w+):", en, re.M))
    assert es_keys and es_keys == en_keys, (sorted(es_keys - en_keys), sorted(en_keys - es_keys))


def test_home_static_shell_has_english_for_every_visible_section():
    html = INDEX.read_text(encoding="utf-8")
    assert html.count("data-en=") >= 50
    for phrase in (
        '<h1 id="hero-title" data-en=',
        '<p class="hero-lede" data-en=',
        '<span data-en="indexed models">modelos indexados</span>',
        '<th data-en="Model">Modelo</th>',
        '<button class="text-link" type="button" data-go="rankings" data-en=',
        '<p class="section-index" data-en="03 / EVIDENCE">03 / EVIDENCIA</p>',
        '<h3 data-en="Notes">Notas</h3>',
    ):
        assert phrase in html, phrase


def test_home_dynamic_copy_covers_status_labels_empty_state_and_both_locales():
    src = APP.read_text(encoding="utf-8")
    for token in ("certified: 'certificado'", "certified: 'certified'", "empty: 'No hay modelos para estos filtros.'", "empty: 'No models match these filters.'", "intentsEs", "intentsEn", "openEvidence"):
        assert token in src, token
    assert "data-label=" in src, "generated table cells must carry data-label for mobile cards"


def test_internal_links_and_src_resolve_across_the_repo():
    missing = []
    htmls = [p for p in ROOT.rglob("*.html") if ".git" not in p.parts]
    for page in htmls:
        text = page.read_text(encoding="utf-8", errors="ignore")
        for match in re.finditer(r'(?:href|src)="([^"]+)"', text):
            url = match.group(1)
            if url.startswith(("http://", "https://", "#", "data:", "mailto:", "javascript:")) or not url:
                continue
            target = url.split("#")[0].split("?")[0]
            if not target:
                continue
            resolved = (page.parent / target).resolve()
            if not resolved.exists():
                missing.append((page.relative_to(ROOT).as_posix(), url))
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for section in ("evidence", "artifacts"):
        for item in data[section]:
            href = item.get("href", "")
            if href and not href.startswith(("http", "#")):
                if not (ROOT / href).exists():
                    missing.append(("data/gallery-v2.json", href))
    assert not missing, missing


def test_active_campaign_pages_load_the_shared_bilingual_nav():
    for page in ACTIVE_PAGES:
        text = page.read_text(encoding="utf-8")
        assert 'shared/nav.js' in text, page
    nav = NAV.read_text(encoding="utf-8")
    assert "fjson-gallery-lang" in nav and "fjson-gallery-v2-lang" in nav
    assert "data-label-en" in nav and "data-label-es" in nav


def test_nav_applies_shared_shell_translations_and_mobile_table_cards():
    nav = NAV.read_text(encoding="utf-8")
    for token in ("applyDataI18n", "translatePhrases", "decorateTables", "data-label", "fjson-card-table", "MutationObserver"):
        assert token in nav, token


def test_mobile_table_cards_are_defined_for_home_and_shared_pages():
    css = CSS.read_text(encoding="utf-8")
    assert "content:attr(data-label)" in css
    assert "table-shell thead{position:absolute" in css
    assert "table.fjson-card-table" in NAV.read_text(encoding="utf-8")
    assert "min-width:44px;min-height:44px" in NAV.read_text(encoding="utf-8")


def test_qwen4_and_expert_cache_shell_strings_are_english_capable():
    qwen = ACTIVE_PAGES[0].read_text(encoding="utf-8")
    expert = ACTIVE_PAGES[2].read_text(encoding="utf-8")
    assert 'data-en="← Gallery index"' in qwen
    assert 'data-en="No cloud inference' in qwen
    assert 'data-en="Skip to content"' in expert
    assert 'data-en="Back to the gallery"' in expert
    assert 'data-en="Flash‑Next, <span>without the bottleneck.</span>"' in expert


def test_home_and_shell_share_language_selection():
    src = APP.read_text(encoding="utf-8")
    nav = NAV.read_text(encoding="utf-8")
    assert "fjson-gallery-v2-lang" in src and "fjson-gallery-lang" in src
    assert "window.setLanguage = setLanguage" in src
    assert "fjson:langchange" in nav and "window.setLanguage" in nav
