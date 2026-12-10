"""2026-12-05 metrics refresh: current lane state in the public gallery tables.

Locks four contracts: the three new lanes are indexed with their real battery,
their numbers tie to the wave dataset, the comparable Bench v2.2 rows and the
protected default are untouched, and the summary/latest blocks stay coherent.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GALLERY = ROOT / "data" / "gallery-v2.json"
WAVE = ROOT / "qwen4-inkling-wave-20261205" / "data.json"
INDEX = ROOT / "index.html"
README = ROOT / "README.md"

QWEN4 = "qwen4-35b-a3b-ud-q4-k-xl"
INKLING = "inkling-2-mini-ud-q4-k-xl-dspark"
FAST = "qwen4-35b-a3b-fast"
WAVE_ID = "qwen4-inkling-wave-20261205"


def _gallery():
    return json.loads(GALLERY.read_text(encoding="utf-8"))


def _wave():
    return json.loads(WAVE.read_text(encoding="utf-8"))


def _models():
    return {m["id"]: m for m in _gallery()["models"]}


def test_new_lanes_are_indexed_with_their_real_batteries():
    models = _models()
    for mid in (QWEN4, INKLING, FAST):
        model = models[mid]
        assert model["metrics"]["quality"] is None, f"{mid}: quality must not borrow Bench v2.2"
        assert model["metrics"]["passes"] == "13/13", f"{mid}: battery must be recorded"
        assert model["evidence"] == [WAVE_ID], f"{mid}: evidence must point at the wave"
    assert models[QWEN4]["status"] == "certified"
    assert models[INKLING]["status"] == "certified"
    assert models[FAST]["status"] == "certified"  # owner acceptance 2026-12-10


def test_new_lane_metrics_tie_to_the_wave_dataset():
    models = _models()
    wave = _wave()
    qwen4 = wave["qwen4"]
    fast = qwen4["family"]["fast"]
    inkling = wave["inkling"]

    assert models[QWEN4]["metrics"]["decode_tps"] == qwen4["weighted_decode_tps"] == 63.48
    assert models[QWEN4]["metrics"]["prefill_tps"] == fast["prefill_tps_before"] == 390.55
    assert models[QWEN4]["metrics"]["context_tokens"] == qwen4["recipe"]["context_tokens"] == 131072

    assert models[INKLING]["metrics"]["decode_tps"] == inkling["decode_tps_after"] == 37.3
    assert models[INKLING]["metrics"]["prefill_tps"] == inkling["needle"]["prefill_tps"] == 73.0
    assert models[INKLING]["metrics"]["mtp_pct"] == round(inkling["acceptance"] * 100)
    assert models[INKLING]["metrics"]["context_tokens"] == 131072

    assert models[FAST]["metrics"]["prefill_tps"] == fast["prefill_tps_after"] == 422.63
    assert models[FAST]["metrics"]["decode_tps"] is None, "fast decode was not measured in the sheet"


def test_summary_counts_match_the_model_table():
    data = _gallery()
    comparable = sum(1 for m in data["models"] if m["metrics"]["quality"] is not None)
    assert data["summary"]["models"] == len(data["models"]) == 29
    assert data["summary"]["verified_models"] == comparable == 25
    assert data["summary"]["bench_runs"] == 96
    assert data["summary"]["visual_artifacts"] == 64


def test_rankings_cover_every_model_without_moving_the_champions():
    data = _gallery()
    ids = {m["id"] for m in data["models"]}
    for rank in ("quality", "decode", "prefill", "context"):
        assert set(data["rankings"][rank]) == ids, f"{rank}: ranking does not cover every model"
        assert len(data["rankings"][rank]) == len(data["models"]), f"{rank}: duplicate ids"
    assert data["rankings"]["decode"][0] == "qwopus36-35b-a3b-q6-mtp"
    assert data["rankings"]["prefill"][0] == "ornith1-9b-q8"
    assert data["rankings"]["context"][0] == "qwopus36-35b-a3b-q6-mtp"


def test_architect_stays_default_and_keeps_its_historical_bench_row():
    data = _gallery()
    arch = _models()["qwopus36-35b-a3b-q6-mtp"]
    assert data["latest"]["default"] == "architect-35b-q6"
    assert arch["status"] == "certified"
    assert "protected default" in arch["role"]
    # The Mesa canary used a different runtime revision: the ranked Bench v2.2
    # row must keep its measured bytes instead of being overwritten.
    assert arch["metrics"]["decode_tps"] == 71.2
    assert arch["metrics"]["prefill_tps"] == 320.3
    latest = data["latest"]["architect"]
    assert latest["mesa_uplift"]["prefill_pct"] == 7.68
    assert latest["mesa_uplift"]["decode_pct"] == 4.09
    assert latest["mesa_uplift"]["prefill_before_tps"] == 384.60
    assert latest["mesa_uplift"]["prefill_after_tps"] == 414.13
    assert latest["mesa_uplift"]["decode_before_tps"] == 51.66
    assert latest["mesa_uplift"]["decode_after_tps"] == 53.78
    battery = latest["router_battery"]
    assert (battery["passed"], battery["total"], battery["failed_case"]) == (12, 13, "doc_qa_report")
    assert (battery["seconds"], battery["generated_tokens"], battery["weighted_decode_tps"]) == (159, 8748, 76.51)


def test_flash_next_is_certified_on_demand_and_metrics_are_unchanged():
    flash = _models()["qwen38-flash-next-ud-iq3-xxs"]
    assert flash["status"] == "certified"
    assert "64K" in flash["role"]
    assert flash["metrics"]["decode_tps"] == 35.76
    assert flash["metrics"]["passes"] == "3/3"


def test_latest_blocks_publish_the_new_lanes_with_their_gates():
    latest = _gallery()["latest"]
    wave = _wave()
    qwen4 = latest["qwen4_inkling"]
    assert qwen4["status"] == "CERTIFIED_ON_DEMAND_STANDALONE_AGENT_QWEN4"
    assert qwen4["activation"] == "ENABLED_ON_DEMAND"
    assert qwen4["prefill_tps"] == 390.55 and qwen4["prefill_tokens"] == 121249
    assert qwen4["acceptance_range"] == "0.58-0.82"

    inkling = latest["inkling"]
    assert inkling["status"] == "CERTIFIED_ON_DEMAND_STANDALONE_CHAT_DSPARK"
    assert inkling["battery"] == "13/13 in both arms"
    assert inkling["decode"] == "29.5 to 37.3 tok/s (+26.5%)"
    assert inkling["needle"] == "5/5 at 122,427 tokens"
    assert inkling["depth_sweep_tps"] == [p["tps"] for p in wave["inkling"]["depth_sweep"]]
    assert inkling["lifecycle"] == "16/16; alias ready in 77 s"

    fast = latest["qwen4_fast"]
    assert fast["status"] == "CERTIFIED_ON_DEMAND_AGENT_FAST"
    assert fast["battery"] == "13/13"
    assert "8.21%" in fast["prefill"] and "121,249" in fast["prefill"]
    assert "owner acceptance" in fast["qa"] and "visual QA remains separate" in fast["qa"]


def test_methodology_states_what_is_and_is_not_comparable():
    methodology = _gallery()["methodology"]
    joined = " ".join(str(v) for v in methodology.values())
    assert "13-case case-v1 battery" in joined
    assert "instead of Bench v2.2" in joined
    assert "not directly comparable" in joined
    assert "not merged into the ranked row" in joined


def test_retired_lanes_are_not_reintroduced_and_history_is_kept():
    ids = set(_models())
    for retired in (
        "qwen38-flash-next-expert-cache-64k",
        "coding-coder-27b-q6",
        "qwen38-27b-q4-maxctx",
        "thinkingcap-27b-q4",
        "lfm25-2.6b-fast",
        "agentworld-35b-q8",
        "qwen38-flash-next-q4",
    ):
        assert retired not in ids
    for kept in ("gemma4-e4b-q4-mtp", "qwen38-flash-next-ud-iq3-xxs", "qwen38-27b-q6"):
        assert kept in ids


def test_public_surfaces_have_no_private_paths_hosts_or_ids():
    forbidden = [
        re.compile(r"/home/"),
        re.compile(r"/Users/"),
        re.compile(r"\b[A-Za-z]:\\"),
        re.compile(r"\blocalhost\b", re.IGNORECASE),
        re.compile(r"\b127\.0\.0\.1\b"),
        re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b"),
        re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
        re.compile(r"\b\d{16,}\b"),
        re.compile(r"\bBearer\s+\S+", re.IGNORECASE),
    ]
    offenders = []
    for surface in (GALLERY, INDEX, README):
        text = surface.read_text(encoding="utf-8")
        for pat in forbidden:
            for match in pat.finditer(text):
                offenders.append((surface.name, match.group(0)))
    assert not offenders, f"private token leaked: {offenders!r}"
