#!/usr/bin/env python3
"""
Community pack validator for horizon-vrm-packs-template.
Uses only Python 3 standard library (zero external dependencies).

Usage:
    python scripts/validate_packs.py
"""

from __future__ import annotations

import json
import math
import re
import struct
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

MAX_FILE_SIZE_BYTES = 80 * 1024 * 1024  # 80 MB (below GitHub 100 MB hard limit)

FORBIDDEN_EXECUTABLE_EXTS = {
    ".exe",
    ".dll",
    ".bat",
    ".cmd",
    ".ps1",
    ".sh",
    ".msi",
    ".com",
    ".vbs",
    ".scr",
    ".app",
    ".dmg",
    ".so",
    ".dylib",
}

MODEL_EXTS = {".vrm", ".glb"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
TRACK_C_ALLOWED_EXTS = {".vrma"} | IMAGE_EXTS
TRACK_C_ALLOWED_NAMES = {"pack.json", "readme.md"}

SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9._-]+$")

REQUIRED_STRING_FIELDS = ("name", "author", "license", "source_url")

NUMERIC_FIELD_BOUNDS: dict[str, tuple[float, float]] = {
    "scale": (0.1, 10.0),
    "head_scale": (0.5, 2.0),
    "spring_stiffness": (0.0, 3.0),
    "spring_drag": (0.0, 3.0),
    "spring_gravity": (0.0, 3.0),
    "spring_wind": (0.0, 3.0),
}

NESTED_SPRING_KEYS = {
    "stiffness": "spring_stiffness",
    "drag": "spring_drag",
    "gravity": "spring_gravity",
    "wind": "spring_wind",
}

GLB_MAGIC = b"glTF"
GLB_CHUNK_TYPE_JSON = 0x4E4F534A  # "JSON" in little-endian


@dataclass
class ValidationReport:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    infos: list[str] = field(default_factory=list)
    packs_checked: int = 0
    examples_checked: int = 0

    def error(self, scope: str, msg: str) -> None:
        self.errors.append(f"[ERROR] {scope}: {msg}")

    def warn(self, scope: str, msg: str) -> None:
        self.warnings.append(f"[WARN]  {scope}: {msg}")

    def info(self, scope: str, msg: str) -> None:
        self.infos.append(f"[INFO]  {scope}: {msg}")


def is_non_empty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def is_safe_rel_path(rel: str) -> bool:
    trimmed = rel.strip()
    if not trimmed:
        return False
    p = Path(trimmed)
    if p.is_absolute():
        return False
    if ".." in p.parts:
        return False
    if "\\" in trimmed and trimmed.startswith("\\\\"):
        return False
    return True


def check_positive_number(
    report: ValidationReport,
    scope: str,
    field_name: str,
    value: Any,
    bounds: tuple[float, float],
) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        report.error(scope, f"'{field_name}' must be a number, got {type(value).__name__}.")
        return
    num = float(value)
    if not math.isfinite(num) or num <= 0.0:
        report.error(scope, f"'{field_name}' must be a finite positive number, got {value}.")
        return
    low, high = bounds
    if num < low or num > high:
        report.warn(
            scope,
            f"'{field_name}' ({num}) is outside Mod recommended range [{low}, {high}] and will be clamped.",
        )


def parse_glb_json(vrm_path: Path) -> tuple[dict[str, Any] | None, str | None]:
    """Parse GLB Chunk 0 JSON header using pure Python stdlib (struct + json)."""
    try:
        with vrm_path.open("rb") as f:
            header = f.read(12)
            if len(header) < 12:
                return None, "File is smaller than 12-byte GLB header."
            magic, version, total_length = struct.unpack("<4sII", header)
            if magic != GLB_MAGIC:
                return None, f"Invalid GLB magic {magic!r} (expected b'glTF')."
            if version != 2:
                return None, f"Unsupported GLB version {version} (expected 2)."

            chunk_header = f.read(8)
            if len(chunk_header) < 8:
                return None, "Missing GLB Chunk 0 header."
            chunk_len, chunk_type = struct.unpack("<II", chunk_header)
            if chunk_type != GLB_CHUNK_TYPE_JSON:
                return None, f"First GLB chunk is not JSON (type=0x{chunk_type:08X})."
            if chunk_len > total_length:
                return None, "GLB JSON chunk length exceeds declared file length."

            raw_json = f.read(chunk_len)
            if len(raw_json) < chunk_len:
                return None, "Unexpected EOF while reading GLB JSON chunk."

        text = raw_json.decode("utf-8").rstrip("\x00 ")
        parsed = json.loads(text)
        if not isinstance(parsed, dict):
            return None, "GLB JSON root is not an object."
        return parsed, None
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, struct.error) as exc:
        return None, f"Failed to parse GLB JSON header: {exc}"


def inspect_vrm_license_header(
    report: ValidationReport,
    scope: str,
    vrm_path: Path,
    pack_meta: dict[str, Any],
) -> None:
    rel_name = vrm_path.name
    gltf, err = parse_glb_json(vrm_path)
    if err or gltf is None:
        report.error(scope, f"VRM header check failed for '{rel_name}': {err}")
        return

    extensions = gltf.get("extensions")
    if not isinstance(extensions, dict):
        report.warn(
            scope,
            f"'{rel_name}' has no 'extensions' block; cannot verify VRM 0.x/1.0 license metadata.",
        )
        return

    vrm1_meta = None
    vrmc = extensions.get("VRMC_vrm")
    if isinstance(vrmc, dict) and isinstance(vrmc.get("meta"), dict):
        vrm1_meta = vrmc["meta"]

    vrm0_meta = None
    vrm0 = extensions.get("VRM")
    if isinstance(vrm0, dict) and isinstance(vrm0.get("meta"), dict):
        vrm0_meta = vrm0["meta"]

    if vrm1_meta is not None:
        name = vrm1_meta.get("name", "<unknown>")
        authors = vrm1_meta.get("authors", [])
        authors_str = ", ".join(str(a) for a in authors) if isinstance(authors, list) else str(authors)
        license_url = vrm1_meta.get("licenseUrl", "")
        allow_redist = vrm1_meta.get("allowRedistribution")
        allow_sexual = vrm1_meta.get("allowExcessivelySexualUsage")

        report.info(
            scope,
            f"VRM 1.0 '{rel_name}' -> name='{name}', authors='{authors_str}', "
            f"licenseUrl='{license_url}', allowRedistribution={allow_redist}",
        )

        if allow_redist is False:
            report.error(
                scope,
                f"VRM 1.0 '{rel_name}' explicitly sets allowRedistribution=false. "
                "Redistribution in packs/ is forbidden (use configs/ Track B instead).",
            )

        if allow_sexual is True:
            report.warn(
                scope,
                f"[REVIEW REQUIRED] VRM 1.0 '{rel_name}' has allowExcessivelySexualUsage=true. "
                "Maintainer must perform a strict 360-degree SFW inspection before merge.",
            )
        return

    if vrm0_meta is not None:
        title = vrm0_meta.get("title", "<unknown>")
        author = vrm0_meta.get("author", "<unknown>")
        license_name = str(vrm0_meta.get("licenseName") or "").strip()
        other_perm_url = str(vrm0_meta.get("otherPermissionUrl") or "").strip()
        other_lic_url = str(vrm0_meta.get("otherLicenseUrl") or "").strip()
        sexual_usage = str(vrm0_meta.get("sexualUssageName") or "").strip()

        report.info(
            scope,
            f"VRM 0.x '{rel_name}' -> title='{title}', author='{author}', "
            f"licenseName='{license_name}', otherPermissionUrl='{other_perm_url or other_lic_url}'",
        )

        pack_license = str(pack_meta.get("license") or "").strip()
        if (not license_name or license_name.lower() == "other") and not other_perm_url:
            if not pack_license:
                report.warn(
                    scope,
                    f"VRM 0.x '{rel_name}' has empty/'Other' licenseName and no otherPermissionUrl, "
                    "and pack.json has no license. Maintainer must manually verify redistribution rights.",
                )
            else:
                report.warn(
                    scope,
                    f"VRM 0.x '{rel_name}' has licenseName='{license_name or '<empty>'}' with no "
                    "otherPermissionUrl. Maintainer should manually verify license proof against pack.json.",
                )

        if sexual_usage.lower() == "allow":
            report.warn(
                scope,
                f"[REVIEW REQUIRED] VRM 0.x '{rel_name}' has sexualUssageName='Allow'. "
                "Maintainer must perform a strict 360-degree SFW inspection before merge.",
            )
        return

    report.warn(
        scope,
        f"'{rel_name}' is a valid GLB but has neither VRM 0.x (extensions.VRM.meta) "
        "nor VRM 1.0 (extensions.VRMC_vrm.meta) metadata.",
    )


def validate_pack_json(
    report: ValidationReport,
    scope: str,
    pack_dir: Path,
    track: str,
) -> dict[str, Any] | None:
    pack_json_path = pack_dir / "pack.json"
    if not pack_json_path.is_file():
        report.error(scope, "Missing required 'pack.json'.")
        return None

    try:
        raw_text = pack_json_path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        report.error(scope, f"'pack.json' is not valid UTF-8: {exc}")
        return None
    except OSError as exc:
        report.error(scope, f"Cannot read 'pack.json': {exc}")
        return None

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        report.error(scope, f"Invalid JSON in 'pack.json': {exc}")
        return None

    if not isinstance(data, dict):
        report.error(scope, "'pack.json' root must be a JSON object.")
        return None

    # Required string fields
    for key in REQUIRED_STRING_FIELDS:
        if not is_non_empty_str(data.get(key)):
            report.error(scope, f"Missing or empty required string field '{key}' in pack.json.")

    # Track B requires model_download_url or store_url
    if track == "configs":
        has_download = is_non_empty_str(data.get("model_download_url"))
        has_store = is_non_empty_str(data.get("store_url"))
        if not (has_download or has_store):
            report.error(
                scope,
                "Track B (configs/) pack.json must include a non-empty 'model_download_url' or 'store_url'.",
            )

    # Numeric parameter validation
    for field_name, bounds in NUMERIC_FIELD_BOUNDS.items():
        if field_name in data and data[field_name] is not None:
            check_positive_number(report, scope, field_name, data[field_name], bounds)

    # Optional nested "spring" object supported by avatar_pack.rs
    if "spring" in data and data["spring"] is not None:
        spring_obj = data["spring"]
        if not isinstance(spring_obj, dict):
            report.error(scope, "'spring' must be a JSON object if provided.")
        else:
            for nested_key, top_key in NESTED_SPRING_KEYS.items():
                if nested_key in spring_obj and spring_obj[nested_key] is not None:
                    check_positive_number(
                        report,
                        scope,
                        f"spring.{nested_key}",
                        spring_obj[nested_key],
                        NUMERIC_FIELD_BOUNDS[top_key],
                    )

    # Safe relative paths for path fields
    for path_key in ("model", "preview", "animations_dir"):
        if path_key in data and data[path_key] is not None:
            val = data[path_key]
            if not isinstance(val, str) or not is_safe_rel_path(val):
                report.error(
                    scope,
                    f"'{path_key}' must be a safe relative path without '..' or absolute prefix.",
                )

    # Optional tags validation
    if "tags" in data and data["tags"] is not None:
        tags = data["tags"]
        if not isinstance(tags, list) or not all(is_non_empty_str(t) for t in tags):
            report.error(scope, "'tags' must be an array of non-empty strings.")

    # Optional animations object validation
    if "animations" in data and data["animations"] is not None:
        if not isinstance(data["animations"], dict):
            report.error(scope, "'animations' must be a JSON object if provided.")

    return data


def validate_pack_directory(
    report: ValidationReport,
    track: str,
    pack_dir: Path,
) -> None:
    folder_name = pack_dir.name
    is_example = folder_name.startswith("_example_")
    scope = f"{track}/{folder_name}" + (" [EXAMPLE]" if is_example else "")

    if is_example:
        report.examples_checked += 1
    else:
        report.packs_checked += 1

    # Folder name safety check
    if not SAFE_NAME_RE.match(folder_name):
        report.error(
            scope,
            f"Folder name '{folder_name}' contains invalid characters (allowed: A-Z, a-z, 0-9, '.', '_', '-').",
        )

    pack_meta = validate_pack_json(report, scope, pack_dir, track)

    vrm_files: list[Path] = []
    glb_files: list[Path] = []
    vrma_files: list[Path] = []

    for item in sorted(pack_dir.rglob("*")):
        rel_path = item.relative_to(pack_dir)
        for part in rel_path.parts:
            if not SAFE_NAME_RE.match(part):
                report.error(
                    scope,
                    f"Unsafe filename/path segment '{rel_path.as_posix()}' "
                    "(allowed characters: A-Z, a-z, 0-9, '.', '_', '-').",
                )
                break

        if not item.is_file():
            continue

        ext = item.suffix.lower()
        name_lower = item.name.lower()

        # Forbidden executable check
        if ext in FORBIDDEN_EXECUTABLE_EXTS:
            report.error(scope, f"Forbidden executable/script file detected: '{rel_path.as_posix()}'.")

        # File size limit (80 MB)
        size = item.stat().st_size
        if size > MAX_FILE_SIZE_BYTES:
            size_mb = size / (1024 * 1024)
            report.error(
                scope,
                f"File '{rel_path.as_posix()}' is {size_mb:.2f} MB (exceeds 80 MB repository limit).",
            )

        if ext == ".vrm":
            vrm_files.append(item)
        elif ext == ".glb":
            glb_files.append(item)
        elif ext == ".vrma":
            vrma_files.append(item)

        # Track isolation rules
        if track == "configs" and ext in MODEL_EXTS:
            report.error(
                scope,
                f"Track B (configs/) strictly forbids model files: '{rel_path.as_posix()}'. "
                "Remove the model file and link to the creator via model_download_url / store_url.",
            )
        elif track == "animations":
            if ext in MODEL_EXTS:
                report.error(
                    scope,
                    f"Track C (animations/) strictly forbids model files: '{rel_path.as_posix()}'.",
                )
            elif name_lower not in TRACK_C_ALLOWED_NAMES and ext not in TRACK_C_ALLOWED_EXTS:
                report.error(
                    scope,
                    f"Track C (animations/) disallows file '{rel_path.as_posix()}'. "
                    "Allowed: pack.json, README.md, preview images, and .vrma files.",
                )

    # Track-specific presence checks (relaxed for _example_* templates)
    if track == "packs":
        if not is_example and not (vrm_files or glb_files):
            report.error(scope, "Track A (packs/) must contain at least one .vrm or .glb model file.")
        if pack_meta is not None:
            for vrm_file in vrm_files:
                inspect_vrm_license_header(report, scope, vrm_file, pack_meta)
    elif track == "animations":
        if not is_example and not vrma_files:
            report.error(scope, "Track C (animations/) must contain at least one .vrma animation file.")


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    report = ValidationReport()

    tracks = ("packs", "configs", "animations")
    for track in tracks:
        track_dir = repo_root / track
        if not track_dir.is_dir():
            report.warn(track, f"Directory '{track}/' does not exist.")
            continue

        subdirs = sorted(
            p for p in track_dir.iterdir() if p.is_dir() and not p.name.startswith(".")
        )
        for pack_dir in subdirs:
            validate_pack_directory(report, track, pack_dir)

    print("=== Horizon VRM Community Pack Validation Report ===")
    print(f"Repository root  : {repo_root}")
    print(f"Packs checked    : {report.packs_checked}")
    print(f"Examples checked : {report.examples_checked}")
    print(f"Warnings         : {len(report.warnings)}")
    print(f"Errors           : {len(report.errors)}")
    print()

    for line in report.infos:
        print(line)
    if report.infos:
        print()

    for line in report.warnings:
        print(line)
    if report.warnings:
        print()

    for line in report.errors:
        print(line)
    if report.errors:
        print()

    if report.errors:
        print("RESULT: FAIL (fix all ERROR items above before submitting PR)")
        return 1

    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
