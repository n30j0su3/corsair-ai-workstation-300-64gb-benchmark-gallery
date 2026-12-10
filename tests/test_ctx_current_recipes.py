from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1]
W='qwen4-native-context-20261210'

def test_current_operational_recipes_keep_historical_commands_separate():
    import shlex
    now=json.loads((R/'data/model-recipes-v1.json').read_text())
    old=json.loads((R/W/'sources/historical-recipe-identities.json').read_text())['historical_recipes']
    proof=json.loads((R/W/'sources/current-recipe-argv.json').read_text())
    for rid,entry in proof['recipes'].items():
        recipe=now['recipes'][rid]
        assert hashlib.sha256(recipe['historical_command'].encode()).hexdigest()==old[rid]['command_sha256']
        assert recipe['historical_runtime']==old[rid]['runtime']
        assert recipe['historical_command']!=recipe['command']
        assert shlex.split(recipe['command'])==entry['argv']
        assert '--cache-ram 0' in recipe['command'] and 'b13018' in recipe['runtime']
        assert recipe['assets'][0]['sha256']==proof['shard1_sha256']
        assert recipe['download_revision']==proof['download_revision']
    assert now['recipes']['qwen4-35b-a3b-fast']['status']=='CERTIFIED_ON_DEMAND_AGENT_FAST'
