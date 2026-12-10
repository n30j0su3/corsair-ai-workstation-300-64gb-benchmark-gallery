"""R2 mobile navigation + dense report tables contract (real browser).

RED-first tests for the shared nav and the historical report pages. They pin the
mobile menu (compact bar, accessible disclosure, 44 px targets), the dense
card/key-value table treatment and the overflow affordances. Desktop >=1024 px
must keep the incumbent 46-47 px bar and inline links.
"""
from __future__ import annotations

import functools
import hashlib
import http.server
import re
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
NAV = ROOT / "shared" / "nav.js"
IMMUTABLE = ROOT / "flash-next-execution-20261124" / "index.html"
IMMUTABLE_SHA = "56a3a06749d4f681faabc708d6736022b1f27f3c83534e21eca4bc652abc3326"
PAGES = {
    "wave": "qwen4-inkling-wave-20261205/",
    "execution": "flash-next-execution-20261124/",
    "expertcache": "flash-next-expert-cache-20260912/",
    "bestreal": "best-real-bench/",
    "ladder": "context-ladder-20260710/",
    "dflash": "dflash-bench/",
    "turboquant": "dflash-bench/turboquant-followup/",
    "visual3d": "visual-3d-bench/",
    "secondary": "visual-3d-bench/secondary-artifacts/",
}
CHROMIUM_CANDIDATES = sorted(Path.home().glob(
    ".cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"
))
CHROMIUM = CHROMIUM_CANDIDATES[-1] if CHROMIUM_CANDIDATES else None


# ── static contracts ────────────────────────────────────────────────────────

def test_nav_mobile_menu_contract():
    src = NAV.read_text(encoding="utf-8")
    assert "fjson-nav-menu-btn" in src
    assert "fjson-tnav-menu-label" in src
    assert 'aria-controls="fjson-tnav-menu"' in src
    assert "aria-expanded" in src
    assert 'aria-current' in src
    assert "max-width:1023px" in src
    assert "min-height:56px" in src
    assert "min-width:44px;min-height:44px" in src
    # The old phone rule removed the labels; the dropdown must keep every name.
    assert not re.search(r"\.fjson-tnav-label\s*\{\s*display:none", src)
    items = src[src.index("var navItems = ["): src.index("  ];", src.index("var navItems = ["))]
    assert len(re.findall(r"\bid:\s*'", items)) == 9


def test_nav_scopes_box_sizing_and_keeps_desktop_rules_outside_media():
    src = NAV.read_text(encoding="utf-8")
    assert "#fjson-transversal-nav,#fjson-transversal-nav*" in src.replace(" ", "")
    assert "box-sizing:border-box" in src
    desktop = src[src.index(".fjson-tnav-inner{"): src.index("@media(max-width:1023px)")]
    assert "min-height:46px" in desktop
    assert "position:sticky" in src


def test_report_mobile_css_contract():
    src = NAV.read_text(encoding="utf-8")
    for token in (
        "fjson-kv-table",
        "fjson-table-scroll",
        "fjson-table-hint",
        "Desliza",
        "Swipe",
        "scroll-padding-top",
        "scroll-margin-top",
        "white-space:pre-wrap",
        "overflow-wrap:anywhere",
    ):
        assert token in src, token
    assert "grid-template-columns:repeat(2,minmax(0,1fr))" in src
    assert "grid-column:1/-1" in src
    assert "font:700 11px" in src
    assert "bodyRows <= 16" in src
    assert "data:," in src and 'rel="icon"' in src


def test_immutable_evidence_page_is_byte_identical():
    digest = hashlib.sha256(IMMUTABLE.read_bytes()).hexdigest()
    assert digest == IMMUTABLE_SHA


# ── browser harness ─────────────────────────────────────────────────────────

class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):  # noqa: D401 - silence server noise
        pass


@pytest.fixture(scope="module")
def base_url():
    handler = functools.partial(_Quiet, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


@pytest.fixture(scope="module")
def browser():
    sync_playwright = pytest.importorskip("playwright.sync_api").sync_playwright

    with sync_playwright() as p:
        kwargs = {"args": ["--no-sandbox"]}
        if CHROMIUM and CHROMIUM.is_file():
            kwargs["executable_path"] = str(CHROMIUM)
        instance = p.chromium.launch(**kwargs)
        try:
            yield instance
        finally:
            instance.close()


def _open(browser, base_url, path, width=390, lang="es", hash_=""):
    ctx = browser.new_context(
        viewport={"width": width, "height": 900}, device_scale_factor=1
    )
    ctx.add_init_script(
        "localStorage.setItem('fjson-gallery-lang', %r);"
        "localStorage.setItem('fjson-gallery-v2-lang', %r);"
        "localStorage.setItem('fjson-gallery-theme', 'dark');" % (lang, lang)
    )
    page = ctx.new_page()
    page.goto(base_url + "/" + path + hash_, wait_until="load")
    page.wait_for_function("document.getElementById('fjson-transversal-nav')")
    page.wait_for_timeout(350)
    return ctx, page


def _nav_metrics(page):
    return page.evaluate(
        """() => {
          const nav = document.getElementById('fjson-transversal-nav');
          const r = nav.getBoundingClientRect();
          return {h: r.height, w: r.width, top: r.top, bottom: r.bottom};
        }"""
    )


# ── navigation behaviour ────────────────────────────────────────────────────

@pytest.mark.parametrize("width", [320, 390, 768])
def test_mobile_nav_is_56px_with_accessible_disclosure(browser, base_url, width):
    ctx, page = _open(browser, base_url, PAGES["wave"], width=width)
    try:
        nav = _nav_metrics(page)
        assert 54 <= nav["h"] <= 60, nav
        assert page.evaluate("document.documentElement.scrollWidth") <= width + 1

        button = page.locator("#fjson-nav-menu-btn")
        assert button.is_visible()
        assert button.get_attribute("aria-expanded") == "false"
        panel = page.locator("#fjson-tnav-menu")
        assert not panel.is_visible()

        for selector in ("#fjson-nav-en", "#fjson-nav-es", "#fjson-nav-theme"):
            box = page.locator(selector).bounding_box()
            assert box and box["width"] >= 44 and box["height"] >= 44, (selector, box)

        button.click()
        assert button.get_attribute("aria-expanded") == "true"
        assert panel.is_visible()
        assert page.evaluate("document.documentElement.scrollWidth") <= width + 1
        links = panel.locator(".fjson-tnav-link")
        assert links.count() == 9
        texts = [t.strip() for t in links.all_inner_texts()]
        assert all(texts), texts
        labels = panel.locator(".fjson-tnav-label")
        assert labels.count() == 9
        assert all(labels.nth(i).is_visible() for i in range(9))
        active = panel.locator('.fjson-tnav-link[aria-current="page"]')
        assert active.count() == 1
        assert "Qwen4" in active.inner_text()

        page.keyboard.press("Escape")
        assert button.get_attribute("aria-expanded") == "false"
        assert not panel.is_visible()
        assert page.evaluate("document.activeElement && document.activeElement.id") == "fjson-nav-menu-btn"

        button.click()
        page.mouse.click(4, 850)
        assert button.get_attribute("aria-expanded") == "false"
        assert page.evaluate("document.activeElement && document.activeElement.id") == "fjson-nav-menu-btn"
    finally:
        ctx.close()


def test_mobile_nav_english_labels_targets_and_link_click_closes(browser, base_url):
    ctx, page = _open(browser, base_url, PAGES["wave"], width=320, lang="en")
    try:
        assert page.evaluate("document.documentElement.lang") == "en"
        menu_label = page.locator(".fjson-tnav-menu-label")
        assert menu_label.inner_text().strip() == "Pages"
        assert "theme" in page.locator("#fjson-nav-theme").get_attribute("aria-label").lower()
        brand = page.locator(".fjson-tnav-brand a").bounding_box()
        assert brand and brand["height"] >= 44

        page.locator("#fjson-nav-menu-btn").click()
        page.locator('.fjson-tnav-link[href*="best-real-bench"]').click()
        page.wait_for_load_state("load")
        page.wait_for_timeout(250)
        assert "best-real-bench" in page.url
        assert page.locator("#fjson-nav-menu-btn").get_attribute("aria-expanded") == "false"
        assert not page.locator("#fjson-tnav-menu").is_visible()
    finally:
        ctx.close()


def test_mobile_menu_name_does_not_overflow_padded_report_body(browser, base_url):
    for key in ('bestreal', 'dflash', 'turboquant'):
        ctx, page = _open(browser, base_url, PAGES[key], width=320)
        try:
            data = page.locator('#fjson-nav-menu-btn').evaluate("""el => {
              const r=el.getBoundingClientRect(), n=document.getElementById('fjson-transversal-nav').getBoundingClientRect();
              return {overflow:el.scrollWidth-el.clientWidth,navX:n.x,navY:n.y,navW:n.width};
            }""")
            assert data['overflow'] <= 1, (key, data)
            assert data['navX'] == 0 and data['navY'] == 0 and data['navW'] == 320, (key, data)
        finally:
            ctx.close()


def test_mobile_language_and_theme_toggles_keep_nav_consistent(browser, base_url):
    ctx, page = _open(browser, base_url, PAGES["wave"], width=390)
    try:
        assert page.locator(".fjson-tnav-menu-label").inner_text().strip() == "Páginas"
        page.locator("#fjson-nav-en").click()
        page.wait_for_timeout(150)
        assert page.evaluate("document.documentElement.lang") == "en"
        assert page.locator(".fjson-tnav-menu-label").inner_text().strip() == "Pages"
        assert "Gallery" in page.locator(".fjson-tnav-link .fjson-tnav-label").first.inner_text()
        assert round(_nav_metrics(page)["h"]) == 57

        page.locator("#fjson-nav-theme").click()
        page.wait_for_timeout(120)
        assert page.evaluate("document.body.classList.contains('fjson-light')")
        assert page.locator("#fjson-nav-theme").get_attribute("aria-pressed") == "true"
        assert "theme" in page.locator("#fjson-nav-theme").get_attribute("aria-label").lower()

        page.locator("#fjson-nav-es").click()
        page.wait_for_timeout(150)
        assert page.locator(".fjson-tnav-menu-label").inner_text().strip() == "Páginas"
        assert "Galería" in page.locator(".fjson-tnav-link .fjson-tnav-label").first.inner_text()
        assert page.evaluate("document.documentElement.lang") == "es"
    finally:
        ctx.close()


def test_desktop_nav_render_unchanged(browser, base_url):
    for path in (PAGES["wave"], PAGES["bestreal"]):
        ctx, page = _open(browser, base_url, path, width=1280)
        try:
            nav = _nav_metrics(page)
            assert 45 <= nav["h"] <= 49, (path, nav)
            assert not page.locator("#fjson-nav-menu-btn").is_visible()
            assert page.locator(".fjson-tnav-title").is_visible()
            labels = page.locator(".fjson-tnav-link .fjson-tnav-label")
            assert labels.count() == 9
            assert all(labels.nth(i).is_visible() for i in range(9))
            assert page.evaluate("document.documentElement.scrollWidth") <= 1281
        finally:
            ctx.close()


# ── table density and overflow affordances ─────────────────────────────────

def test_bestreal_cards_use_two_column_rows(browser, base_url):
    ctx, page = _open(browser, base_url, PAGES["bestreal"], width=390)
    try:
        tables = page.locator("table.fjson-card-table")
        assert tables.count() == 2
        for i in range(tables.count()):
            rows = tables.nth(i).locator("tbody tr")
            assert rows.count() > 0
            first = rows.first
            assert first.evaluate("el => getComputedStyle(el).display") == "grid"
            assert len(first.evaluate("el => getComputedStyle(el).gridTemplateColumns").split()) == 2
            row_box = first.bounding_box()
            cells = first.locator("td")
            first_box = cells.first.bounding_box()
            assert first_box["width"] >= row_box["width"] - 30
            label = cells.first.evaluate("el => getComputedStyle(el, '::before').fontSize")
            assert label == "11px"
            value = cells.nth(1).evaluate("el => getComputedStyle(el).fontSize")
            assert value in ("13px", "14px")
        assert page.evaluate("document.documentElement.scrollWidth") <= 391
        height = page.evaluate("document.documentElement.scrollHeight")
        assert height < 5000, height  # baseline 6414 px
    finally:
        ctx.close()


def test_execution_key_value_tables_stay_compact_and_pre_wraps(browser, base_url):
    ctx, page = _open(browser, base_url, PAGES["execution"], width=390)
    try:
        kv = page.locator("table.fjson-kv-table")
        assert kv.count() >= 10
        first = kv.first
        assert first.evaluate("el => getComputedStyle(el).display") == "table"
        assert not first.evaluate("el => el.classList.contains('fjson-card-table')")
        ratio = first.evaluate(
            """el => el.querySelector('tbody td').getBoundingClientRect().width /
                     el.getBoundingClientRect().width"""
        )
        assert ratio <= 0.45, ratio
        assert page.evaluate("document.documentElement.scrollWidth") <= 391
        pres = page.locator("pre")
        assert pres.count() > 0
        for i in range(pres.count()):
            overflow = pres.nth(i).evaluate("el => el.scrollWidth - el.clientWidth")
            assert overflow <= 2, (i, overflow)
        height = page.evaluate("document.documentElement.scrollHeight")
        assert height < 35000, height  # baseline 36911 px; pre wrapping adds lines
    finally:
        ctx.close()


def test_large_tables_keep_scroll_hint_caption_and_anchor_clearance(browser, base_url):
    ctx, page = _open(browser, base_url, PAGES["ladder"], width=390)
    try:
        table = page.locator("table").nth(1)
        assert not table.evaluate("el => el.classList.contains('fjson-card-table')")
        host = page.locator(".fjson-table-scroll").nth(1)
        assert host.evaluate("el => el.scrollWidth") > host.evaluate("el => el.clientWidth") + 10
        hint = host.locator("xpath=preceding-sibling::*[contains(@class,'fjson-table-hint')][1]")
        assert hint.count() == 1 and hint.is_visible()
        assert "desliza" in hint.inner_text().lower()
        host.evaluate("el => { el.scrollLeft = el.scrollWidth; }")
        page.wait_for_timeout(80)
        last = table.locator("thead th").last
        assert last.evaluate(
            """el => el.getBoundingClientRect().right <=
                     el.closest('.fjson-table-scroll').getBoundingClientRect().right + 2"""
        )
    finally:
        ctx.close()

    ctx, page = _open(browser, base_url, PAGES["execution"], width=320, hash_="#metricas")
    try:
        page.wait_for_timeout(150)
        top = page.evaluate("document.getElementById('metricas').getBoundingClientRect().top")
        nav_bottom = _nav_metrics(page)["bottom"]
        assert top >= nav_bottom - 2, (top, nav_bottom)
        assert page.evaluate("document.documentElement.scrollWidth") <= 321
    finally:
        ctx.close()


# ── every named historical page, every phone width, both languages ──────────

def test_named_report_pages_have_no_mobile_overflow(browser, base_url):
    failures = []
    for key, path in PAGES.items():
        for width in (320, 360, 390, 480, 768):
            langs = ("es", "en") if width == 390 else ("es",)
            for lang in langs:
                ctx, page = _open(browser, base_url, path, width=width, lang=lang)
                try:
                    data = page.evaluate(
                        """(width) => {
                          const out = {doc: document.documentElement.scrollWidth,
                                       nav: document.getElementById('fjson-transversal-nav').getBoundingClientRect().height,
                                       bad: []};
                          const sel = 'img,svg,canvas,video,figure,h1,h2,h3';
                          document.querySelectorAll(sel).forEach(el => {
                            const r = el.getBoundingClientRect();
                            if (r.width && (r.right > width + 1.5 || r.left < -1.5)) {
                              out.bad.push(el.tagName + '.' + el.className + ':' +
                                           Math.round(r.left) + ',' + Math.round(r.right));
                            }
                          });
                          document.querySelectorAll('caption').forEach(el => {
                            const r = el.getBoundingClientRect();
                            if (r.width && (r.right > width + 1.5 || r.left < -1.5)) {
                              out.bad.push('CAPTION:' + Math.round(r.left) + ',' + Math.round(r.right));
                            }
                          });
                          let pre = 0;
                          document.querySelectorAll('pre').forEach(el => {
                            if (el.scrollWidth - el.clientWidth > 2) pre++;
                          });
                          out.pre = pre;
                          return out;
                        }""",
                        width,
                    )
                    if data["doc"] > width + 1 or data["bad"] or data["pre"]:
                        failures.append((key, width, lang, data))
                finally:
                    ctx.close()
    assert not failures, failures[:12]


def test_card_table_captions_use_available_mobile_width(browser, base_url):
    ctx, page = _open(browser, base_url, PAGES['wave'], width=390)
    try:
        widths = page.locator('table.fjson-card-table>caption').evaluate_all('es=>es.map(e=>({caption:e.getBoundingClientRect().width,table:e.parentElement.getBoundingClientRect().width}))')
        assert widths
        assert all(x['caption'] >= x['table']*.9 for x in widths), widths
    finally:
        ctx.close()


def test_tablet_overflow_hints_match_every_table(browser, base_url):
    for key in ('execution','dflash'):
        ctx, page = _open(browser, base_url, PAGES[key], width=768)
        try:
            bad = page.locator('table').evaluate_all("""es=>es.filter(t=>{
              const host=t.closest('.fjson-table-scroll');
              const overflow=t.getBoundingClientRect().width>t.parentElement.getBoundingClientRect().width+2 || (host && host.scrollWidth>host.clientWidth+2);
              return overflow && (!host || !host.previousElementSibling || host.previousElementSibling.hidden);
            }).length""")
            assert bad == 0, (key,bad)
        finally:
            ctx.close()


def test_report_caption_light_theme_contrast(browser, base_url):
    ctx,page = _open(browser, base_url, PAGES['wave'], width=390)
    try:
        page.locator('#fjson-nav-theme').click()
        color=page.locator('caption').first.evaluate('e=>getComputedStyle(e).color')
        def lum(rgb):
            v=[int(n)/255 for n in re.findall(r'\d+',rgb)[:3]]
            v=[n/12.92 if n<=.04045 else ((n+.055)/1.055)**2.4 for n in v]
            return sum(a*b for a,b in zip(v,(.2126,.7152,.0722)))
        foreground=lum(color);background=lum('rgb(246,251,255)')
        assert (background+.05)/(foreground+.05)>=4.5,color
    finally:
        ctx.close()


def test_execution_section_nav_remains_reachable_below_global_nav(browser, base_url):
    ctx,page = _open(browser, base_url, PAGES['execution'], width=390)
    try:
        native=page.locator('nav.top .nav-in')
        assert native.evaluate('e=>getComputedStyle(e).overflowX')=='auto'
        native.evaluate('e=>e.scrollLeft=e.scrollWidth')
        assert native.locator('a').last.evaluate('e=>e.getBoundingClientRect().right<=innerWidth')
        page.evaluate('window.scrollTo(0,1500)')
        page.wait_for_timeout(150)
        top=page.locator('nav.top').bounding_box()
        global_nav=page.locator('#fjson-transversal-nav').bounding_box()
        assert top['y']>=global_nav['y']+global_nav['height'],(top,global_nav)
    finally:
        ctx.close()


def test_mobile_touch_targets_and_icons_are_44(browser, base_url):
    failures = []
    for key in ("wave", "execution", "expertcache", "bestreal", "ladder", "dflash", "turboquant", "visual3d", "secondary"):
        ctx, page = _open(browser, base_url, PAGES[key], width=390)
        try:
            bad = page.evaluate(
                """() => {
                  const bad = [];
                  const sel = 'a.pill,a.button,a.skip,a.skip-link,header a,.top a,summary,button:not(.fjson-tnav-btn)';
                  document.querySelectorAll(sel).forEach(el => {
                    const r = el.getBoundingClientRect();
                    const st = getComputedStyle(el);
                    if (st.display === 'none' || st.visibility === 'hidden' || r.width === 0) return;
                    if (r.height < 43.5) bad.push((el.tagName + '.' + el.className + ':' +
                                                   el.textContent.trim().slice(0, 30) + ':' +
                                                   Math.round(r.height)));
                  });
                  const icon = document.querySelector('link[rel~="icon"]');
                  return {bad, icon: icon ? icon.getAttribute('href') : null};
                }"""
            )
            if bad["bad"] or not (bad["icon"] or "").startswith("data:"):
                failures.append((key, bad))
        finally:
            ctx.close()
    assert not failures, failures
