"""Mobile R2 contracts for the MiniV gallery home (N30 QA 2026-12-05).

Static contracts pin the responsive implementation; browser contracts measure
the rendered result at 320/360/390/480/768/1280 px in both languages.
"""
import json
import re
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
APP = ROOT / "shared" / "gallery-v2.js"
CSS = ROOT / "shared" / "gallery-v2.css"
DATA = ROOT / "data" / "gallery-v2.json"
WIDTHS = (320, 360, 390, 480, 768, 1280)
VIEWS = ("overview", "rankings", "evidence", "artifacts")
LANGS = ("es", "en")
RANK_LABEL = {
    "quality": {"es": "Calidad", "en": "Quality"},
    "decode": {"es": "Decode", "en": "Decode"},
    "prefill": {"es": "Prefill", "en": "Prefill"},
    "context": {"es": "Contexto", "en": "Context"},
}


def _norm(text):
    return re.sub(r"\s+", "", text)


def test_static_mobile_r2_contract_tokens_are_present():
    css = _norm(CSS.read_text(encoding="utf-8"))
    required = [
        ".hero-more,.verdict-more{display:contents}",
        ".ranking-shelltr{display:grid",
        "grid-template-areas:\"rankmodelmetric\"\"rankmodelstatus\"",
        ".evidence-copy{grid-area:copy",
        ".filter-bar{grid-template-columns:1fr1fr",
        "input,select{height:44px;font-size:16px",
        ".recipe-dialog-close{width:44px;height:44px",
        "height:100dvh",
        "overflow-wrap:anywhere",
        'body:not([data-view="overview"]).hero{display:none}',
    ]
    missing = [token for token in required if token not in css]
    assert not missing, f"missing mobile CSS contracts: {missing}"

    html = INDEX.read_text(encoding="utf-8")
    for token in ('class="hero-more"', 'class="verdict-more"', 'class="hero-more" open', 'class="verdict-more" open'):
        if token == 'class="hero-more" open':
            assert re.search(r'<details class="hero-more"[^>]*open', html), token
        elif token == 'class="verdict-more" open':
            assert re.search(r'<details class="verdict-more"[^>]*open', html), token
        else:
            assert token in html, token

    app = APP.read_text(encoding="utf-8")
    for token in ("matchMedia('(max-width:768px)')", "recipeReturnFocus", "execCommand('copy')", "navigator.clipboard"):
        assert token in app, token
    assert "addEventListener('close'" in app


class _QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="module")
def base_url():
    handler = partial(_QuietHandler, directory=str(ROOT))
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{httpd.server_address[1]}/"
    httpd.shutdown()
    httpd.server_close()


@pytest.fixture(scope="module")
def playwright_browser():
    playwright_api = pytest.importorskip("playwright.sync_api")
    candidates = sorted(Path.home().glob(".cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"))
    launch = {"args": ["--no-sandbox"]}
    if candidates:
        launch["executable_path"] = str(candidates[-1])
    pw = playwright_api.sync_playwright().start()
    browser = pw.chromium.launch(**launch)
    yield browser
    browser.close()
    pw.stop()


def _page(browser, lang):
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.add_init_script(
        "try{localStorage.setItem('fjson-gallery-v2-lang','%s');"
        "localStorage.setItem('fjson-gallery-lang','%s');}catch(e){}" % (lang, lang)
    )
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    return page, errors


def _goto(page, base_url, view, rank="quality", lang="es"):
    url = f"{base_url}?view={view}&rank={rank}"
    page.goto(url, wait_until="networkidle")
    page.wait_for_selector(f"#view-{view}:not([hidden])")
    if view == "rankings":
        page.wait_for_selector("#ranking-table-body tr")
    if view == "overview":
        page.wait_for_selector("#overview-ranking tr")


def _layout(page):
    return page.evaluate(
        """() => {
          const root = document.documentElement;
          return {
            innerWidth,
            docOverflow: root.scrollWidth - root.clientWidth,
            bodyOverflow: document.body.scrollWidth - document.body.clientWidth,
          };
        }"""
    )


def test_header_tabs_fit_without_scroll_at_320_360_390(playwright_browser, base_url):
    page, errors = _page(playwright_browser, "es")
    for width in (320, 360, 390):
        page.set_viewport_size({"width": width, "height": 844})
        _goto(page, base_url, "rankings")
        data = page.evaluate(
            """() => {
              const nav = document.querySelector('.view-nav');
              const tabs = [...document.querySelectorAll('.view-tab')];
              return {
                navClient: nav.clientWidth,
                navScroll: nav.scrollWidth,
                innerWidth,
                tabs: tabs.map(t => {
                  const b = t.getBoundingClientRect();
                  return {text: t.innerText.trim(), left: b.left, right: b.right, width: b.width, height: b.height};
                }),
                overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
              };
            }"""
        )
        assert data["navScroll"] <= data["navClient"] + 0.5, (width, data)
        assert data["overflow"] <= 0, (width, data)
        if width == 390:
            # Baseline N30: header 131 px. Compact header must stay <= 110 px.
            header_height = page.evaluate("document.querySelector('.site-header').getBoundingClientRect().height")
            assert header_height <= 110, header_height
        assert len(data["tabs"]) == 4
        for tab in data["tabs"]:
            assert tab["height"] >= 44, (width, tab)
            assert tab["width"] >= 40, (width, tab)
            assert tab["left"] >= 0 and tab["right"] <= data["innerWidth"] + 0.5, (width, tab)
            assert tab["text"], tab
    page.close()
    assert not errors, errors


def test_overview_hero_discloses_resources_and_reaches_first_task(playwright_browser, base_url):
    page, errors = _page(playwright_browser, "es")
    page.set_viewport_size({"width": 390, "height": 844})
    _goto(page, base_url, "overview")
    data = page.evaluate(
        """() => {
          const r = s => document.querySelector(s);
          const box = e => { const b = e.getBoundingClientRect(); return {top: b.top, bottom: b.bottom, height: b.height, width: b.width}; };
          const more = r('.hero-more');
          const verdictMore = r('.verdict-more');
          return {
            hero: box(r('.hero')),
            h1: box(r('.hero h1')),
            h1Scroll: r('.hero h1').scrollWidth - r('.hero h1').clientWidth,
            h2Top: box(r('#view-overview .section-heading h2')).top,
            h1Font: getComputedStyle(r('.hero h1')).fontSize,
            ledeVisible: r('.hero-lede').getBoundingClientRect().height > 0,
            linksVisible: r('.hero-links').getBoundingClientRect().height > 0,
            moreOpen: more.open,
            verdictOpen: verdictMore.open,
            verdictParagraphVisible: r('.verdict-more p').getBoundingClientRect().height > 0,
            intentTop: box(r('.intent-card')).top,
            snapshot: box(r('.snapshot')),
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          };
        }"""
    )
    assert data["overflow"] <= 0, data
    assert data["h1Font"].endswith("px") and float(data["h1Font"][:-2]) <= 36, data
    assert data["hero"]["height"] <= 480, data
    assert data["h1"]["width"] >= 250 and data["h1Scroll"] <= 0, data
    # Baseline N30: first overview h2 at y=1318 on 390 px. Must reach < 700.
    assert data["h2Top"] <= 700, data
    assert data["moreOpen"] is False and data["verdictOpen"] is False, data
    assert data["ledeVisible"] is False and data["linksVisible"] is False, data
    assert data["verdictParagraphVisible"] is False, data
    assert data["intentTop"] <= 844, data

    page.click(".hero-more > summary")
    page.click(".verdict-more > summary")
    opened = page.evaluate(
        """() => ({
          ledeVisible: document.querySelector('.hero-lede').getBoundingClientRect().height > 0,
          linksVisible: document.querySelector('.hero-links').getBoundingClientRect().height > 0,
          verdictVisible: document.querySelector('.verdict-more p').getBoundingClientRect().height > 0,
          links: document.querySelectorAll('.hero-link').length,
        })"""
    )
    assert opened == {"ledeVisible": True, "linksVisible": True, "verdictVisible": True, "links": 8}  # added current context report; disclosure behavior unchanged, opened
    page.close()
    assert not errors, errors


def test_tablet_768_uses_disclosure_and_full_width_evidence(playwright_browser, base_url):
    page, errors = _page(playwright_browser, "es")
    page.set_viewport_size({"width": 768, "height": 900})
    _goto(page, base_url, "overview")
    overview = page.evaluate(
        """() => {
          const r = s => document.querySelector(s);
          const box = e => { const b = e.getBoundingClientRect(); return {top: b.top, height: b.height}; };
          return {
            open: r('.hero-more').open,
            summary: box(r('.hero-more summary')),
            h2: box(r('#view-overview .section-heading h2')),
            intent: box(r('.intent-card')),
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          };
        }"""
    )
    assert overview["open"] is False and overview["summary"]["height"] >= 44, overview
    assert overview["h2"]["top"] <= 750, overview
    assert overview["intent"]["top"] <= 900, overview
    assert overview["overflow"] <= 0, overview
    _goto(page, base_url, "evidence")
    evidence = page.evaluate(
        """() => {
          const item = document.querySelector('.evidence-item');
          return {
            itemWidth: item.getBoundingClientRect().width,
            copyWidth: item.querySelector('.evidence-copy').getBoundingClientRect().width,
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          };
        }"""
    )
    assert evidence["copyWidth"] >= evidence["itemWidth"] * 0.9, evidence
    assert evidence["overflow"] <= 0, evidence
    _goto(page, base_url, "rankings")
    first_row = page.evaluate("document.querySelector('#ranking-table-body tr').getBoundingClientRect().top")
    assert first_row <= 844, first_row
    page.close()
    assert not errors, errors


def test_subview_hero_is_hidden_on_mobile(playwright_browser, base_url):
    page, errors = _page(playwright_browser, "es")
    page.set_viewport_size({"width": 390, "height": 844})
    _goto(page, base_url, "rankings")
    data = page.evaluate(
        """() => {
          const r = s => document.querySelector(s);
          const box = e => { const b = e.getBoundingClientRect(); return {top: b.top, height: b.height}; };
          return {
            heroDisplay: getComputedStyle(r('.hero')).display,
            heading: box(r('#view-rankings .section-heading')),
            filter: box(r('.filter-bar')),
            firstRow: box(r('#ranking-table-body tr')),
          };
        }"""
    )
    assert data["heroDisplay"] == "none", data
    assert data["heading"]["top"] <= 220, data
    assert data["filter"]["top"] <= 520, data
    assert data["firstRow"]["top"] <= 844, data
    page.close()
    assert not errors, errors


def test_ranking_rows_are_compact_and_keep_the_active_lens(playwright_browser, base_url):
    data_doc = json.loads(DATA.read_text(encoding="utf-8"))
    expected_rows = len(data_doc["models"])
    page, errors = _page(playwright_browser, "es")
    for width, max_height in ((320, 180), (390, 160), (768, 80)):
        page.set_viewport_size({"width": width, "height": 844})
        for rank in ("quality", "decode", "prefill", "context"):
            _goto(page, base_url, "rankings", rank=rank)
            result = page.evaluate(
                """() => {
                  const rows = [...document.querySelectorAll('#ranking-table-body tr')];
                  const visible = td => getComputedStyle(td).display !== 'none';
                  const first = rows[0];
                  return {
                    rows: rows.length,
                    rowHeight: first ? first.getBoundingClientRect().height : 0,
                    labels: first ? [...first.children].filter(visible).map(td => td.dataset.label) : [],
                    hidden: first ? [...first.children].filter(td => !visible(td)).map(td => td.dataset.label) : [],
                    text: first ? first.innerText.replace(/\\s+/g, ' ').trim() : '',
                    overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                    roleVisible: !!first.querySelector('.model-role').offsetParent,
                    roleWidth: first.querySelector('.model-role').getBoundingClientRect().width,
                    modelWidth: first.querySelector('.model-name').getBoundingClientRect().width,
                    tableHeight: document.querySelector('.ranking-shell').getBoundingClientRect().height,
                  };
                }"""
            )
            active_label = RANK_LABEL[rank]["es"]
            assert result["rows"] == expected_rows, (width, rank, result["rows"])
            assert result["labels"] == ["#", "Modelo / rol", active_label, "Estado"], (width, rank, result["labels"])
            assert len(result["hidden"]) == 3, (width, rank, result["hidden"])
            assert result["rowHeight"] <= max_height, (width, rank, result["rowHeight"])
            assert result["overflow"] <= 0, (width, rank, result["overflow"])
            if width == 390:
                # Keep every role readable, rather than meeting a density budget by truncating it.
                # The earlier document ran 8342 px; this table must remain below 4000.
                assert result["tableHeight"] <= 4000, (width, rank, result["tableHeight"])
            if width == 320:
                assert result["tableHeight"] <= 4500, (width, rank, result["tableHeight"])
            assert result["roleVisible"] and result["roleWidth"] > 0, (width, rank, result)
            assert result["modelWidth"] > 0, (width, rank, result)
            assert result["text"] and "·" in result["text"], (width, rank, result["text"])
            if rank == "quality":
                assert "100%" in result["text"] or "97%" in result["text"], result["text"]
    page.close()
    assert not errors, errors


def test_ranking_lens_switch_and_filters_are_touch_sized(playwright_browser, base_url):
    page, errors = _page(playwright_browser, "es")
    page.set_viewport_size({"width": 390, "height": 844})
    _goto(page, base_url, "rankings")
    layout = page.evaluate(
        """() => {
          const r = s => document.querySelector(s);
          const box = e => { const b = e.getBoundingClientRect(); return {x: b.x, y: b.y, width: b.width, height: b.height}; };
          const family = r('#family-filter').closest('label');
          const status = r('#status-filter').closest('label');
          const rank = r('.rank-switch');
          const buttons = [...rank.querySelectorAll('button')];
          return {
            filter: box(r('.filter-bar')),
            search: box(r('.search-field')),
            family: box(family),
            status: box(status),
            rank: {client: rank.clientWidth, scroll: rank.scrollWidth},
            buttons: buttons.map(b => ({text: b.innerText, height: b.getBoundingClientRect().height, width: b.getBoundingClientRect().width})),
            inputFont: getComputedStyle(r('#model-search')).fontSize,
            searchHeight: r('#model-search').getBoundingClientRect().height,
            familyHeight: r('#family-filter').getBoundingClientRect().height,
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          };
        }"""
    )
    assert layout["overflow"] <= 0, layout
    assert abs(layout["family"]["y"] - layout["status"]["y"]) <= 2, layout
    assert layout["search"]["width"] >= layout["filter"]["width"] * 0.9, layout
    assert layout["rank"]["scroll"] <= layout["rank"]["client"] + 0.5, layout
    assert layout["inputFont"] == "16px", layout
    assert layout["searchHeight"] >= 44 and layout["familyHeight"] >= 44, layout
    assert len(layout["buttons"]) == 4
    for button in layout["buttons"]:
        assert button["height"] >= 44 and button["width"] >= 40, button

    for rank, label in (("decode", "Decode"), ("prefill", "Prefill"), ("context", "Contexto"), ("quality", "Calidad")):
        page.click(f'button[data-rank="{rank}"]')
        page.wait_for_function("rank => document.body.dataset.rank === rank", arg=rank)
        visible = page.evaluate(
            """() => [...document.querySelectorAll('#ranking-table-body tr:first-child td')]
                 .filter(td => getComputedStyle(td).display !== 'none')
                 .map(td => td.dataset.label)"""
        )
        assert visible == ["#", "Modelo / rol", label, "Estado"], (rank, visible)
        pressed = page.evaluate(
            """() => [...document.querySelectorAll('button[data-rank]')].filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.rank)"""
        )
        assert pressed == [rank], (rank, pressed)

    page.select_option("#status-filter", "candidate")
    expected = sum(1 for model in json.loads(DATA.read_text(encoding="utf-8"))["models"] if model["status"] == "candidate")
    assert page.locator("#ranking-table-body tr").count() == expected
    page.fill("#model-search", "architect")
    assert page.locator("#ranking-table-body tr").count() >= 1
    page.fill("#model-search", "zzzz-no-model")
    assert "No hay modelos" in page.locator("#ranking-table-body").inner_text()
    empty = page.evaluate(
        """() => {
          const tr = document.querySelector('#ranking-table-body tr');
          const td = tr.querySelector('td');
          return {tdWidth: td.getBoundingClientRect().width, rowWidth: tr.getBoundingClientRect().width,
                  textAlign: getComputedStyle(td).textAlign};
        }"""
    )
    assert empty["tdWidth"] >= empty["rowWidth"] * 0.9, empty
    assert empty["textAlign"] == "left", empty
    page.close()
    assert not errors, errors


def test_overview_rows_and_snapshot_are_compact(playwright_browser, base_url):
    page, errors = _page(playwright_browser, "es")
    page.set_viewport_size({"width": 390, "height": 844})
    _goto(page, base_url, "overview")
    data = page.evaluate(
        """() => {
          const rows = [...document.querySelectorAll('#overview-ranking tr')];
          const snapshot = document.querySelector('.snapshot');
          return {
            rows: rows.length,
            maxRow: Math.max(...rows.map(r => r.getBoundingClientRect().height)),
            snapshotHeight: snapshot.getBoundingClientRect().height,
            snapshotCols: getComputedStyle(snapshot).gridTemplateColumns.split(' ').length,
            firstTop: rows[0].getBoundingClientRect().top,
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          };
        }"""
    )
    assert data["rows"] == 5, data
    assert data["maxRow"] <= 150, data
    assert data["snapshotCols"] == 4, data
    assert data["snapshotHeight"] <= 110, data
    assert data["firstTop"] <= 3000, data
    assert data["overflow"] <= 0, data
    page.close()
    assert not errors, errors


def test_evidence_cards_put_meta_above_full_width_copy(playwright_browser, base_url):
    page, errors = _page(playwright_browser, "es")
    for width in (320, 390):
        page.set_viewport_size({"width": width, "height": 844})
        _goto(page, base_url, "evidence")
        data = page.evaluate(
            """() => {
              const item = document.querySelector('.evidence-item');
              const box = s => { const b = item.querySelector(s).getBoundingClientRect(); return {top: b.top, width: b.width, height: b.height}; };
              return {
                items: document.querySelectorAll('.evidence-item').length,
                itemWidth: item.getBoundingClientRect().width,
                date: box('.evidence-date'),
                kind: box('.evidence-kind'),
                copy: box('.evidence-copy'),
                overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
              };
            }"""
        )
        assert data["items"] == len(json.loads(DATA.read_text(encoding="utf-8"))["evidence"]), data
        assert data["overflow"] <= 0, (width, data)
        assert data["copy"]["width"] >= data["itemWidth"] * 0.8, (width, data)
        assert data["copy"]["top"] > data["date"]["top"], (width, data)
        assert data["kind"]["width"] > 0, (width, data)
    page.close()
    assert not errors, errors


def test_recipe_modal_is_usable_on_mobile_and_restores_focus(playwright_browser, base_url):
    page, errors = _page(playwright_browser, "es")
    page.set_viewport_size({"width": 390, "height": 844})
    page.add_init_script("try{Object.defineProperty(navigator,'clipboard',{get:()=>undefined});}catch(e){}")
    _goto(page, base_url, "rankings")
    trigger = page.locator("#ranking-table-body [data-recipe-id]").first
    trigger.click()
    page.wait_for_selector("#recipe-dialog[open]")
    opened = page.evaluate(
        """() => {
          const r = s => document.querySelector(s);
          const box = e => { const b = e.getBoundingClientRect(); return {x: b.x, y: b.y, width: b.width, height: b.height, bottom: b.bottom}; };
          const body = r('.recipe-dialog-body');
          return {
            dialog: box(r('#recipe-dialog')),
            close: box(r('.recipe-dialog-close')),
            copy: [...document.querySelectorAll('.recipe-copy')].map(box),
            pre: [...document.querySelectorAll('.recipe-dialog pre')].map(p => ({sw: p.scrollWidth, cw: p.clientWidth})),
            bodyOverflowY: getComputedStyle(body).overflowY,
            viewport: {w: innerWidth, h: innerHeight},
          };
        }"""
    )
    assert opened["dialog"]["bottom"] <= opened["viewport"]["h"] + 0.5, opened
    assert opened["close"]["width"] >= 44 and opened["close"]["height"] >= 44, opened
    assert opened["copy"] and all(c["height"] >= 44 and c["width"] >= 44 for c in opened["copy"]), opened
    assert opened["bodyOverflowY"] == "auto", opened
    assert all(p["sw"] <= p["cw"] + 1 for p in opened["pre"]), opened

    page.click(".recipe-copy")
    page.wait_for_function("() => document.querySelector('.recipe-copy').textContent.trim() === '✓'")
    page.keyboard.press("Escape")
    page.wait_for_function("() => !document.querySelector('#recipe-dialog').open")
    focus_after_escape = page.evaluate(
        """() => document.activeElement && document.activeElement.getAttribute('data-recipe-id')"""
    )
    assert focus_after_escape, focus_after_escape

    trigger.click()
    page.wait_for_selector("#recipe-dialog[open]")
    page.click(".recipe-dialog-close")
    page.wait_for_function("() => !document.querySelector('#recipe-dialog').open")
    focus_after_button = page.evaluate(
        """() => document.activeElement && document.activeElement.getAttribute('data-recipe-id')"""
    )
    assert focus_after_button, focus_after_button

    page.set_viewport_size({"width": 320, "height": 844})
    _goto(page, base_url, "rankings")
    page.locator("#ranking-table-body [data-recipe-id]").first.click()
    page.wait_for_selector("#recipe-dialog[open]")
    narrow = page.evaluate(
        """() => {
          const box = s => { const b = document.querySelector(s).getBoundingClientRect(); return {w: b.width, h: b.height, bottom: b.bottom}; };
          return {
            dialog: box('#recipe-dialog'),
            close: box('.recipe-dialog-close'),
            copy: [...document.querySelectorAll('.recipe-copy')].map(b => ({w: b.getBoundingClientRect().width, h: b.getBoundingClientRect().height})),
            viewportH: innerHeight,
          };
        }"""
    )
    assert narrow["dialog"]["bottom"] <= narrow["viewportH"] + 0.5, narrow
    assert narrow["close"]["w"] >= 44 and narrow["close"]["h"] >= 44, narrow
    assert narrow["copy"] and all(c["w"] >= 44 and c["h"] >= 44 for c in narrow["copy"]), narrow
    page.keyboard.press("Escape")
    page.wait_for_function("() => !document.querySelector('#recipe-dialog').open")
    page.close()
    assert not errors, errors


def test_copy_fallback_copies_command_bytes_from_inside_modal(playwright_browser, base_url):
    context = playwright_browser.new_context(
        viewport={"width": 390, "height": 844},
        permissions=["clipboard-read", "clipboard-write"],
    )
    page = context.new_page()
    try:
        _goto(page, base_url, "rankings")
        page.evaluate("""async () => {
          window.qaClipboard = navigator.clipboard;
          await window.qaClipboard.writeText('GALLERY_QA_SENTINEL');
          Object.defineProperty(navigator, 'clipboard', {get: () => undefined});
        }""")
        page.locator('#ranking-table-body [data-recipe-id]').first.click()
        page.locator('.recipe-copy').first.click()
        page.wait_for_timeout(100)
        copied = page.evaluate("async () => await window.qaClipboard.readText()")
        expected = page.locator('#recipe-dialog-command').text_content()
        assert expected and copied == expected, "Copy feedback must correspond to the actual complete command, not a stale clipboard."
    finally:
        context.close()


@pytest.mark.parametrize('view,body_id,rows', [('rankings', 'ranking-table-body', 29), ('overview', 'overview-ranking', 5)])
def test_mobile_ranking_roles_are_readable_without_ellipsis(playwright_browser, base_url, view, body_id, rows):
    page, errors = _page(playwright_browser, 'es')
    try:
        page.set_viewport_size({'width': 320, 'height': 844})
        _goto(page, base_url, view)
        data = page.evaluate("""id => [...document.querySelectorAll('#' + id + ' td:nth-child(2)')].map(td => {
          const role = td.querySelector('.model-role'), trigger = td.querySelector('[data-recipe-id]');
          const rect = trigger.getBoundingClientRect();
          return {text: role.innerText, clip: role.scrollWidth - role.clientWidth,
                  ellipsis: getComputedStyle(role).textOverflow,
                  triggerH: rect.height, font: parseFloat(getComputedStyle(trigger).fontSize)};
        })""", body_id)
        assert len(data) == rows
        assert all(d['clip'] <= 1 and d['ellipsis'] != 'ellipsis' for d in data), data[:3]
        assert all(d['triggerH'] >= 44 and d['font'] >= 13 for d in data), data[:3]
        # A compact two-line preview is allowed only with a working full-text path.
        for index in sorted({0, max(range(len(data)), key=lambda i: len(data[i]['text'])), len(data)-1}):
            page.locator('#' + body_id + ' [data-recipe-id]').nth(index).click()
            assert data[index]['text'] in page.locator('#recipe-dialog-role').text_content()
            page.keyboard.press('Escape')
    finally:
        page.close()
    assert not errors, errors


def test_recipe_code_keeps_readable_contrast_in_both_mobile_themes(playwright_browser, base_url):
    page, errors = _page(playwright_browser, 'es')
    page.set_viewport_size({'width': 390, 'height': 844})
    try:
        _goto(page, base_url, 'rankings')
        for theme in ('dark', 'light'):
            if page.evaluate('document.body.dataset.theme') != theme:
                page.locator('#theme-toggle').click()
            page.locator('#ranking-table-body [data-recipe-id]').first.click()
            colors = page.locator('.recipe-dialog pre').first.evaluate("e=>({fg:getComputedStyle(e).color,bg:getComputedStyle(e).backgroundColor})")
            def luminance(color):
                channels = [int(v)/255 for v in re.findall(r'\d+', color)[:3]]
                linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in channels]
                return sum(a*b for a,b in zip(linear, (.2126,.7152,.0722)))
            high, low = sorted((luminance(colors['fg']), luminance(colors['bg'])), reverse=True)
            assert (high+.05)/(low+.05) >= 4.5, (theme, colors)
            page.keyboard.press('Escape')
    finally:
        page.close()
    assert not errors, errors


def test_mobile_role_disclosure_keeps_rows_compact_and_preserves_complete_role(playwright_browser, base_url):
    page, errors = _page(playwright_browser, 'es')
    try:
        for width in (320, 390):
            page.set_viewport_size({'width': width, 'height': 844})
            _goto(page, base_url, 'rankings')
            heights = page.locator('#ranking-table-body tr').evaluate_all('es=>es.map(e=>e.getBoundingClientRect().height)')
            assert max(heights) <= 135, (width, max(heights))
            expected = page.locator('#ranking-table-body tr').first.locator('td:nth-child(2) .model-role').text_content()
            page.locator('#ranking-table-body [data-recipe-id]').first.click()
            assert page.locator('#recipe-dialog-role').is_visible()
            assert page.locator('#recipe-dialog-role').text_content() == expected
            page.keyboard.press('Escape')
    finally:
        page.close()
    assert not errors, errors


def test_tablet_header_controls_are_touch_sized(playwright_browser, base_url):
    page, errors = _page(playwright_browser, 'es')
    try:
        page.set_viewport_size({'width': 768, 'height': 900})
        _goto(page, base_url, 'rankings')
        sizes = page.locator('.view-tab,.plain-button').evaluate_all('es=>es.map(e=>({h:e.getBoundingClientRect().height,w:e.getBoundingClientRect().width}))')
        assert all(x['h'] >= 44 and x['w'] >= 44 for x in sizes), sizes
    finally:
        page.close()
    assert not errors, errors


def test_all_widths_languages_and_tabs_have_no_overflow(playwright_browser, base_url):
    expected_tabs = {
        "es": ["Resumen", "Rankings", "Evidencia", "Entregables"],
        "en": ["Overview", "Rankings", "Evidence", "Artifacts"],
    }
    for lang in LANGS:
        page, errors = _page(playwright_browser, lang)
        for width in WIDTHS:
            page.set_viewport_size({"width": width, "height": 844})
            for view in VIEWS:
                _goto(page, base_url, view, lang=lang)
                data = page.evaluate(
                    """() => {
                      const root = document.documentElement;
                      const tabs = [...document.querySelectorAll('.view-tab')];
                      const selected = tabs.filter(t => t.getAttribute('aria-selected') === 'true');
                      const visible = [...document.querySelectorAll('.view-panel')].filter(p => !p.hidden);
                      return {
                        innerWidth,
                        overflow: root.scrollWidth - root.clientWidth,
                        tabs: tabs.map(t => t.innerText.trim()),
                        selected: selected.map(t => ({view: t.dataset.view, text: t.innerText.trim()})),
                        visible: visible.map(p => p.dataset.view),
                        heroDisplay: getComputedStyle(document.querySelector('.hero')).display,
                      };
                    }"""
                )
                assert data["innerWidth"] == width, (width, lang, view, data)
                assert data["overflow"] <= 0, (width, lang, view, data)
                assert data["tabs"] == expected_tabs[lang], (width, lang, view, data["tabs"])
                assert len(data["selected"]) == 1 and data["selected"][0]["view"] == view, (width, lang, view, data)
                assert data["visible"] == [view], (width, lang, view, data)
                if view != "overview" and width <= 768:
                    assert data["heroDisplay"] == "none", (width, lang, view, data)
        page.close()
        assert not errors, (lang, errors)
