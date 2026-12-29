#!/usr/bin/env python3
"""Deterministic, stdlib-only offline Unicode CLDR v48 compiler for blood-i18n."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import urllib.request

sys.dont_write_bytecode = True

TOOL_DIR = Path(__file__).resolve().parent
if str(TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(TOOL_DIR))

from cldr_common import (  # noqa: E402
    CLDR_ARCHIVE_NAME,
    CLDR_ARCHIVE_SHA256,
    CLDR_ARCHIVE_URL,
    CLDR_VERSION,
    IR_PATH,
    LOCK_PATH,
    REPO_ROOT,
    TEXT_IR_PATH,
    sha256_bytes,
    sha256_file,
)
from emit_bdat import build_bdat, verify_bdat_bytes  # noqa: E402
from emit_blood import generate_all_blood_files  # noqa: E402
from extract import extract_ir_from_zip, load_ir_gz, write_ir_gz  # noqa: E402
from extract_text import load_text_ir_gz  # noqa: E402


def _build_lock_payload(
    ir_sha256: str,
    ir_bytes: int,
    text_ir_sha256: str,
    text_ir_bytes: int,
    blood_files: dict[str, str],
    core_bdat: bytes,
    full_bdat: bytes,
    subset_bdat: bytes,
) -> dict:
    return {
        "schema_version": 1,
        "cldr_version": CLDR_VERSION,
        "upstream": {
            "archive": CLDR_ARCHIVE_NAME,
            "url": CLDR_ARCHIVE_URL,
            "sha256": CLDR_ARCHIVE_SHA256,
        },
        "ir_snapshot": {
            "path": IR_PATH.relative_to(REPO_ROOT).as_posix(),
            "sha256": ir_sha256,
            "bytes": ir_bytes,
        },
        "text_ir_snapshot": {
            "path": TEXT_IR_PATH.relative_to(REPO_ROOT).as_posix(),
            "sha256": text_ir_sha256,
            "bytes": text_ir_bytes,
        },
        "generated_blood": {
            rel: {
                "sha256": sha256_bytes(content.encode("utf-8")),
                "bytes": len(content.encode("utf-8")),
                "lines": len(content.splitlines()),
            }
            for rel, content in sorted(blood_files.items())
        },
        "bdat_profiles": {
            "core": {"sha256": sha256_bytes(core_bdat), "bytes": len(core_bdat)},
            "full": {"sha256": sha256_bytes(full_bdat), "bytes": len(full_bdat)},
            "subset_en_es_ja_ar": {
                "locales": ["en", "es", "ja", "ar"],
                "sha256": sha256_bytes(subset_bdat),
                "bytes": len(subset_bdat),
            },
        },
    }


def _download_archive(dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"[cldrgen] downloading {CLDR_ARCHIVE_URL} -> {dest}")
    with urllib.request.urlopen(CLDR_ARCHIVE_URL, timeout=180) as resp:  # noqa: S310
        data = resp.read()
    actual = sha256_bytes(data)
    if actual != CLDR_ARCHIVE_SHA256:
        raise ValueError(
            f"downloaded archive SHA-256 mismatch: expected {CLDR_ARCHIVE_SHA256}, got {actual}"
        )
    dest.write_bytes(data)


def run_generate(
    archive: Path | None,
    update_lock: bool,
    out_bdat: Path | None,
    profile: str,
    locales: list[str] | None,
) -> int:
    if archive is not None:
        ir = extract_ir_from_zip(archive, verify_sha256=True)
        ir_gz = write_ir_gz(ir, IR_PATH)
        ir_sha = sha256_bytes(ir_gz)
        ir_size = len(ir_gz)
    else:
        if not IR_PATH.is_file():
            print(f"[cldrgen] error: missing IR snapshot {IR_PATH}", file=sys.stderr)
            return 1
        ir_bytes = IR_PATH.read_bytes()
        ir_sha = sha256_bytes(ir_bytes)
        ir_size = len(ir_bytes)
        ir = load_ir_gz(IR_PATH)

    if out_bdat is not None:
        pack = build_bdat(ir, profile=profile, locales=locales)
        info = verify_bdat_bytes(pack)
        out_bdat.parent.mkdir(parents=True, exist_ok=True)
        out_bdat.write_bytes(pack)
        print(
            f"[cldrgen] wrote {out_bdat} ({len(pack):,} B, sha256={sha256_bytes(pack)[:16]}..., "
            f"cldr={info['cldr_version']})"
        )
        return 0

    if not TEXT_IR_PATH.is_file():
        print(f"[cldrgen] error: missing text IR snapshot {TEXT_IR_PATH}", file=sys.stderr)
        return 1
    text_ir_bytes = TEXT_IR_PATH.read_bytes()
    text_ir_sha = sha256_bytes(text_ir_bytes)
    text_ir_size = len(text_ir_bytes)
    text_ir = load_text_ir_gz(TEXT_IR_PATH)

    blood_files = generate_all_blood_files(ir, text_ir=text_ir)
    for rel, content in sorted(blood_files.items()):
        target = REPO_ROOT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    core_bdat = build_bdat(ir, profile="core")
    full_bdat = build_bdat(ir, profile="full")
    subset_bdat = build_bdat(ir, locales=["en", "es", "ja", "ar"])
    verify_bdat_bytes(core_bdat)
    verify_bdat_bytes(full_bdat)
    verify_bdat_bytes(subset_bdat)

    if update_lock or not LOCK_PATH.is_file():
        lock_obj = _build_lock_payload(
            ir_sha, ir_size, text_ir_sha, text_ir_size, blood_files, core_bdat, full_bdat, subset_bdat
        )
        LOCK_PATH.write_text(json.dumps(lock_obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"[cldrgen] updated {LOCK_PATH.relative_to(REPO_ROOT).as_posix()}")

    print(
        f"[cldrgen] generated {len(blood_files)} Blood modules "
        f"(core.bdat={len(core_bdat):,} B, full.bdat={len(full_bdat):,} B, "
        f"subset.bdat={len(subset_bdat):,} B)"
    )
    return 0


def run_check(archive: Path | None = None) -> int:
    """Offline determinism & provenance gate verifying lockfile, IR, Blood tables, and .bdat packs."""
    errors: list[str] = []
    if not LOCK_PATH.is_file():
        print("[cldrgen] error: tools/cldrgen/cldr-lock.json is missing", file=sys.stderr)
        return 1
    lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))

    up = lock.get("upstream", {})
    if up.get("sha256") != CLDR_ARCHIVE_SHA256 or lock.get("cldr_version") != CLDR_VERSION:
        errors.append("cldr-lock.json upstream CLDR version or SHA-256 pin drifted")

    if not IR_PATH.is_file():
        errors.append(f"missing IR snapshot: {IR_PATH.relative_to(REPO_ROOT).as_posix()}")
    else:
        actual_ir_sha = sha256_file(IR_PATH)
        expected_ir_sha = lock.get("ir_snapshot", {}).get("sha256")
        if actual_ir_sha != expected_ir_sha:
            errors.append(
                f"IR snapshot SHA-256 mismatch: expected {expected_ir_sha}, got {actual_ir_sha}"
            )

    if archive is not None:
        if not archive.is_file():
            errors.append(f"archive not found: {archive}")
        else:
            rebuilt_ir = extract_ir_from_zip(archive, verify_sha256=True)
            rebuilt_raw = json.dumps(
                rebuilt_ir, separators=(",", ":"), sort_keys=True, ensure_ascii=False
            ).encode("utf-8")
            import gzip
            rebuilt_gz = gzip.compress(rebuilt_raw, compresslevel=9, mtime=0)
            if sha256_bytes(rebuilt_gz) != lock.get("ir_snapshot", {}).get("sha256"):
                errors.append("rebuilt IR from upstream zip does not match locked IR snapshot")

    if not TEXT_IR_PATH.is_file():
        errors.append(f"missing text IR snapshot: {TEXT_IR_PATH.relative_to(REPO_ROOT).as_posix()}")
    else:
        actual_tir_sha = sha256_file(TEXT_IR_PATH)
        expected_tir_sha = lock.get("text_ir_snapshot", {}).get("sha256")
        if actual_tir_sha != expected_tir_sha:
            errors.append(
                f"text IR snapshot SHA-256 mismatch: expected {expected_tir_sha}, got {actual_tir_sha}"
            )

    if errors:
        for e in errors:
            print(f"[cldrgen] error: {e}", file=sys.stderr)
        return 1

    ir = load_ir_gz(IR_PATH)
    text_ir = load_text_ir_gz(TEXT_IR_PATH)
    blood_files = generate_all_blood_files(ir, text_ir=text_ir)
    locked_blood = lock.get("generated_blood", {})
    if set(blood_files.keys()) != set(locked_blood.keys()):
        errors.append("generated_blood file set differs from cldr-lock.json")

    for rel, expected_content in sorted(blood_files.items()):
        exp_bytes = expected_content.encode("utf-8")
        exp_sha = sha256_bytes(exp_bytes)
        if locked_blood.get(rel, {}).get("sha256") != exp_sha:
            errors.append(f"{rel}: lockfile SHA-256 out of date (run cldrgen --generate --update-lock)")
        disk_path = REPO_ROOT / rel
        if not disk_path.is_file():
            errors.append(f"{rel}: missing generated file on disk")
        elif disk_path.read_bytes() != exp_bytes:
            errors.append(f"{rel}: drifted from deterministic CLDR v48 codegen output")

    profiles = lock.get("bdat_profiles", {})
    for pname, pack in (
        ("core", build_bdat(ir, profile="core")),
        ("full", build_bdat(ir, profile="full")),
        ("subset_en_es_ja_ar", build_bdat(ir, locales=["en", "es", "ja", "ar"])),
    ):
        verify_bdat_bytes(pack)
        got_sha = sha256_bytes(pack)
        want_sha = profiles.get(pname, {}).get("sha256")
        if got_sha != want_sha:
            errors.append(f"bdat profile `{pname}` SHA-256 mismatch: expected {want_sha}, got {got_sha}")

    if errors:
        for e in errors:
            print(f"[cldrgen] error: {e}", file=sys.stderr)
        return 1

    print(
        f"[cldrgen] ok (CLDR {CLDR_VERSION}, SHA-256 verified, {len(blood_files)} Blood modules "
        f"and 3 BDAT profiles reproducible byte-for-byte)"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Deterministic offline CLDR v48 compiler for blood-i18n.")
    ap.add_argument("--check", action="store_true", help="Verify lockfile, IR, generated Blood tables, and BDAT determinism.")
    ap.add_argument("--generate", action="store_true", help="Regenerate Blood data tables from locked IR.")
    ap.add_argument("--update-lock", action="store_true", help="Update tools/cldrgen/cldr-lock.json checksums.")
    ap.add_argument("--from-archive", type=Path, default=None, help="Path to verified cldr-48.2.3-json-full.zip.")
    ap.add_argument("--fetch", type=Path, default=None, help="Download pinned CLDR v48 archive to this path and extract.")
    ap.add_argument("--profile", choices=("core", "full"), default="core", help="Profile for --out-bdat.")
    ap.add_argument("--locales", type=str, default=None, help="Comma-separated BCP 47 locale subset for --out-bdat.")
    ap.add_argument("--out-bdat", type=Path, default=None, help="Write deterministic BDAT v1 binary pack to this path.")
    args = ap.parse_args(argv)

    archive = args.from_archive
    if args.fetch is not None:
        _download_archive(args.fetch)
        archive = args.fetch

    if args.check:
        return run_check(archive=archive)

    if args.generate or archive is not None or args.out_bdat is not None:
        loc_list = [x.strip() for x in args.locales.split(",")] if args.locales else None
        return run_generate(
            archive=archive,
            update_lock=args.update_lock,
            out_bdat=args.out_bdat,
            profile=args.profile,
            locales=loc_list,
        )

    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
