"""Current lane evidence stays separate from historical benchmark scores."""
from pathlib import Path
import json,re,subprocess
R=Path(__file__).resolve().parents[1]
W='qwen4-native-context-20261210'
def data():return json.loads((R/W/'data.json').read_text())
def test_current_fast_acceptance_does_not_rewrite_benchmark_metrics():
    now=json.loads((R/'data/gallery-v2.json').read_text());old=json.loads(subprocess.check_output(['git','show','origin/main:data/gallery-v2.json'],cwd=R))
    assert now['latest']['default']==old['latest']['default']=='architect-35b-q6'
    a={x['id']:x for x in now['models']};b={x['id']:x for x in old['models']};assert a.keys()==b.keys()
    assert a['qwen4-35b-a3b-fast']['status']=='certified'
    for k in b:assert a[k]['metrics']==b[k]['metrics']
    assert now['summary']==old['summary'] and now['rankings']==old['rankings']
    assert now['latest']['qwen4_fast']['status']=='CERTIFIED_ON_DEMAND_AGENT_FAST'

def test_every_wave_registration_and_bilingual_entry_exists():
    d=json.loads((R/'data/gallery-v2.json').read_text());assert any(x['id']==W for x in d['evidence'])
    for f in ['index.html','README.md','shared/gallery-v2.js','shared/nav.js']:assert W in (R/f).read_text(),f
    html=(R/W/'index.html').read_text();assert '../shared/nav.js' in html and 'fjson:langchange' in html and 'data.json' in html
    assert data()['schema']=='fjson-gallery-campaign/v1'

def test_raw_fit_failed_task_and_native_work_are_distinct():
    d=data();assert d['raw']['prompt_tokens']==198911 and d['raw']['output_tokens']==9190
    assert d['raw']['task_status']=='STRICT_SCHEMA_FAIL' and d['prior_repair']['accepted'] is False
    assert d['allocation']=={'server_context':262144,'pi_context':196608}
    assert d['native']['status']=='FAIL_CONTROLLER_ABORT'
    assert d['native']['completed_tasks']==0 and d['native']['attempts']==2
    assert d['native']['input_max_tokens']==152647
    assert d['status']['default_model']=='architect-35b-q6'
    assert 'telegram_ui_qa' not in d['status']
    assert d['status']['flash_r6']=='STAGED_NOT_CERTIFIED' and d['flash']['watchdog_certified'] is False

def test_numeric_leaves_trace_to_public_source_projection():
    d=data();sheet=json.loads((R/W/'SOURCE-SHEET.json').read_text());rows={x['id']:x for x in sheet['rows']}
    def walk(x,p=''):
        if isinstance(x,dict):
            for k,v in x.items():yield from walk(v,p+'.'+k if p else k)
        elif isinstance(x,list):
            for i,v in enumerate(x):yield from walk(v,p+'.'+str(i))
        elif type(x) in [int,float]:yield p,x
    for key,value in walk(d):
        assert key in rows and rows[key]['value']==value,key
        row=rows[key];source=(R/W/row['source_file']);assert source.is_file()
        lines=source.read_text().splitlines();assert row['source_quote'] in lines[row['source_line']-1]

def test_new_surfaces_are_public_safe_and_shared_css_unchanged():
    for p in (R/W).rglob('*'):
        if p.is_file() and p.suffix in ['.json','.html','.js','.md']:
            text=p.read_text();assert not re.search(r'/home/|\b127\.0\.0\.1\b|\b192\.168\.|\b172\.(?:1[6-9]|2\d|3[01])\.|\b\d{17,20}\b',text,re.I),p
    assert (R/'shared/gallery-v2.css').read_bytes()==subprocess.check_output(['git','show','origin/main:shared/gallery-v2.css'],cwd=R)
    source='f57a7a5aaca673f63d56f236f5bb569e1bfe3e6a'
    def technical(value,path=()):
        out={}
        if isinstance(value,dict):
            for key,child in value.items():
                if key not in {'human_'+'qa','telegram_ui_qa'}:out.update(technical(child,path+(key,)))
        elif isinstance(value,list):
            for index,child in enumerate(value):out.update(technical(child,path+(index,)))
        elif not isinstance(value,str) or (path and (str(path[-1]).endswith(('_sha256','_code')) or path[-1] in {'command','runtime','alias','lane'})):
            out[path]=value
        return out
    for folder in ['qwen4-35b-a3b-real-work-20261209','qwen4-inkling-wave-20261205']:
        changed=set(subprocess.check_output(['git','diff','--name-only',source,'--',folder],cwd=R,text=True).splitlines())
        assert changed <= {folder+'/data.json',folder+'/index.html'}
        old=json.loads(subprocess.check_output(['git','show',source+':'+folder+'/data.json'],cwd=R))
        assert technical(old)==technical(json.loads((R/folder/'data.json').read_text()))
        old_html=subprocess.check_output(['git','show',source+':'+folder+'/index.html'],cwd=R,text=True)
        assert re.findall(r'<style[^>]*>.*?</style>',old_html,re.S)==re.findall(r'<style[^>]*>.*?</style>',(R/folder/'index.html').read_text(),re.S)
