"""2026-12-05 gallery wave: Qwen4-35B-A3B + Inkling-2-Mini DSpark.

Guards four contracts: every published number stays tied to the wave dataset,
the NAS-style scoping (on-demand lanes, Architect default) is not lost, the
public surfaces carry no private paths/hosts/ids, and the historical campaigns
stay exactly where they were.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WAVE_DIR = ROOT / "qwen4-inkling-wave-20261205"
WAVE_DATA = WAVE_DIR / "data.json"
WAVE_PAGE = WAVE_DIR / "index.html"
GALLERY = ROOT / "data" / "gallery-v2.json"
RECIPES = ROOT / "data" / "model-recipes-v1.json"
INDEX = ROOT / "index.html"
README = ROOT / "README.md"
NAV = ROOT / "shared" / "nav.js"
WAVE_ID = "qwen4-inkling-wave-20261205"


def _data():
    return json.loads(WAVE_DATA.read_text(encoding="utf-8"))


def _gallery():
    return json.loads(GALLERY.read_text(encoding="utf-8"))


def test_wave_data_keeps_the_measured_qwen4_recipe_and_gates():
    d = _data()
    assert d["schema"] == "fjson-gallery-campaign/v1"
    assert d["id"] == WAVE_ID and d["published_at"] == "2026-12-05"
    q = d["qwen4"]
    assert (q["battery"]["passed"], q["battery"]["total"]) == (13, 13)
    assert q["load_gate_ready_seconds"] == 104 and q["vram_gib"] == 26.31
    assert q["needle"]["tokens"] == 121249 and q["needle"]["passed"] == 5
    assert q["vision"] == "PASS"
    r = q["recipe"]
    assert (r["context_tokens"], r["batch"], r["ubatch"], r["reasoning_budget"]) == (131072, 2048, 512, 4096)
    assert (r["spec_type"], r["spec_draft_n_max"], r["flash_attn"]) == ("draft-mtp", 2, "on")
    assert "mmap/lazy" in r["engram_table"]
    assert q["architecture"] == "qwen4exp" and q["gguf_shards"] == 2 and q["vision_projector"] is True
    assert q["weighted_decode_tps"] == 63.48 and q["battery_seconds"] == 60.8 and q["generated_tokens"] == 2291


def test_architect_comparison_is_published_as_indicative_not_equal_runtime():
    c = _data()["qwen4"]["comparison"]
    assert (c["passed"], c["total"], c["failed_case"]) == (12, 13, "doc_qa_report")
    assert (c["seconds"], c["generated_tokens"], c["weighted_decode_tps"]) == (159, 8748, 76.51)
    assert "orientativa" in c["note"], "cross-lane speed must stay labelled indicative"


def test_rejected_reasoning_off_recipe_stays_rejected():
    r = _data()["qwen4"]["rejected_recipe"]
    assert (r["passed"], r["total"], r["failed_case"]) == (12, 13, "summary_25w")
    assert r["observed_words"] == 27 and r["max_words"] == 25 and r["selected"] is False


def test_sweep_and_family_numbers_match_the_measured_wave():
    d = _data()["qwen4"]
    s = d["sweep"]
    assert (s["arms"], s["arms_passed"]) == (4, 4)
    assert s["budgets_tested"] == [1024, 2048, 4096]
    assert "~350" in s["budgets_note"]
    assert s["mtp_n3"]["acceptance"] == 0.55 and s["mtp_n3"]["decode_delta_pct"] == -7
    assert s["batch_4096"]["doc_qa_report_delta_pct"] == -12 and s["batch_4096"]["vram_delta_gib"] == 0.9
    fast = d["family"]["fast"]
    assert (fast["prefill_tps_before"], fast["prefill_tps_after"], fast["prefill_delta_pct"]) == (390.55, 422.63, 8.21)
    assert (fast["total_seconds_before"], fast["total_seconds_after"], fast["total_delta_pct"]) == (315.27, 291.47, -7.55)
    assert (fast["vram_gib_before"], fast["vram_gib_after"]) == (29.79, 30.71)
    assert fast["measured_at_tokens"] == 121249
    pro = d["family"]["pro"]
    assert (pro["context_tokens"], pro["needle_tokens"]) == (262144, 198721)
    assert (pro["needle_passed"], pro["needle_total"]) == (5, 5)
    assert (pro["prefill_tps"], pro["decode_tps"], pro["seconds"], pro["vram_gib"]) == (358.21, 44.19, 559.44, 36.59)


def test_code_task_results_and_the_contaminated_grader_stay_explicit():
    c = _data()["code_tasks"]
    assert c["suite"] == "spec-wins"
    rows = {(r["lane"], r["task"]): r for r in c["runs"]}
    assert rows[("base", "t1")]["hidden"] == "7/7" and rows[("base", "t1")]["public"] == "10/10"
    assert rows[("base", "t1")]["rounds"] == 1 and rows[("base", "t1")]["seconds"] == 505
    assert rows[("base", "t2")]["transition"] == "4/8 to 8/8" and rows[("base", "t2")]["rounds"] == 2
    assert rows[("fast", "t1")]["hidden"] == "7/7" and rows[("fast", "t1")]["public"] == "8/8"
    assert rows[("fast", "t2")]["raw"] == "4/8"
    assert "grader contaminado" in rows[("fast", "t2")]["cause"]
    assert "grader upstream byte-exacto" in rows[("fast", "t2")]["recheck"]
    assert c["controls"] == [8, 4, 4]
    assert "no pass@1 autónomo" in c["note"]


def test_star_forge_artifact_keeps_its_qa_and_caveat():
    s = _data()["star_forge"]
    assert s["artifact_bytes"] == 32433 and s["particles"] == 150000
    assert s["authoritative_qa"] == "PASS in both rounds" and s["manifest"] == "valid"
    assert s["rounds"]["round1"]["turns"] == 54 and s["rounds"]["round1"]["tool_calls"] == 54
    assert s["rounds"]["round1"]["errors"] == 1 and s["rounds"]["round1"]["loop_guards"] == 0
    assert s["rounds"]["round1"]["self_qas"] == 11
    assert s["rounds"]["round1"]["prompt_tokens"] == 163496
    assert s["rounds"]["round1"]["prompt_tps"] == 517.75
    assert s["rounds"]["round1"]["generated_tokens"] == 93658
    assert s["rounds"]["round1"]["generated_tps"] == 49.99
    assert s["rounds"]["round2_relay_seconds"] == 676
    f = s["functional_qa"]
    assert f["hud_stats_flags_stars_lit"] == [
        {"stars": 3, "seconds": 4},
        {"stars": 7, "seconds": 8},
        {"stars": 13, "seconds": 65},
    ]
    assert f["gl_draws_per_frame"].startswith("900/900")
    assert f["mobile"] == "390x844 sin solape" and f["console_errors"] == 0
    assert "rasterizador software" in s["fps_caveat"] and s["human_qa"] == "pendiente"


def test_inkling_dspark_metrics_and_lifecycle_canary():
    k = _data()["inkling"]
    assert k["spec"] == "DSpark" and k["drafter_quant"] == "Q8_0" and k["spec_draft_n_max"] == 2
    assert (k["battery"]["passed"], k["battery"]["total"], k["battery"]["arms"]) == (13, 13, 2)
    assert (k["decode_tps_before"], k["decode_tps_after"], k["decode_delta_pct"]) == (29.5, 37.3, 26.5)
    assert k["gen_code_delta_pct"] == 43 and k["acceptance"] == 0.73
    assert [p["tps"] for p in k["depth_sweep"]] == [44.5, 45.9, 46.3, 43.3, 45.2]
    assert [p["n"] for p in k["depth_sweep"]] == [2, 3, 4, 5, 6]
    assert "Una muestra por punto" in k["depth_sweep_note"]
    n = k["needle"]
    assert (n["tokens"], n["passed"], n["total"], n["prefill_tps"], n["decode_tps_at_end"]) == (122427, 5, 5, 73, 21.7)
    life = k["lifecycle_canary"]
    assert (life["passed"], life["total"], life["alias_ready_seconds"]) == (16, 16, 77)
    assert life["battery"] == "13/13 a 37.49 tok/s"
    assert (k["smoke"]["passed"], k["smoke"]["total"], k["smoke"]["cold_start_seconds"]) == (2, 2, 70)


def test_scope_keeps_architect_default_and_exclusive_custody():
    d = _data()
    joined = " ".join(d["scope"])
    assert "Architect sigue siendo el default residente" in joined
    assert "custodia exclusiva" in joined and "el router se detiene" in joined
    assert _gallery()["latest"]["default"] == "architect-35b-q6"
    assert any("Ninguna lane reemplaza a Architect" in x for x in d["not_claimed"])
    assert any("rasterizador software" in x for x in d["not_claimed"])


def test_page_is_self_contained_and_renders_from_the_wave_dataset():
    src = WAVE_PAGE.read_text(encoding="utf-8")
    assert "fetch('data.json')" in src
    assert '<script src="../shared/nav.js" defer></script>' in src
    assert not re.findall(r'(?:src|href)="(?:https?:)?//', src), "the page must not load external resources"
    for field in ("q.weighted_decode_tps", "q.needle.tokens", "q.vram_gib", "k.depth_sweep",
                  "s.artifact_bytes", "c.runs", "d.scope", "d.not_claimed"):
        assert field in src, field
    css = src[src.index("<style>"):src.index("</style>")]
    assert "@media(max-width:620px)" in css and "table-scroll" in src


def test_gallery_index_readme_nav_and_latest_link_the_new_wave():
    g = _gallery()
    entry = next(e for e in g["evidence"] if e["id"] == WAVE_ID)
    assert entry["href"] == WAVE_ID + "/index.html" and entry["date"] == "2026-12-05"
    assert (ROOT / entry["href"]).is_file()
    assert g["updated"] >= "2026-12-05"
    latest = g["latest"]["qwen4_inkling"]
    d = _data()
    assert latest["page"] == WAVE_ID + "/index.html"
    assert latest["battery"] == "%d/%d" % (d["qwen4"]["battery"]["passed"], d["qwen4"]["battery"]["total"])
    assert latest["weighted_decode_tps"] == d["qwen4"]["weighted_decode_tps"]
    assert latest["load_gate_ready_seconds"] == d["qwen4"]["load_gate_ready_seconds"]
    assert latest["vram_gib"] == d["qwen4"]["vram_gib"]
    assert "121,249" in latest["needle"]
    assert "32,433" in latest["artifact"]
    assert WAVE_ID in INDEX.read_text(encoding="utf-8")
    assert "(%s/index.html)" % WAVE_ID in README.read_text(encoding="utf-8")
    assert WAVE_ID in NAV.read_text(encoding="utf-8")


def test_wave_is_not_a_ranked_model_or_a_recipe_entry():
    """A campaign is not a model or recipe; sourced lane recipes stay distinct."""
    g = _gallery()
    assert WAVE_ID not in {m["id"] for m in g["models"]}
    recipes = json.loads(RECIPES.read_text(encoding="utf-8"))
    assert WAVE_ID not in recipes["recipes"]
    for rid in ("qwen4-35b-a3b-ud-q4-k-xl", "inkling-2-mini-ud-q4-k-xl-dspark", "qwen4-35b-a3b-fast"):
        recipe = recipes["recipes"].get(rid)
        assert recipe and recipe["source_url"] and recipe["runtime"], rid
    assert recipes["recipes"]["qwen4-35b-a3b-fast"]["status"] == "CERTIFIED_ON_DEMAND_AGENT_FAST"  # current owner acceptance; dated wave unchanged


def test_public_hygiene_on_the_new_surfaces():
    surfaces = [WAVE_PAGE, WAVE_DATA, INDEX, README, NAV, GALLERY]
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
        re.compile(r"\b(?:ssh|scp)\s+-", re.IGNORECASE),
    ]
    offenders = []
    for surface in surfaces:
        text = surface.read_text(encoding="utf-8")
        for pat in forbidden:
            for m in pat.finditer(text):
                offenders.append((surface.name, m.group(0)))
    assert not offenders, "private or internal token leaked: %r" % (offenders,)


def test_historical_campaigns_are_still_present():
    for rel in (
        "flash-next-execution-20261124/index.html",
        "flash-next-expert-cache-20260912/index.html",
        "qwen38-intake-20260815/index.html",
        "production-certification-20260729/index.html",
        "data/flash-next-ec64-sustained-20261124.json",
        "data/model-recipes-v1.json",
    ):
        assert (ROOT / rel).is_file(), rel
    g = _gallery()
    ids = {e["id"] for e in g["evidence"]}
    assert {"flash-next-execution-20261124", "qwen38-intake-20260815"} <= ids
