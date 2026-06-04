#!/usr/bin/env python3
"""Pack or load the vault as a single xz archive (keeps git small)."""
from __future__ import annotations
import argparse, fnmatch, lzma, sys, tarfile
from pathlib import Path

DEFAULT_ARCHIVE = "vault.tar.xz"
EXCLUDE_DIRS = {".git", ".codex-brain-git", ".obsidian", ".agents", ".codex",
                ".trash", "__pycache__", ".mypy_cache", ".ruff_cache",
                ".pytest_cache", "node_modules"}
EXCLUDE_FILES = {".git-redirector", "pack.sh", "commit.sh", DEFAULT_ARCHIVE}
EXCLUDE_GLOBS = ("*.pyc", "*.pyo", "*.swp", "*.swo", ".DS_Store")

def is_excluded(rel: Path) -> bool:
    if any(p in EXCLUDE_DIRS for p in rel.parts): return True
    if rel.name in EXCLUDE_FILES: return True
    return any(fnmatch.fnmatch(rel.name, g) for g in EXCLUDE_GLOBS)

def iter_files(root: Path):
    for p in sorted(root.rglob("*")):
        if not (p.is_file() or p.is_symlink()): continue
        rel = p.relative_to(root)
        if is_excluded(rel): continue
        yield p, rel

def pack(root: Path, archive: Path, dry: bool) -> None:
    members = list(iter_files(root))
    if dry:
        for _, r in members: print(r)
        print(f"# would write {len(members)} files -> {archive}", file=sys.stderr); return
    if archive.exists(): archive.unlink()
    tmp = archive.with_suffix(archive.suffix + ".tmp")
    with tarfile.open(tmp, "w:xz", preset=lzma.PRESET_EXTREME) as t:
        for s, r in members: t.add(s, arcname=str(r), recursive=False)
    tmp.replace(archive)
    raw = sum(s.stat().st_size for s, _ in members)
    print(f"packed {len(members)} files: {raw} -> {archive.stat().st_size} bytes "
          f"({archive.stat().st_size/raw*100:.1f}%)")

def extract(archive: Path, dest: Path, dry: bool) -> None:
    if not archive.exists(): raise SystemExit(f"archive not found: {archive}")
    if dry:
        with tarfile.open(archive, "r:xz") as t:
            for m in t.getmembers(): print(m.name)
        return
    dest.mkdir(parents=True, exist_ok=True)
    base = dest.resolve()
    with tarfile.open(archive, "r:xz") as t:
        for m in t.getmembers():
            tgt = (dest / m.name).resolve()
            if not str(tgt).startswith(str(base)):
                raise SystemExit(f"refusing unsafe member: {m.name}")
        t.extractall(dest)
    print(f"extracted {archive} into {dest}")

def check(archive: Path) -> None:
    if not archive.exists(): raise SystemExit(f"archive not found: {archive}")
    with tarfile.open(archive, "r:xz") as t: n = len(t.getmembers())
    print(f"ok: {archive} ({archive.stat().st_size} bytes, {n} members)")

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="pack/load the vault archive")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--pack", action="store_true", help="create archive from vault")
    g.add_argument("--check", action="store_true", help="verify archive")
    p.add_argument("--archive", default=DEFAULT_ARCHIVE)
    p.add_argument("--extract", metavar="DIR", help="extract archive into DIR")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--root", default=".")
    a = p.parse_args(argv)
    root = Path(a.root).resolve()
    arc = Path(a.archive) if Path(a.archive).is_absolute() else (root / a.archive).resolve()
    if a.pack: pack(root, arc, a.dry_run)
    elif a.check: check(arc)
    else: extract(arc, Path(a.extract).resolve() if a.extract else Path.cwd().resolve(), a.dry_run)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
