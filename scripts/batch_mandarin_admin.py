#!/usr/bin/env python3
"""Batch-transcribe Han text fields in full_admin_final_2022-compressed.zip."""
from __future__ import annotations
import argparse, csv, hashlib, json, re, shutil, tempfile, zipfile
from pathlib import Path, PurePosixPath

ARCHIVE = "full_admin_final_2022-compressed.zip"
HAN = re.compile(r"[\\u3400-\\u4DBF\\u4E00-\\u9FFF\\uF900-\\uFAFF\\U00020000-\\U0002FA1F\\U00030000-\\U000323AF]")
TEXT_EXT = {".csv", ".tsv", ".txt", ".json", ".geojson", ".jsonl", ".ndjson"}

def extract_safely(archive: Path, root: Path):
    with zipfile.ZipFile(archive) as z:
        bad = z.testzip()
        if bad: raise ValueError(f"ZIP CRC error: {bad}")
        for item in z.infolist():
            if item.is_dir(): continue
            p = PurePosixPath(item.filename.replace("\\\\", "/"))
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

def source_rows(root):
    for f in sorted(root.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in TEXT_EXT: continue
        ext, rel = f.suffix.lower(), f.relative_to(root).as_posix()
        raw = f.read_text(encoding="utf-8-sig", errors="replace")
        if ext in {".csv", ".tsv"}:
            sample = raw[:8192]
            try: delim = "\t" if ext == ".tsv" else csv.Sniffer().sniff(sample, delimiters=",;|\\t").delimiter
            except csv.Error: delim = ","
            for n,row in enumerate(csv.DictReader(raw.splitlines(), delimiter=delim), 2):
                for k,v in row.items():
                    if v and HAN.search(str(v)): yield rel,n,k,str(v)
        elif ext in {".jsonl", ".ndjson"}:
            for n,line in enumerate(raw.splitlines(),1):
                if line.strip():
                    for k,v in strings(json.loads(line)): yield rel,n,k,v
        elif ext in {".json", ".geojson"}:
            for k,v in strings(json.loads(raw)): yield rel,"",k,v
        else:
            for n,line in enumerate(raw.splitlines(),1):
                if HAN.search(line): yield rel,n,"line",line

def transcribe(text):
    import zhua
    p = zhua.convert(text).as_dict()
    return {"pinyin":p.get("pinyin"),"ipa":p.get("ipa"),
            "ukrainian_kirnosova":p.get("kirnosova"),
            "ukrainian_kirnosova_tsisar":p.get("kirnosova_tsisar"),
            "ukrainian_nanu":p.get("nanu"),
            "issues":p.get("issues",[]),"tokens":p.get("tokens",[]),
            "script_detected":p.get("detected_script")}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--archive",type=Path,default=Path(__file__).with_name(ARCHIVE))
    ap.add_argument("--output",type=Path,default=Path(__file__).with_name("output"))
    ap.add_argument("--keep-extracted",action="store_true")
    a=ap.parse_args()
    if not a.archive.is_file(): ap.error(f"Archive not found: {a.archive}")
    digest=hashlib.sha256(a.archive.read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory(prefix="mandarin_admin_") as tmp:
        root=Path(tmp)/"data"; root.mkdir()
        extract_safely(a.archive,root)
        rows=[]
        for rel,n,field,source in source_rows(root):
            row={"source_file":rel,"record_index":n,"field":field,"source_text":source,
                 "archive_sha256":digest,"record_id":len(rows)+1}
            row.update(transcribe(source)); rows.append(row)
        if not rows: raise SystemExit("No Han-containing fields found; inspect archive formats/encoding.")
        a.output.mkdir(parents=True,exist_ok=True)
        stem="mandarin"
        with (a.output/f"{stem}_transcribed.jsonl").open("w",encoding="utf-8") as f:
            for row in rows: f.write(json.dumps(row,ensure_ascii=False)+"\\n")
        with (a.output/f"{stem}_transcribed.csv").open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r))); w.writeheader(); w.writerows(rows)
        (a.output/f"{stem}_manifest.json").write_text(json.dumps({"archive":a.archive.name,"sha256":digest,"records":len(rows)},ensure_ascii=False,indent=2),encoding="utf-8")
        if a.keep_extracted: shutil.copytree(root,a.output/"extracted",dirs_exist_ok=True)
    print(f"Transcribed {len(rows):,} source fields. Results: {a.output.resolve()}")
if __name__=="__main__": main()
