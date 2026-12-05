"""Bilingual (ES/EN) and mobile-card contracts for the historical nav-bar pages.

These pages were originally English-only; the public gallery owner asked for a
faithful Spanish layer without touching desktop layout, CSS, colours or numbers.
The shared shell (shared/nav.js) applies ``data-en`` at runtime: the element's
own HTML is the Spanish view, the attribute carries the exact original English.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PAGES = {
    "best-real-bench/index.html": {
        "min_data_en": 30,
        "en_anchors": [
            'data-en="MiniV Best-Real TurboQuant + MTP Validation"',
            'data-en="Winner signal"',
            'data-en="Aggregate results"',
            'data-en="Tasks passed"',
            'data-en="This validation uses the already-proven MiniV path: TurboQuant &lt;code&gt;turbo4/turbo3&lt;/code&gt;',
        ],
        "es_anchors": [
            ">Validación MiniV Best-Real TurboQuant + MTP</h1>",
            ">Señal del ganador</h2>",
            ">Resultados agregados</h2>",
            ">Tareas superadas</span>",
            ">3 tareas cortas/medias</td>",
        ],
        "raw_english_gone": [
            ">Winner signal<",
            ">Aggregate results<",
            ">Per-task results<",
            ">Tasks passed<",
        ],
        "headers": [
            '<th data-en="Model">Modelo</th>',
            '<th data-en="Elapsed">Tiempo</th>',
        ],
        "card_hook": True,
    },
    "dflash-bench/index.html": {
        "min_data_en": 35,
        "en_anchors": [
            'data-en="DFlash Pilot Benchmark"',
            'data-en="Decision"',
            'data-en="Do not promote DFlash on MiniV yet."',
            'data-en="Methodology guardrails"',
            'data-en="Per-case metrics"',
        ],
        "es_anchors": [
            ">Benchmark piloto de DFlash</h1>",
            ">Métricas por caso</h2>",
            ">Barreras metodológicas</h2>",
            ">No promover DFlash en MiniV todavía.</p>",
        ],
        "raw_english_gone": [
            ">DFlash Pilot Benchmark<",
            ">Per-case metrics<",
            ">Methodology guardrails<",
            ">Do not promote DFlash on MiniV yet.<",
        ],
        "headers": [
            '<th data-en="Mode">Modo</th>',
            '<th data-en="Draft accept %">Aceptación borrador %</th>',
            '<th data-en="Load sec">Carga s</th>',
        ],
        "card_hook": True,
    },
    "dflash-bench/turboquant-followup/index.html": {
        "min_data_en": 25,
        "en_anchors": [
            'data-en="MiniV TurboQuant + DFlash Follow-up"',
            'data-en="Scope"',
            'data-en="Conclusion"',
            'data-en="Per-case metrics"',
        ],
        "es_anchors": [
            ">Seguimiento MiniV TurboQuant + DFlash</h1>",
            ">Métricas por caso</h2>",
            ">Conclusión</h2>",
            ">acept./gen.</span>",
        ],
        "raw_english_gone": [
            ">Per-case metrics<",
            ">Conclusion<",
            ">Case<",
            ">Acceptance<",
        ],
        "headers": [
            '<th data-en="Case">Caso</th>',
            '<th data-en="Acceptance">Aceptación</th>',
        ],
        "card_hook": True,
    },
    "context-ladder-20260710/index.html": {
        "min_data_en": 100,
        "en_anchors": [
            'data-en="MINIV · 120K CONTEXT RETRIEVAL LADDER"',
            'data-en="What was measured"',
            'data-en="All public rows"',
            'data-en="Interpretation guardrails"',
            'data-en="Exact marker recovered in visible answer."',
        ],
        "es_anchors": [
            ">MINIV · ESCALERA DE RECUPERACIÓN DE CONTEXTO DE 120K</h1>",
            ">Qué se midió</h2>",
            ">Todas las filas públicas</h2>",
            ">Marcador exacto recuperado en la respuesta visible.</td>",
        ],
        "raw_english_gone": [
            ">What was measured<",
            ">All public rows<",
            ">Interpretation guardrails<",
            ">Exact marker recovered in visible answer.<",
        ],
        "headers": [
            '<th data-en="Declared ctx">Ctx declarado</th>',
            '<th data-en="Max visible PASS input">Entrada máxima con PASS visible</th>',
            '<th data-en="Outcome">Resultado</th>',
        ],
        "card_hook": False,
    },
    "visual-3d-bench/index.html": {
        "min_data_en": 110,
        "en_anchors": [
            'data-en="🎮 MiniV Visual 3D Benchmark Gallery"',
            'data-en="COMPLETE"',
            'data-en="Models"',
            'data-en="Total chars"',
            'data-en="Open secondary artifact collection"',
        ],
        "es_anchors": [
            ">🎮 Galería de benchmarks Visual 3D de MiniV</h1>",
            ">COMPLETO</span>",
            ">Modelos</div>",
            ">Caracteres totales</div>",
        ],
        "raw_english_gone": [
            ">Models<",
            ">Total chars<",
            ">COMPLETE</span>",
            ">Historical visual artifact collection<",
        ],
        "headers": [],
        "card_hook": False,
    },
    "visual-3d-bench/secondary-artifacts/index.html": {
        "min_data_en": 40,
        "en_anchors": [
            'data-en="FreakingJSON Visual 3D Artifact Collection · Corsair AI Workstation 300"',
            'data-en="COMPLETE"',
            'data-en="← Back to direct benchmark"',
        ],
        "es_anchors": [
            ">Colección de artefactos Visual 3D de FreakingJSON · Corsair AI Workstation 300</h1>",
            ">COMPLETO</span>",
            ">← Volver al benchmark directo</a>",
        ],
        "raw_english_gone": [
            ">COMPLETE</span>",
            ">← Back to direct benchmark<",
        ],
        "headers": [],
        "card_hook": False,
    },
}


def _read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def test_all_historical_pages_are_bilingual_and_keep_original_english():
    for rel, spec in PAGES.items():
        html = _read(rel)
        assert "shared/nav.js" in html, rel
        n = len(re.findall(r'\sdata-en="[^"]*"', html))
        assert n >= spec["min_data_en"], (rel, n)
        assert "data-en=\"\"" not in html, rel
        # A data-en attribute placed after the tag's closing '>' would leak as
        # visible text; none of these pages may carry that malformed form.
        assert not re.search(r">\s*data-en=\"", html), rel
        for anchor in spec["en_anchors"]:
            assert anchor in html, (rel, anchor)
        for anchor in spec["es_anchors"]:
            assert anchor in html, (rel, anchor)
        for raw in spec["raw_english_gone"]:
            assert raw not in html, (rel, raw)
        for pair in spec["headers"]:
            assert pair in html, (rel, pair)


def test_original_english_sentences_survive_only_inside_data_en_attributes():
    pairs = [
        ("best-real-bench/index.html", "This validation uses the already-proven MiniV path: TurboQuant", 1),
        ("best-real-bench/index.html", "Best production path remains TurboQuant + MTP.", 1),
        ("dflash-bench/index.html", "DFlash activated and accepted draft tokens, but the isolated Vulkan DFlash build", 1),
        ("dflash-bench/index.html", "No combined TPS metric is used: load, prefill, decode, wall decode, and draft acceptance are separate.", 1),
        ("dflash-bench/turboquant-followup/index.html", "The combined TurboQuant+DFlash binary runs, but DFlash is not viable for this 27B target/drafter pair.", 1),
        ("context-ladder-20260710/index.html", "Each row hides a deterministic marker in the middle of a long synthetic document.", 1),
        ("context-ladder-20260710/index.html", "Server/proxy read failure at this request class.", 1),
    ]
    for rel, phrase, expected in pairs:
        html = _read(rel)
        # The phrase is preserved in the data-en attribute (HTML-escaped), never
        # as raw element content in the Spanish layer.
        assert html.count(phrase) == expected, (rel, phrase, html.count(phrase))
        assert ">" + phrase not in html, (rel, phrase)


def test_ladder_outcome_cells_are_translated_for_every_row():
    html = _read("context-ladder-20260710/index.html")
    counts = {
        "Exact marker recovered in visible answer.": 82,
        "Marker recovered only in internal reasoning, not visible answer.": 1,
        "Returned placeholder instead of the exact marker.": 2,
        "Server/proxy read failure at this request class.": 1,
    }
    total = 0
    for phrase, expected in counts.items():
        n = html.count('data-en="' + phrase + '"')
        assert n == expected, (phrase, n)
        total += n
    assert total == 86  # 86 public request rows
    for phrase in counts:
        assert ">" + phrase + "<" not in html, phrase


def test_mobile_card_label_hook_present_on_small_table_pages():
    for rel, spec in PAGES.items():
        html = _read(rel)
        if spec["card_hook"]:
            assert "window.setLanguage=function(lang)" in html, rel
            assert "data-label" in html, rel


def test_no_english_sentences_leak_into_the_spanish_layer():
    """Strip data-en attributes, scripts, styles and titles: what remains is the
    Spanish document (plus numbers, identifiers and proper names) and must not
    contain English function-word pairs."""
    bigrams = [" the ", " and ", " of the ", " with ", " from ", " for the ", " are ", " is not ", " does not ", " this "]
    for rel in PAGES:
        html = _read(rel)
        html = re.sub(r'\sdata-en="[^"]*"', "", html)
        html = re.sub(r"<script\b.*?</script>", "", html, flags=re.S)
        html = re.sub(r"<style\b.*?</style>", "", html, flags=re.S)
        html = re.sub(r"<title>.*?</title>", "", html, flags=re.S)
        lowered = " " + re.sub(r"\s+", " ", html).lower() + " "
        for token in bigrams:
            assert token not in lowered, (rel, token)


def test_evidence_numbers_and_identifiers_are_untouched():
    checks = {
        "best-real-bench/index.html": ["76.3", "49.4", "91.9%", "69.6", "architect-35b-q6"],
        "dflash-bench/index.html": ["8.34 tok/s", "51.07 tok/s", "-34.0%", "SPEED_VALID_EMPTY_CONTENT", "llama.cpp e8f1015"],
        "dflash-bench/turboquant-followup/index.html": ["0 / 2982", "9.347 tok/s", "8c2b1b3f8", "n_max=2/4/8/12"],
        "context-ladder-20260710/index.html": ["117,814", "117,818", "86", "ornith-35b-q6-100k"],
        "visual-3d-bench/index.html": ["49/49", "sha256 d0e13621f286", "manifest.json"],
        "visual-3d-bench/secondary-artifacts/index.html": ["15", "sha256 9bc9b564d242", "376K"],
    }
    for rel, tokens in checks.items():
        html = _read(rel)
        for token in tokens:
            assert token in html, (rel, token)
