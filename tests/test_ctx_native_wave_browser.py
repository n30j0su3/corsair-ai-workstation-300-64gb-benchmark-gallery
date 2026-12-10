"""New wave browser gate; no model calls or external downloads."""
from pathlib import Path
import json,os
import pytest
from test_gallery_mobile_home_r2 import base_url,playwright_browser
ROOT=Path(__file__).resolve().parents[1]
W='qwen4-native-context-20261210'

@pytest.mark.parametrize('lang',['es','en'])
def test_new_wave_reads_in_both_languages_and_all_breakpoints(playwright_browser,base_url,lang):
    ctx=playwright_browser.new_context()
    ctx.add_init_script("localStorage.setItem('fjson-gallery-v2-lang',%r);localStorage.setItem('fjson-gallery-lang',%r);"%(lang,lang))
    page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda e:errors.append(e.text) if e.type=='error' else None)
    out=Path(os.environ.get('GALLERY_QA_OUT',str(ROOT.parent/'gallery-browser')));out.mkdir(parents=True,exist_ok=True)
    rows=[]
    try:
        for width in [320,360,390,480,768,1280]:
            page.set_viewport_size({'width':width,'height':900 if width>=768 else 844});page.goto(base_url+W+'/',wait_until='networkidle')
            page.wait_for_selector('#app .hero h1');assert page.evaluate('document.documentElement.lang')==lang
            text=page.locator('#app').inner_text().casefold()  # approved CSS uppercases eyebrow text
            assert ('Capacidad observada' if lang=='es' else 'Observed capacity').casefold() in text
            assert ('Trabajo nativo' if lang=='es' else 'Native work').casefold() in text
            assert 'strict_schema_fail' in text and 'certified_on_demand_agent_fast' in text
            assert ('Measured input' if lang=='es' else 'Entrada medida').casefold() not in text
            before=page.locator('#app section').count()
            dims=page.evaluate('({client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,inner:innerWidth})');assert dims['scroll']==dims['client'] and dims['inner']==width,dims
            if width<1024:
                page.locator('#fjson-nav-menu-btn').click();assert page.locator('#fjson-tnav-menu').is_visible();assert page.locator('.fjson-tnav-link').count()==9;page.locator('#fjson-nav-menu-btn').click()
            page.evaluate('window.scrollTo(0,document.body.scrollHeight)');assert page.locator('#fuentes').is_visible();assert page.locator('footer').is_visible();page.evaluate('window.scrollTo(0,0)')
            assert page.locator('#app section').count()==before
            if width in [390,1280]:page.screenshot(path=str(out/('native-wave-'+lang+'-'+str(width)+'.png')),full_page=False)
            rows.append({'width':width,'lang':lang,'overflow':dims['scroll']-dims['client'],'sections':before,'language_checked':True})
        (out/('wave-'+lang+'-geometry.json')).write_text(json.dumps(rows,indent=2)+'\n')
    finally:ctx.close()
    assert not errors,errors
