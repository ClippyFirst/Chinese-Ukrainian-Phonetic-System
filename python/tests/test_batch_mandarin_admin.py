from __future__ import annotations

import csv
import json
import zipfile
from pathlib import Path

import pytest

from zhua import batch_admin as RUNNER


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

    with (output / "mandarin_transcribed.csv").open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        assert reader.fieldnames == ["record_index","field","source_text","pinyin","ipa","ukrainian_kirnosova","ukrainian_kirnosova_tsisar","ukrainian_nanu"]
        csv_rows = list(reader)
    assert len(csv_rows) == 5
    assert set(csv_rows[0]) == set(["record_index","field","source_text","pinyin","ipa","ukrainian_kirnosova","ukrainian_kirnosova_tsisar","ukrainian_nanu"])
    assert "archive_sha256" not in csv_rows[0]
    assert "issues" not in csv_rows[0]
    assert rows[0]["archive_sha256"] == manifest["sha256"]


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


def test_exact_duplicate_texts_reuse_transcription_without_sharing_mutable_results(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace
    import zhua

    calls: list[str] = []

    def fake_convert(source: str):
        calls.append(source)
        payload = {
            "pinyin": "běi jīng",
            "ipa": "peɪ tɕiŋ",
            "kirnosova": "бей цзін",
            "kirnosova_tsisar": "бей цзін",
            "nanu": "бей цзін",
            "issues": [],
            "tokens": [{"source": source}],
            "detected_script": "simplified",
        }
        return SimpleNamespace(as_dict=lambda: payload)

    monkeypatch.setattr(zhua, "convert", fake_convert)
    RUNNER._transcribe_cached.cache_clear()
    first = RUNNER.transcribe("北京")
    second = RUNNER.transcribe("北京")

    assert calls == ["北京"]
    first["tokens"][0]["source"] = "mutated"
    assert second["tokens"][0]["source"] == "北京"
    info = RUNNER._transcribe_cached.cache_info()
    assert info.hits == 1
    assert info.misses == 1
    RUNNER._transcribe_cached.cache_clear()


def test_xml_sources_are_parsed_incrementally(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    xml_file = tmp_path / "places.osm"
    xml_file.write_text(
        '<osm><node id="1"><tag k="name" v="北京"/></node>'
        '<node id="2"><tag k="name" v="上海"/></node></osm>',
        encoding="utf-8",
    )
    monkeypatch.setattr(
        RUNNER.ElementTree,
        "fromstring",
        lambda *_args, **_kwargs: (_ for _ in ()).throw(AssertionError("full-tree parser used")),
    )

    errors: list[dict] = []
    skipped: list[dict] = []
    rows = list(RUNNER.source_rows(tmp_path, errors, skipped))

    assert {row[3] for row in rows} == {"北京", "上海"}
    assert not errors


def test_process_archive_streams_outputs_and_reports_cache_metrics(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    archive = tmp_path / "full_admin_final_2022-compressed.zip"
    output = tmp_path / "out"
    make_archive(archive)
    monkeypatch.setattr(
        RUNNER,
        "transcribe",
        lambda value: {
            "pinyin": value,
            "ipa": "test",
            "ukrainian_kirnosova": "test",
            "ukrainian_kirnosova_tsisar": "test",
            "ukrainian_nanu": "test",
            "issues": [],
            "tokens": [],
            "script_detected": "simplified",
        },
    )

    manifest = RUNNER.process_archive(archive, output)

    assert manifest["records"] == 5
    assert manifest["transcription_cache_misses"] == 0
    assert manifest["duplicate_transcriptions_reused"] == 0
    assert manifest["transcription_cache_max_entries"] == 8192
    assert (output / "mandarin_transcribed.csv").is_file()
    assert (output / "mandarin_transcribed.jsonl").is_file()
    rows = [
        json.loads(line)
        for line in (output / "mandarin_transcribed.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert len(rows) == 5


def test_main_prints_the_current_cache_metric_names(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    import sys

    monkeypatch.setattr(
        RUNNER,
        "process_archive",
        lambda *_args, **_kwargs: {
            "records": 3,
            "outputs": ["mandarin_transcribed.jsonl", "mandarin_transcribed.csv"],
            "transcription_cache_misses": 2,
            "duplicate_transcriptions_reused": 1,
            "errors": [],
            "skipped_files": [],
        },
    )
    monkeypatch.setattr(sys, "argv", ["batch_mandarin_admin.py"])
    RUNNER.main()
    output = capsys.readouterr().out
    assert "Transcription cache misses: 2" in output
    assert "Repeated transcriptions reused: 1" in output



def test_archive_sha256_reads_in_bounded_chunks(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import hashlib

    archive = tmp_path / "large-archive.bin"
    payload = b"mandarin-admin-data" * 150_000
    archive.write_bytes(payload)
    expected = hashlib.sha256(payload).hexdigest()

    monkeypatch.setattr(
        Path,
        "read_bytes",
        lambda _self: (_ for _ in ()).throw(AssertionError("whole-file read used")),
    )

    assert RUNNER._sha256_file(archive) == expected
