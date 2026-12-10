"""Current recipe coverage and real copyable popup contracts.

These checks execute UI controls and shell parsing, never model inference.
"""
import json
import re
import shlex
import subprocess
from pathlib import Path

import pytest

from test_gallery_mobile_home_r2 import base_url, playwright_browser

ROOT = Path(__file__).resolve().parents[1]
NEW_IDS = (
    'qwen4-35b-a3b-ud-q4-k-xl',
    'inkling-2-mini-ud-q4-k-xl-dspark',
    'qwen4-35b-a3b-fast',
)


def load():
    return json.loads((ROOT / 'data/model-recipes-v1.json').read_text())


def resolve(data, mid):
    return data['recipes'].get(data.get('aliases', {}).get(mid, mid))


def test_every_gallery_model_resolves_to_a_nonempty_recipe():
    data=load()
    gallery=json.loads((ROOT/'data/gallery-v2.json').read_text())
    missing=[m['id'] for m in gallery['models'] if not resolve(data,m['id'])]
    assert not missing, missing
    for alias,target in data.get('aliases',{}).items():
        assert target in data['recipes'], (alias,target)
    for mid in NEW_IDS:
        recipe=resolve(data,mid)
        assert recipe['model_file'] and recipe['command'] and recipe['source']
        assert recipe['runtime'] and recipe['requirements'] and recipe['source_url']
        assert recipe['i18n']['es']['notes'] and recipe['i18n']['en']['notes']


def test_fast_recipe_reflects_owner_acceptance_without_reusing_old_metrics():
    recipe=resolve(load(),'qwen4-35b-a3b-fast')
    assert recipe and recipe['status']=='CERTIFIED_ON_DEMAND_AGENT_FAST'
    assert recipe['historical_command'] and recipe['historical_runtime']
    assert 'CERTIFIED_ON_DEMAND_AGENT_FAST' in recipe['i18n']['es']['notes']
    assert 'CERTIFIED_ON_DEMAND_AGENT_FAST' in recipe['i18n']['en']['notes']


def test_new_model_download_assets_are_publicly_pinned_and_checksummed():
    data=load()
    for mid in NEW_IDS:
        recipe=resolve(data,mid)
        assert recipe and recipe.get('assets'), mid
        pin=('8078d149286eec7193795413b9e0643da6d11fa1' if mid.startswith('inkling')
             else '3260a77d6f04ad2a5b227b1915b6a1d148140fad')
        assert pin in recipe['source_url'],mid
        for asset in recipe['assets']:
            assert re.fullmatch(r'[0-9a-f]{64}',asset['sha256']), (mid,asset)
            assert '/resolve/'+pin+'/' in asset['source_url'],(mid,asset)
            assert asset['basename'] in asset['source_url'],(mid,asset)


def test_recipe_commands_are_shell_parseable_and_no_private_paths_are_published():
    data=load()
    for mid,recipe in data['recipes'].items():
        for key in ('command','upstream_equivalent'):
            cmd=recipe.get(key)
            if not cmd:continue
            args=shlex.split(cmd)
            assert args[0]=='llama-server',(mid,key)
            assert '-m' in args or '--model' in args,(mid,key)
            if '--reasoning-budget-message' in args:
                message=args[args.index('--reasoning-budget-message')+1]
                assert ' ' in message, (mid,key,'unquoted reasoning budget message')
            parsed=subprocess.run(['bash','-n'],input=cmd,text=True,capture_output=True)
            assert parsed.returncode==0,(mid,key,parsed.stderr)
            assert not re.search(r'/home/|/Users/|192\.168\.|Bearer\s+|api[_-]?key=',cmd,re.I),(mid,key)
    # Portability variants must never claim measured equivalence by dropping flags.
    assert 'identical metrics' not in data.get('harness_note','')
    assert 'same measurements can be reproduced on vanilla' not in data.get('backend_note','')


def test_popup_command_heading_is_not_bound_to_the_wrong_fork():
    html=(ROOT/'index.html').read_text()
    assert 'data-en="Launch command"' in html
    assert 'Comando de lanzamiento' in html
    assert 'recipe-dialog-requirements' in html


def test_popup_publishes_source_links_and_download_checksums():
    html=(ROOT/'index.html').read_text()
    app=(ROOT/'shared/gallery-v2.js').read_text()
    assert 'id="recipe-dialog-source-link"' in html
    assert 'id="recipe-assets-block"' in html
    assert 'id="recipe-dialog-assets"' in html
    assert "recipe.assets" in app
    assert "sourceLink.href" in app


def test_localization_cannot_change_technical_command_payloads():
    for mid, recipe in load()['recipes'].items():
        for lang, translated in recipe.get('i18n',{}).items():
            assert set(translated)<= {'title','source','notes','requirements','fork_note','runtime'}, (mid,lang)
    app=(ROOT/'shared/gallery-v2.js').read_text()
    assert "['title', 'source', 'notes', 'requirements', 'fork_note', 'runtime']" in app


@pytest.mark.parametrize('mid',NEW_IDS)
@pytest.mark.parametrize('lang',('es','en'))
def test_new_model_popup_renders_and_copies_exact_commands(playwright_browser,base_url,mid,lang):
    data=load();recipe=resolve(data,mid)
    assert recipe,mid
    c=playwright_browser.new_context(permissions=['clipboard-read','clipboard-write'])
    c.add_init_script("localStorage.setItem('fjson-gallery-v2-lang',%r);localStorage.setItem('fjson-gallery-lang',%r);"%(lang,lang))
    page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    try:
        for width in (320,390,1280):
            page.set_viewport_size({'width':width,'height':844})
            page.goto(base_url+'?view=rankings',wait_until='networkidle')
            trigger=page.locator('#ranking-table-body [data-recipe-id="'+mid+'"]')
            trigger.click()
            assert page.locator('#recipe-dialog').evaluate('e=>e.open')
            assert page.locator('#recipe-dialog-command').text_content()==recipe['command']
            localized=recipe.get('i18n',{}).get(lang,{})
            assert page.locator('#recipe-dialog-notes').text_content()==localized.get('notes',recipe['notes'])
            assert page.locator('#recipe-dialog-requirements').is_visible()
            source_link=page.locator('#recipe-dialog-source-link')
            assert source_link.is_visible()
            assert source_link.evaluate('e=>e.getBoundingClientRect().height')>=44
            assert source_link.evaluate('e=>getComputedStyle(e).color')==page.locator('#recipe-dialog-source').evaluate('e=>getComputedStyle(e).color')
            assert page.locator('#recipe-dialog-requirements').text_content()==localized.get('requirements',recipe['requirements'])
            assert page.locator('#recipe-dialog-command').evaluate('e=>e.parentElement.scrollWidth-e.parentElement.clientWidth')<=1
            assert page.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')==0
            await_seed="async()=>await navigator.clipboard.writeText('RECIPE_QA_SENTINEL')"
            page.evaluate(await_seed)
            page.locator('.recipe-copy[data-target="recipe-dialog-command"]').click()
            page.wait_for_timeout(50)
            assert page.evaluate('async()=>await navigator.clipboard.readText()')==recipe['command']
            page.locator('.recipe-dialog-close').click()
            assert not page.locator('#recipe-dialog').evaluate('e=>e.open')
            assert page.evaluate('document.activeElement.getAttribute("data-recipe-id")')==mid
    finally:
        c.close()
    assert not errors,errors
