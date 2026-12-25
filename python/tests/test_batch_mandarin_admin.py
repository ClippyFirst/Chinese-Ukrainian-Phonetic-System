from __future__ import annotations

import importlib.util
import json
import zipfile
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts/batch_mandarin_admin.py"
SPEC = importlib.util.spec_from_file_location("batch_admin_runner", SCRIPT)
RUNNER = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(RUNNER)


def make_archive(path: Path) -> None:
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("admin/places.csv", "id,name,alt_name\n1,北京,北京市\n2,上海,上海市\n")
        archive.writestr("metadata/places.json", json.dumps({"features": [{"properties": {"name": "廣州市"}}]}, ensure_ascii=False))
        archive.writestr("misc/opaque.bin", b"not a supported text format")


def test_extract_and_scan_han_fields(tmp_path: Path) -> None:
    archive = tmp_path / "admin.zip"
    make_archive(archive)
    extracted = tmp_path / "extracted"
    extracted.mkdir()
    RUNNER.extract_safely(archive, extracted)
    errors: list[dict] = []
    skipped: list[dict] = []
    rows = list(RUNNER.source_rows(extracted, errors, skipped))
    assert len(rows) == 5
    assert {row[3] for row in rows} >= {"北京", "北京市", "上海", "上海市", "廣州市"}
    assert not errors
    assert any(item["file"] == "misc/opaque.bin" for item in skipped)


def test_process_archive_writes_provenance_and_manifest(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    archive = tmp_path / "full_admin_final_2022-compressed.zip"
    output = tmp_path / "out"
    make_archive(archive)
    monkeypatch.setattr(RUNNER, "transcribe", lambda value: {"pinyin": value, "ipa": "test", "ukrainian_kirnosova": "test", "ukrainian_kirnosova_tsisar": "test", "ukrainian_nanu": "test", "issues": [], "tokens": []})
    manifest = RUNNER.process_archive(archive, output)
    assert manifest["records"] == 5
    assert len(manifest["sha256"]) == 64
    assert manifest["errors"] == []
    assert manifest["skipped_files"]
    assert manifest["complete"] is False
    stem = "mandarin"
    rows = [json.loads(line) for line in (output / f"{stem}_transcribed.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 5
    assert all(row["archive_sha256"] == manifest["sha256"] for row in rows)
    assert all(row["source_file"] for row in rows)


def test_rejects_zip_path_traversal(tmp_path: Path) -> None:
    archive = tmp_path / "unsafe.zip"
    with zipfile.ZipFile(archive, "w") as handle:
        handle.writestr("../outside.txt", "unsafe")
    destination = tmp_path / "extract"
    destination.mkdir()
    with pytest.raises(ValueError, match="Unsafe ZIP path"):
        RUNNER.extract_safely(archive, destination)

def test_shapefile_and_xlsx_attributes(tmp_path: Path) -> None:
    shapefile = pytest.importorskip("shapefile")
    openpyxl = pytest.importorskip("openpyxl")
    shape_base = tmp_path / "admin_places"
    writer = shapefile.Writer(str(shape_base), encoding="utf-8")
    writer.field("name", "C", size=80)
    writer.point(0, 0)
    writer.record("深圳")
    writer.close()

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.append(["id", "name"])
    sheet.append([1, "南京"])
    workbook.save(tmp_path / "places.xlsx")

    errors: list[dict] = []
    skipped: list[dict] = []
    rows = list(RUNNER.source_rows(tmp_path, errors, skipped))
    assert {(row[2], row[3]) for row in rows} >= {("name", "深圳"), ("name", "南京")}
    assert not errors
