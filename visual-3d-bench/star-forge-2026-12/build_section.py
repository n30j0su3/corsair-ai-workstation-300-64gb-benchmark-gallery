#!/usr/bin/env python3
"""Render the certified-lane STAR FORGE section of visual-3d-bench/index.html from SOURCE-SHEET.json.

Fail-closed: every sheet row is validated against the published artifact (bytes and sha256, byte-identical to the
hash recorded on the model host) before the page is touched. Dry run by default (prints the section, writes
nothing); `--write` replaces ONLY the block between the two markers, so the July 2026 page stays byte-identical.

Usage: python3 build_section.py [--write]
"""
import argparse
import hashlib
import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE.parent / "index.html"
DELIVERABLES = HERE.parent / "deliverables"
START = "<!-- star-forge-certified:start -->"
END = "<!-- star-forge-certified:end -->"
FOOTER_ANCHOR = '  <div class="footer" data-en="FreakingJSON · Historical visual artifact collection · 2026-07-08">'
RELATED = (
    ("../qwen4-35b-a3b-real-work-20261209/", "Sesión de trabajo real de Qwen4 (2026-12-09)", "Qwen4 real-work session (2026-12-09)"),
    ("../qwen4-native-context-20261210/", "Contexto nativo de Qwen4 (2026-12-10)", "Qwen4 native context (2026-12-10)"),
    ("../qwen4-inkling-wave-20261205/", "Ola Qwen4 + Inkling (2026-12-05)", "Qwen4 + Inkling wave (2026-12-05)"),
)


def die(msg):
    print("REFUSED: %s" % msg, file=sys.stderr)
    raise SystemExit(3)


def validate(sheet):
    if sheet.get("schema") != "fjson/star-forge-certified-sheet/v1":
        die("sheet schema")
    lanes = sheet.get("lanes") or []
    if not lanes:
        die("no lanes")
    seen = set()
    for row in lanes:
        a = row["artifact"]
        if row["id"] in seen:
            die("duplicate lane %s" % row["id"])
        seen.add(row["id"])
        if not str(row["status"]).startswith("CERTIFIED"):
            die("%s is not certified" % row["id"])
        if a["original_sha256"] != a["published_sha256"] or a["sanitization"] != []:
            die("%s must be published byte-identical; declare a sanitized copy explicitly instead" % row["id"])
        path = (HERE.parent / a["file"]).resolve()
        if not path.is_relative_to(DELIVERABLES.resolve()) or not path.is_file():
            die("artifact missing under deliverables: %s" % a["file"])
        data = path.read_bytes()
        if len(data) != a["bytes"] or hashlib.sha256(data).hexdigest() != a["published_sha256"]:
            die("artifact bytes/sha differ from the sheet: %s" % a["file"])
        qa = row["qa"]
        if qa.get("human_qa") not in ("PENDING_N30", "APPROVED_N30"):
            die("unrecognized human QA status for %s" % row["id"])
        if qa["human_qa"] == "APPROVED_N30":
            approval = qa.get("human_approval") or {}
            record_path = (HERE / approval.get("record", "")).resolve()
            if record_path.parent != HERE.resolve() or not record_path.is_file():
                die("human approval record missing under source-sheet directory")
            record = json.loads(record_path.read_text(encoding="utf-8"))
            matches = [r for r in record.get("artifacts", []) if r.get("lane") == row["id"]]
            if (record.get("schema") != "fjson/artifact-human-approval/v1" or record.get("authority") != "Jeisson Rojas"
                    or len(matches) != 1 or matches[0].get("human_qa") != "APPROVED_N30"
                    or matches[0].get("bytes") != len(data)
                    or approval.get("artifact_sha256") != a["published_sha256"]
                    or matches[0].get("artifact_sha256") != a["published_sha256"]):
                die("human approval does not bind the exact artifact for %s" % row["id"])
        text = data.decode("utf-8")
        for needle in ("http://", "https://"):
            if ("src=\"" + needle) in text or ('href="' + needle) in text or ("src='" + needle) in text or ("href='" + needle) in text:
                die("external reference in %s" % a["file"])
        for token in ("/home/", "127.0.0.1", "192.168.", "jeik", "Hermes-Stuff", "miniv-router"):
            if token in text:
                die("private token %r in %s" % (token, a["file"]))
    for href, _es, _en in RELATED:
        if not (HERE.parent / href).resolve().is_dir():
            die("related wave directory missing: %s" % href)
    return lanes


CARD_META_ES = "Una baldosa por lane certificada · pesos, contexto, runtime y QA técnica en cada baldosa"
CARD_META_EN = "One tile per certified lane · weights, context, runtime and technical QA on each tile"


def render(sheet, lanes):
    n = len(lanes)
    total_k = sum(round(len((HERE.parent / r["artifact"]["file"]).read_text(encoding="utf-8")) / 1000) for r in lanes)
    approved = sum(r["qa"]["human_qa"] == "APPROVED_N30" for r in lanes)
    es_banner = ("<strong>Artefactos de lanes certificadas:</strong> %d/%d escenas STAR FORGE 3D escritas por el propio modelo local a "
                 "través del agente de código Pi, con QA técnica PASS (0 errores de consola, 0 errores GLSL, 0 excepciones, "
                 "todos los self-checks en paso). <strong>QA humana aprobada por Jeisson Rojas: %d/%d</strong>. "
                 "Cada baldosa indica su estado; los artefactos anteriores conservan su QA humana pendiente." % (n, n, approved, n))
    en_banner = ("<strong>Certified-lane artifacts:</strong> %d/%d STAR FORGE 3D scenes written by the local model itself through the Pi "
                 "coding agent, with technical QA PASS (0 console errors, 0 GLSL errors, 0 exceptions, every self-check passed). "
                 "<strong>Human QA approved by Jeisson Rojas: %d/%d</strong>. "
                 "Each tile states its status; earlier artifacts retain their pending human QA." % (n, n, approved, n))
    out = [START,
           '  <div class="subtitle" id="star-forge-certified" data-en="🛠️ STAR FORGE · certified lanes (2026-12)">'
           '🛠️ STAR FORGE · lanes certificadas (2026-12)</div>',
           '  <div class="banner" data-en="%s">%s</div>' % (html.escape(en_banner, quote=True), es_banner)]
    # six stats, like the historical summary, so the row keeps the page's own rhythm
    out.append('  <div class="summary"><div class="stat"><div class="val">%d</div><div class="label" data-en="Lanes">Lanes</div></div>'
               '<div class="stat"><div class="val">%d</div><div class="label" data-en="Artifacts">Artefactos</div></div>'
               '<div class="stat"><div class="val">%d/%d</div><div class="label" data-en="Technical QA">QA técnica</div></div>'
               '<div class="stat"><div class="val">0</div><div class="label" data-en="Console errors">Errores de consola</div></div>'
               '<div class="stat"><div class="val">0</div><div class="label" data-en="External refs">Refs externas</div></div>'
               '<div class="stat"><div class="val">%d/%d</div><div class="label" data-en="Human QA">QA humana</div></div></div>'
               % (n, n, n, n, approved, n))
    out.append('  <div class="links">%s</div>' % "".join(
        '<a class="button" href="%s" data-en="%s">%s</a>' % (href, en, es) for href, es, en in RELATED))
    # one card for the whole section and one tile per certified lane: the page's own card/tile language, no empty tile slots
    out += ['  <section class="model-card">',
            '    <div class="model-header">',
            '      <div><div class="model-name" data-en="Qwen4-35B-A3B · STAR FORGE">Qwen4-35B-A3B · STAR FORGE</div>'
            '<div class="prompt-meta" data-en="%s">%s</div></div>' % (CARD_META_EN, CARD_META_ES),
            '      <div class="model-stats"><div class="stat"><div class="val">%d/%d</div><div class="label" data-en="complete">completos</div></div>'
            '<div class="stat"><div class="val">%dK</div><div class="label" data-en="chars">caracteres</div></div></div>' % (n, n, total_k),
            '    </div>',
            '    <div class="prompt-grid">']
    for row in lanes:
        a, qa = row["artifact"], row["qa"]
        path = HERE.parent / a["file"]
        k = round(len(path.read_text(encoding="utf-8")) / 1000)
        day = row["certified_utc"][:10]
        facts = "%s · ctx %d · %s · %s" % (row["weights"], row["context"], row["runtime"], day)
        out += ['      <a class="prompt-tile complete" href="%s" target="_blank" rel="noopener">' % a["file"],
                '        <div class="prompt-name" data-en="%s">%s</div>' % (row["tile_en"], row["tile_es"]),
                '        <span class="prompt-quality q-complete" data-en="COMPLETE">COMPLETO</span>',
                '        <div class="prompt-meta" data-en="CERTIFIED · Technical QA PASS · %d iterations">CERTIFICADA · QA técnica PASS · %d iteraciones</div>'
                % (qa["iterations"], qa["iterations"]),
                '        <div class="prompt-meta" data-en="%s">%s</div>' % (
                    "Human QA approved by Jeisson Rojas" if qa["human_qa"] == "APPROVED_N30" else "Human QA pending",
                    "QA humana aprobada por Jeisson Rojas" if qa["human_qa"] == "APPROVED_N30" else "QA humana pendiente"),
                '        <div class="prompt-meta" data-en="%s">%s</div>' % (facts, facts),
                '        <div class="prompt-meta" data-en="%dK chars">%dK caracteres</div>' % (k, k),
                '        <div class="prompt-meta sha">sha256 %s…</div>' % a["published_sha256"][:12],
                '      </a>']
    out += ['    </div>',
            '  </section>',
            END]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    sheet = json.loads((HERE / "SOURCE-SHEET.json").read_text(encoding="utf-8"))
    lanes = validate(sheet)
    section = render(sheet, lanes)
    page = PAGE.read_text(encoding="utf-8")
    if START in page or END in page:
        if page.count(START) != 1 or page.count(END) != 1 or page.index(START) > page.index(END):
            die("existing markers are not a single well-formed block")
        head, rest = page.split(START, 1)
        old_tail = rest.split(END, 1)[1].lstrip("\n")  # the section owns exactly one newline after its end marker
        new = head + section + old_tail
        after = new.split(END, 1)[1]
        if new.split(START, 1)[0] != head or not after.startswith("\n") or after[1:] != old_tail or old_tail != FOOTER_ANCHOR + page.split(FOOTER_ANCHOR, 1)[1]:
            die("the historical head or tail of the page changed")
    else:
        if page.count(FOOTER_ANCHOR) != 1:
            die("footer anchor is not unique")
        head, rest = page.split(FOOTER_ANCHOR, 1)
        new = head + section + FOOTER_ANCHOR + rest
        after = new.split(END, 1)[1]
        if new.split(START, 1)[0] != head or not after.startswith("\n") or after[1:] != FOOTER_ANCHOR + rest:
            die("the historical head or tail of the page changed")
    if not a.write:
        print("dry run OK: %d lanes, %d section chars; page untouched (%d bytes)" % (len(lanes), len(section), len(page)))
        print(section[:900])
        return 0
    PAGE.write_text(new, encoding="utf-8")
    print("written: %d lanes, %d section chars, page %d -> %d bytes" % (len(lanes), len(section), len(page), len(new)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
