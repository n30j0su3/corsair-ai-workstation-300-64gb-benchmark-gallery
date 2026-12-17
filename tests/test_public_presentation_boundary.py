"""Public presentation carries technical evidence, never operator review state."""
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'visual-3d-bench/star-forge-2026-12'


def test_public_artifact_sheet_is_technical_only():
    sheet=json.loads((DATA/'SOURCE-SHEET.json').read_text())
    assert sheet.get('publisher')=='N30j0su3/Freakingjson'
    forbidden={'human_'+'qa','human_'+'approval','internal_review','authority'}
    def visit(value):
        if isinstance(value,dict):
            assert not (set(value)&forbidden)
            for child in value.values(): visit(child)
        elif isinstance(value,list):
            for child in value: visit(child)
    visit(sheet)


def test_public_section_contains_no_operator_review_messages():
    page=(ROOT/'visual-3d-bench/index.html').read_text()
    section=page.split('<!-- star-forge-certified:start -->')[1].split('<!-- star-forge-certified:end -->')[0]
    assert not re.search(r'human\s+(?:qa|approval)|QA\s+humana|approved\s+by|aprobada?\s+por',section,re.I)
    assert 'Technical QA' in section and 'sha256' in section
    assert 'data-en="Renderer"' in section and 'WebGL' in section


def test_public_tree_does_not_ship_operator_approval_records():
    assert not list(DATA.glob('HUMAN-*'))
    for row in json.loads((DATA/'SOURCE-SHEET.json').read_text())['lanes']:
        path=ROOT/'visual-3d-bench'/row['artifact']['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==row['artifact']['original_sha256']


def test_builder_rejects_private_review_metadata_before_render():
    spec=importlib.util.spec_from_file_location('public_section_builder',DATA/'build_section.py')
    if spec is None or spec.loader is None: raise RuntimeError('missing builder module')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    sheet=json.loads((DATA/'SOURCE-SHEET.json').read_text())
    sheet['internal_review']={'reviewer':'Example Person','state':'pending'}
    with pytest.raises(SystemExit): mod.validate(sheet)


def test_all_public_measurement_exports_omit_operator_review_fields():
    forbidden={'human_'+'qa','human_'+'approval','telegram_ui_qa'}
    def visit(value):
        if isinstance(value,dict):
            assert not (set(value)&forbidden)
            for child in value.values():visit(child)
        elif isinstance(value,list):
            for child in value:visit(child)
    for directory in [ROOT/'data',ROOT/'qwen4-inkling-wave-20261205',ROOT/'qwen4-35b-a3b-real-work-20261209',ROOT/'qwen4-native-context-20261210']:
        for path in directory.glob('*.json'):visit(json.loads(path.read_text()))
