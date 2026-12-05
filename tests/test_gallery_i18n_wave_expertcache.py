"""Bilingual contracts for the Qwen4+Inkling wave page and the Flash-Next
Expert Cache page.

The shared nav applies `data-en` at runtime; the wave page additionally keeps a
page-local ES->EN map for prose that its own script renders from data.json.
These tests pin the Spanish source strings (they must stay byte-identical), the
coverage of every audited Spanish prose string, and the map key/value parity.
"""
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WAVE = ROOT / "qwen4-inkling-wave-20261205" / "index.html"
EXPERT = ROOT / "flash-next-expert-cache-20260912" / "index.html"

# Exact Spanish anchors: the ES render must keep every one of these untouched.
WAVE_ES_ANCHORS = [
    "Dos modelos medidos con la misma batería de 13 casos en la Corsair AI Workstation 300",
    "Qwen4 e Inkling se ejecutan bajo demanda y con custodia exclusiva",
    "Carga real, batería completa, aguja larga.",
    "El barrido no encontró un brazo que mejorara la calidad",
    "La variante Fast sube el batch y reduce el tiempo total",
    "Tareas pequeñas de código con checks ocultos",
    "partículas en GPU, escrita por la variante ",
    "La batería de 13 casos pasó en ambos brazos.",
    "Lo que esta ola no afirma.",
    "Batería, aguja, visión, barrido, variantes y artefacto ejecutable.",
    "La velocidad entre lanes no es comparable: los runtimes son distintos.",
    "QA humana del artefacto 3D y cualquier promoción de default.",
    "Barrido de profundidad · tok/s · ",
    "Sin fps de GPU:",
]

EXPERT_ES_ANCHORS = [
    "MoE Expert Cache transformó una lane de 76.1 GiB",
    "La aceleración se midió en repeticiones fresh‑load con exactitud de contenido 3/3 por escalón.",
    "Mejor escalón medido frente al baseline de 1.57 tok/s.",
    "Decode: la escalera completa.",
    "Los escalones combinan crecimiento de contexto y capacidad de caché.",
    "Prefill: ingestión por separado.",
    "Las decisiones operativas siguen una jerarquía: medición reproducible, utilidad observable y límites publicados.",
    "Throughput fechado, exactitud de contenido por escalón y estabilidad del gate de trece ejecuciones.",
    "Flash‑Next está disponible bajo demanda hasta 64K.",
    "Explora los datos y el harness público.",
    "Fuente pública estructurada:",
    "Dirección de benchmark y evaluación: N30 · FreakingJSON.",
    "FreakingJSON · Evidencia local, claims gobernados",
    "Volver a la galería",
]

# Audited Spanish prose left in the EN render before this lane (criterion:
# >=12 chars, >=2 distinct Spanish function words, more ES than EN words).
WAVE_AUDITED_ES = [
    "Dos modelos medidos con la misma batería de 13 casos en la Corsair AI Workstation 300: un MoE de 35B activos con visión y una lane de chat con decodificación especulativa DSpark. Architect sigue siendo el default residente del router.",
    "Qwen4 e Inkling se ejecutan bajo demanda y con custodia exclusiva: el router se detiene mientras cualquiera de las dos lanes reside. No hay promoción de default en esta ola.",
    "GGUF UD-Q4_K_XL en dos shards con mmproj de visión, arquitectura",
    ", runtime llama.cpp mainline b12973 con binario oficial Vulkan. La puerta de carga real quedó lista en 104 s con 26.31 GiB de VRAM.",
    "La variante sin razonamiento obtuvo 12/13: falló",
    "con 27 palabras frente a un máximo de 25.",
    "Se conserva como resultado medido y se descarta para la lane.",
    "Runtimes distintos: la calidad es comparable; la velocidad es sólo orientativa.",
    "El barrido no encontró un brazo que mejorara la calidad: 4/4 brazos pasaron la batería completa. Lo que cambió fue el coste.",
    "1024, 2048 y 4096 dieron resultados idénticos: ningún caso pasa de ~350 tokens de razonamiento.",
    "Sólo mejora el prefijo largo. doc_qa_report -12%, +0.9 GiB de VRAM.",
    "La variante Fast sube el batch y reduce el tiempo total; la variante Pro abre 256K y paga en VRAM y velocidad. Ambas conservan la batería y la aguja.",
    "Tareas pequeñas de código con checks ocultos. Corridas supervisadas, no pass@1 autónomo.",
    "grader contaminado: un servidor viejo en un puerto ocupado respondía por el nuevo. Los mismos bytes dieron 8/8 con el grader upstream byte-exacto en un namespace sin red y un rootfs de sólo lectura.",
    "Escena WebGL2 de 150,000 partículas en GPU, escrita por la variante Fast con un runner supervisado. El artefacto publicado pesa 32,433 bytes; la QA autoritativa dio PASS en ambas rondas y el MANIFEST es válido.",
    "Medido con un rasterizador software: el fps no es una medida de GPU real. Controles verificados: órbita, rueda, teclas 1-4 y sliders aceptaron entradas reales. La QA humana sigue pendiente.",
    "Chat Q4_K_XL con decodificación especulativa DSpark: drafter Q8_0 y draft-dspark n-max 2. La batería de 13 casos pasó en ambos brazos.",
    "sin y con DSpark",
    "Barrido de profundidad · tok/s · Una muestra por punto.",
    "13/13 a 37.49 tok/s tras el alias en 77 s.",
    "Qwen4 e Inkling son lanes independientes bajo demanda con custodia exclusiva: el router se detiene mientras cualquiera de las dos reside.",
    "Architect sigue siendo el default residente del router de producción.",
    "La calidad es comparable entre lanes; la velocidad es sólo orientativa porque los runtimes difieren.",
    "Sin comparación de velocidad entre lanes: los runtimes difieren.",
    "Sin fps de GPU real para el artefacto 3D: la medición usó un rasterizador software.",
    "Sin resultado pass@1 autónomo en las tareas de código: las corridas fueron supervisadas.",
    "La velocidad entre lanes no es comparable: los runtimes son distintos.",
    "QA humana del artefacto 3D y cualquier promoción de default.",
]

SPANISH_WORDS = set(
    "de la el los que con para por una en y es son se su como más sin sobre "
    "entre desde hasta fue han ha este esta".split()
)
ENGLISH_WORDS = set(
    "the of and to in is are was were be been for with on that this these those "
    "from by as at or an it its not but than then there their has have had can "
    "could should would will may might must does do did into over under between "
    "within without across".split()
)


def _spanish(text):
    text = text.strip()
    if len(text) < 12:
        return False
    words = re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", text.lower())
    es = {w for w in words if w in SPANISH_WORDS}
    en = {w for w in words if w in ENGLISH_WORDS}
    return len(es) >= 2 and len(es) > len(en)


def _map_pairs(src):
    match = re.search(r"  var map = \{\n(.*?)\n  \};", src, re.S)
    assert match, "page-local ES->EN map not found"
    body = match.group(1)
    pattern = re.compile(
        r"(?:'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\")\s*:\s*"
        r"(?:'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\")"
    )
    pairs = []
    for m in pattern.finditer(body):
        key = m.group(1) if m.group(1) is not None else m.group(2)
        value = m.group(3) if m.group(3) is not None else m.group(4)
        pairs.append((key.replace("\\'", "'").replace('\\"', '"'),
                      value.replace("\\'", "'").replace('\\"', '"')))
    return pairs


class _TextCoverage(HTMLParser):
    """Collect visible text nodes with whether an ancestor carries data-en."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.nodes = []

    def handle_starttag(self, tag, attrs):
        covered = bool(self.stack and self.stack[-1][1]) or any(k == "data-en" for k, _ in attrs)
        self.stack.append((tag, covered))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        while self.stack:
            if self.stack.pop()[0] == tag:
                break

    def handle_data(self, data):
        if not self.stack or self.stack[-1][0] in ("script", "style"):
            return
        text = data.strip()
        if text:
            self.nodes.append((text, self.stack[-1][1], self.stack[-1][0]))


def test_wave_spanish_source_text_is_untouched():
    src = WAVE.read_text(encoding="utf-8")
    missing = [a for a in WAVE_ES_ANCHORS if a not in src]
    assert not missing, missing
    assert len(WAVE_ES_ANCHORS) >= 10


def test_expert_cache_spanish_source_text_is_untouched():
    src = EXPERT.read_text(encoding="utf-8")
    missing = [a for a in EXPERT_ES_ANCHORS if a not in src]
    assert not missing, missing
    assert len(EXPERT_ES_ANCHORS) >= 10


def test_wave_audited_spanish_prose_is_covered_by_the_page_map():
    src = WAVE.read_text(encoding="utf-8")
    keys = {k for k, _ in _map_pairs(src)}
    missing = [s for s in WAVE_AUDITED_ES if s not in keys]
    assert not missing, missing
    # Short visible labels that the prose heuristic cannot catch must also be covered.
    for label in ("Tabla Engram", "VISIÓN PASS", "aguja 5/5", "batería Qwen4",
                  "CICLO DE VIDA", "COSTE DE AUTORÍA", "canario 16/16",
                  "QA HUMANA pendiente", "ronda 1", "entradas reales, no simuladas"):
        assert label in keys, label


def test_wave_map_has_es_en_key_parity_and_no_spanish_left_on_the_en_side():
    pairs = _map_pairs(WAVE.read_text(encoding="utf-8"))
    assert len(pairs) >= 100, len(pairs)
    keys = [k for k, _ in pairs]
    assert len(keys) == len(set(keys)), "duplicate ES keys silently overwrite each other"
    assert all(k and v for k, v in pairs), "empty key or translation"
    leftovers = [k for k, v in pairs if _spanish(v)]
    assert not leftovers, leftovers


def test_expert_cache_visible_spanish_text_sits_under_data_en():
    src = EXPERT.read_text(encoding="utf-8")
    parser = _TextCoverage()
    parser.feed(src)
    uncovered = []
    for anchor in EXPERT_ES_ANCHORS:
        hits = [node for node in parser.nodes if anchor in node[0]]
        assert hits, "anchor not found among visible text nodes: %r" % anchor
        if not any(covered for _, covered, _ in hits):
            uncovered.append(anchor)
    assert not uncovered, uncovered
    # The strings called out by the EN audit carry their own data-en wrapper.
    assert '<span data-en="decode tokens/s">tokens/s de decode</span>' in src
    assert '<span data-en="3/3 per rung">3/3 por escalón</span>' in src
    assert '<span data-en="78–79% acceptance">78–79% aceptación</span>' in src


def test_wave_table_header_has_an_english_form():
    src = WAVE.read_text(encoding="utf-8")
    pairs = dict(_map_pairs(src))
    assert pairs.get("Tabla Engram") == "Engram table"
    # The renderer must stop skipping <th> text nodes, otherwise the map never applies.
    assert "closest('caption,pre,code')" in src
    assert "closest('th,caption,pre,code')" not in src
