#!/usr/bin/env python3
"""Batch-transcribe Han text fields in full_admin_final_2022-compressed.zip."""
from __future__ import annotations
import argparse, csv, hashlib, io, json, re, shutil, sqlite3, tempfile, zipfile
from functools import lru_cache
from xml.etree import ElementTree
from pathlib import Path, PurePosixPath

ARCHIVE = "full_admin_final_2022-compressed.zip"
HAN = re.compile(r"[\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF\U00020000-\U0002FA1F\U00030000-\U000323AF]")
TEXT_EXT = {".csv", ".tsv", ".txt", ".json", ".geojson", ".jsonl", ".ndjson"}
ROW_FIELDS = [
    "source_file", "record_index", "field", "source_text", "archive_sha256",
    "record_id", "pinyin", "ipa", "ukrainian_kirnosova",
    "ukrainian_kirnosova_tsisar", "ukrainian_nanu", "issues", "tokens",
    "script_detected",
]

CSV_FIELDS = [
    "record_index",
    "field",
    "source_text",
    "pinyin",
    "ipa",
    "ukrainian_kirnosova",
    "ukrainian_kirnosova_tsisar",
    "ukrainian_nanu"
]

def extract_safely(archive: Path, root: Path):
    with zipfile.ZipFile(archive) as z:
        bad = z.testzip()
        if bad: raise ValueError(f"ZIP CRC error: {bad}")
        for item in z.infolist():
            if item.is_dir(): continue
            p = PurePosixPath(item.filename.replace("\\", "/"))
            if p.is_absolute() or ".." in p.parts: raise ValueError(f"Unsafe ZIP path: {item.filename}")
            dest = (root / Path(*p.parts)).resolve()
            if root.resolve() not in dest.parents: raise ValueError(f"Unsafe ZIP path: {item.filename}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            with z.open(item) as src, dest.open("wb") as dst: shutil.copyfileobj(src, dst)

def strings(obj, path="$"):
    if isinstance(obj, dict):
        for k,v in obj.items(): yield from strings(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i,v in enumerate(obj): yield from strings(v, f"{path}[{i}]")
    elif isinstance(obj, str) and HAN.search(obj): yield path, obj

def read_text(path):
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-8", "gb18030", "big5", "cp950", "utf-16"):
        try:
            return raw.decode(encoding), encoding
        except UnicodeDecodeError:
            pass
    raise UnicodeError("Unsupported text encoding (tried UTF-8, GB18030, Big5/CP950, UTF-16)")

def source_rows(root, errors, skipped):
    files = sorted(p for p in root.rglob("*") if p.is_file())
    shp_stems = {p.with_suffix("").as_posix().lower() for p in files if p.suffix.lower() == ".shp"}
    supported = TEXT_EXT | {".xml", ".kml", ".gml", ".osm", ".shp", ".dbf", ".xlsx", ".sqlite", ".sqlite3", ".db", ".gpkg"}
    auxiliary = {".shx", ".prj", ".cpg", ".sbn", ".sbx", ".qix", ".fix"}
    for f in files:
        ext, rel = f.suffix.lower(), f.relative_to(root).as_posix()
        if ext in auxiliary:
            continue
        if ext == ".dbf" and f.with_suffix("").as_posix().lower() in shp_stems:
            continue
        if ext not in supported:
            skipped.append({"file": rel, "reason": "unsupported file format"})
            continue
        try:
            if ext in TEXT_EXT:
                raw, encoding = read_text(f)
                if ext in {".csv", ".tsv"}:
                    sample = raw[:8192]
                    if ext == ".tsv":
                        delimiter = "\t"
                    else:
                        try: delimiter = csv.Sniffer().sniff(sample, delimiters=",;|\t").delimiter
                        except csv.Error: delimiter = ","
                    for n, row in enumerate(csv.DictReader(io.StringIO(raw), delimiter=delimiter), 2):
                        for field, value in row.items():
                            if value and HAN.search(str(value)): yield rel, n, str(field), str(value)
                elif ext in {".jsonl", ".ndjson"}:
                    for n, line in enumerate(raw.splitlines(), 1):
                        if line.strip():
                            for field, value in strings(json.loads(line)): yield rel, n, field, value
                elif ext in {".json", ".geojson"}:
                    for field, value in strings(json.loads(raw)): yield rel, "", field, value
                else:
                    for n, line in enumerate(raw.splitlines(), 1):
                        if HAN.search(line): yield rel, n, "line", line
            elif ext in {".xml", ".kml", ".gml", ".osm"}:
                # iterparse avoids building a full in-memory XML tree for large OSM/GML files.
                for n, (_, element) in enumerate(ElementTree.iterparse(f, events=("end",)), 1):
                    if element.text and HAN.search(element.text):
                        yield rel, n, f"{element.tag}#text", element.text.strip()
                    for key, value in element.attrib.items():
                        if HAN.search(value):
                            yield rel, n, f"{element.tag}@{key}", value
                    element.clear()
            elif ext in {".shp", ".dbf"}:
                try: import shapefile
                except ImportError as error: raise RuntimeError("Install pyshp via the [batch] extra for SHP/DBF") from error
                last_error = None
                for encoding in ("utf-8", "gb18030", "big5", "cp950"):
                    try:
                        reader = shapefile.Reader(str(f), encoding=encoding, encodingErrors="strict") if ext == ".shp" else shapefile.Reader(dbf=str(f), encoding=encoding, encodingErrors="strict")
                        fields = [item[0] for item in reader.fields[1:]]
                        for n, record in enumerate(reader.iterRecords(), 1):
                            for field, value in zip(fields, record):
                                if isinstance(value, str) and HAN.search(value): yield rel, n, field, value
                        reader.close()
                        last_error = None
                        break
                    except UnicodeDecodeError as error: last_error = error
                if last_error: raise UnicodeError(f"DBF decoding failed: {last_error}")
            elif ext == ".xlsx":
                try: from openpyxl import load_workbook
                except ImportError as error: raise RuntimeError("Install openpyxl via the [batch] extra for XLSX") from error
                workbook = load_workbook(f, read_only=True, data_only=True)
                try:
                    for sheet in workbook.worksheets:
                        rows = sheet.iter_rows(values_only=True)
                        headers = next(rows, ())
                        for n, row in enumerate(rows, 2):
                            for col, value in enumerate(row):
                                if isinstance(value, str) and HAN.search(value):
                                    field = str(headers[col]) if col < len(headers) and headers[col] is not None else f"column_{col+1}"
                                    yield rel, f"{sheet.title}:{n}", field, value
                finally: workbook.close()
            else:
                connection = sqlite3.connect(f"file:{f.resolve().as_posix()}?mode=ro", uri=True)
                try:
                    tables = connection.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
                    for (table,) in tables:
                        quoted = '"' + table.replace('"', '""') + '"'
                        columns = [item[1] for item in connection.execute(f"PRAGMA table_info({quoted})")]
                        for n, row in enumerate(connection.execute(f"SELECT * FROM {quoted}"), 1):
                            for field, value in zip(columns, row):
                                if isinstance(value, str) and HAN.search(value): yield rel, f"{table}:{n}", field, value
                finally: connection.close()
        except Exception as error:
            errors.append({"source_file": rel, "error": f"{type(error).__name__}: {error}"})

@lru_cache(maxsize=8192)
def _transcribe_cached(text):
    """Cache exact repeated source strings; cached values are JSON-isolated on return."""
    import zhua

    result = zhua.convert(text).as_dict()
    return json.dumps({
        "pinyin": result.get("pinyin"),
        "ipa": result.get("ipa"),
        "ukrainian_kirnosova": result.get("kirnosova"),
        "ukrainian_kirnosova_tsisar": result.get("kirnosova_tsisar"),
        "ukrainian_nanu": result.get("nanu"),
        "issues": result.get("issues", []),
        "tokens": result.get("tokens", []),
        "script_detected": result.get("detected_script"),
    }, ensure_ascii=False, separators=(",", ":"))


def transcribe(text):
    # Decode a fresh object so repeated rows never share mutable token/issue lists.
    return json.loads(_transcribe_cached(text))


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def process_archive(archive: Path, output: Path, keep_extracted: bool = False):
    if not archive.is_file():
        raise FileNotFoundError(f"Archive not found: {archive}")
    digest = _sha256_file(archive)
    errors = []
    skipped = []
    records = 0
    _transcribe_cached.cache_clear()
    with tempfile.TemporaryDirectory(prefix="mandarin_admin_") as tmp:
        root = Path(tmp) / "data"
        root.mkdir()
        extract_safely(archive, root)
        output.mkdir(parents=True, exist_ok=True)
        stem = "mandarin"
        jsonl_path = output / f"{stem}_transcribed.jsonl"
        csv_path = output / f"{stem}_transcribed.csv"
        with jsonl_path.open("w", encoding="utf-8", newline="\n") as jsonl_stream, csv_path.open("w", encoding="utf-8-sig", newline="") as csv_stream:
            writer = csv.DictWriter(csv_stream, fieldnames=CSV_FIELDS, extrasaction="ignore")
            writer.writeheader()
            for rel, n, field, source in source_rows(root, errors, skipped):
                row = {
                    "source_file": rel, "record_index": n, "field": field,
                    "source_text": source, "archive_sha256": digest,
                    "record_id": records + 1,
                }
                try:
                    row.update(transcribe(source))
                    jsonl_stream.write(json.dumps(row, ensure_ascii=False, default=str) + "\n")
                    writer.writerow({
                        key: json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list, tuple)) else value
                        for key, value in row.items()
                    })
                    records += 1
                except Exception as error:
                    errors.append({
                        "source_file": rel, "record_index": n, "field": field,
                        "error": f"{type(error).__name__}: {error}",
                    })
        if keep_extracted:
            extracted_output = output / "extracted"
            if extracted_output.exists():
                shutil.rmtree(extracted_output)
            shutil.copytree(root, extracted_output)
    if not records:
        raise RuntimeError("No Han-containing fields were transcribed. Inspect archive formats, encodings and errors.")
    cache = _transcribe_cached.cache_info()
    manifest = {
        "archive": archive.name, "sha256": digest, "records": records,
        "transcription_cache_misses": cache.misses,
        "duplicate_transcriptions_reused": cache.hits,
        "transcription_cache_max_entries": cache.maxsize,
        "errors": errors, "skipped_files": skipped,
        "complete": bool(records) and not errors and not skipped,
        "outputs": [jsonl_path.name, csv_path.name],
    }
    (output / f"{stem}_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return manifest


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    cwd = Path.cwd()
    repo_root = cwd if (cwd / ARCHIVE).is_file() else Path(__file__).resolve().parents[3]
    ap.add_argument("--archive", type=Path, default=repo_root / ARCHIVE)
    ap.add_argument("--output", type=Path, default=repo_root / "output" / "admin-batch")
    ap.add_argument("--keep-extracted", action="store_true")
    args = ap.parse_args()
    try:
        manifest = process_archive(args.archive, args.output, args.keep_extracted)
    except Exception as error:
        ap.exit(1, f"ERROR: {type(error).__name__}: {error}\n")
    print(f"Transcribed {manifest['records']:,} source fields.")
    print(f"Transcription cache misses: {manifest['transcription_cache_misses']:,}")
    print(f"Repeated transcriptions reused: {manifest['duplicate_transcriptions_reused']:,}")
    print(f"CSV: {args.output / manifest['outputs'][1]}")
    print(f"JSONL: {args.output / manifest['outputs'][0]}")
    print(f"Manifest: {args.output / 'mandarin_manifest.json'}")
    if manifest["errors"] or manifest["skipped_files"]:
        print(f"WARNING: {len(manifest['errors'])} errors; {len(manifest['skipped_files'])} unsupported files. Review the manifest.")
if __name__=="__main__": main()
