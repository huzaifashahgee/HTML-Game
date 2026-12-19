#!/usr/bin/env python3
"""Validate a Tidelight release ZIP using only Python's standard library."""
from pathlib import Path
import re
import sys
import zipfile

EXPECTED_COVERS = {
    "tidelight/artwork/Tidelight_Cover_Landscape_1920x1080.jpg": (1920, 1080),
    "tidelight/artwork/Tidelight_Cover_Portrait_800x1200.jpg": (800, 1200),
    "tidelight/artwork/Tidelight_Cover_Square_800x800.jpg": (800, 800),
}


def jpeg_size(data):
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG")
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i >= len(data):
            break
        marker = data[i]
        i += 1
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            continue
        if i + 2 > len(data):
            break
        length = int.from_bytes(data[i:i+2], "big")
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            if i + 7 > len(data):
                break
            return int.from_bytes(data[i+5:i+7], "big"), int.from_bytes(data[i+3:i+5], "big")
        i += length
    raise ValueError("JPEG dimensions not found")


def main():
    archive = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "Tidelight_Phase2_2_1_Basic_Launch.zip"
    with zipfile.ZipFile(archive) as zf:
        bad = zf.testzip()
        assert bad is None, f"corrupt ZIP member: {bad}"
        files = [i for i in zf.infolist() if not i.is_dir()]
        names = {i.filename for i in files}
        assert len(files) <= 1500, f"too many files: {len(files)}"
        compressed = archive.stat().st_size
        expanded = sum(i.file_size for i in files)
        assert compressed <= 50_000_000 and expanded <= 50_000_000, "exceeds no-SDK 50 MB limit"
        assert compressed <= 20_000_000 and expanded <= 20_000_000, "exceeds 20 MB mobile-homepage size threshold"
        for info in files:
            assert not info.filename.startswith("/") and ".." not in Path(info.filename).parts, f"unsafe archive path: {info.filename}"
        index = zf.read("tidelight/index.html").decode("utf-8")
        refs = re.findall(r"(?:href|src)=['\"]([^'\"]+)['\"]", index)
        for ref in refs:
            assert not re.match(r"^[a-z]+://", ref, re.I) and not ref.startswith("//"), f"non-relative runtime reference: {ref}"
            assert "tidelight/" + ref in names, f"missing HTML dependency: {ref}"
        css = zf.read("tidelight/CSS/game.css").decode("utf-8")
        for ref in re.findall(r"url\(\s*['\"]?([^)'\"]+)", css):
            if ref.startswith("data:") or ref.startswith("#"):
                continue
            assert not re.match(r"^[a-z]+://|^//", ref, re.I), f"external CSS asset: {ref}"
            assert "tidelight/CSS/" + ref in names, f"missing CSS asset: {ref}"
        for path, expected in EXPECTED_COVERS.items():
            assert path in names, f"missing cover file: {path}"
            actual = jpeg_size(zf.read(path))
            assert actual == expected, f"{path}: expected {expected}, got {actual}"
        print({"result": "PASS", "archive": str(archive), "files": len(files), "compressed_bytes": compressed,
               "expanded_bytes": expanded, "html_references": refs,
               "covers": {p: jpeg_size(zf.read(p)) for p in EXPECTED_COVERS}})


if __name__ == "__main__":
    main()
