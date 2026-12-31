"""Generate declarative StrEnum endpoint classes from docs/.netskope_api_docs/netskope-openapi.json."""

from __future__ import annotations

import argparse
import hashlib
import json
import keyword
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_PATH = ROOT / "docs" / ".netskope_api_docs" / "netskope-openapi.json"
OUT_PATH = ROOT / "src" / "netskope_api" / "endpoints.py"
PAGINATION_OUT_PATH = ROOT / "src" / "netskope_api" / "_pagination_specs.py"
MANIFEST_OUT_PATH = ROOT / "endpoint_manifest.json"

HTTP_METHODS = ("get", "post", "put", "delete", "patch", "options", "head")

# Friendly PascalCase overrides for acronym/compound tag names.
TAG_CLASS_OVERRIDES: dict[str, str] = {
    "adem": "Adem",
    "aibom": "Aibom",
    "aig": "Aig",
    "aiguardrails": "AiGuardrails",
    "airt": "Airt",
    "aisecurity": "AiSecurity",
    "appaccess": "AppAccess",
    "atp": "Atp",
    "casb": "Casb",
    "casbapi": "CasbApi",
    "clientconfiguration": "ClientConfiguration",
    "datalineage": "DataLineage",
    "deepfakedetection": "DeepfakeDetection",
    "dem": "Dem",
    "deviceclassification": "DeviceClassification",
    "drm": "Drm",
    "dspm": "Dspm",
    "epdlp": "Epdlp",
    "forwardproxy": "ForwardProxy",
    "ips": "Ips",
    "nsbrowser": "NsBrowser",
    "nsiq": "Nsiq",
    "proxyagentapi": "ProxyAgentApi",
    "rbac": "Rbac",
    "rbi": "Rbi",
    "scim": "Scim",
    "shadowai": "ShadowAi",
    "smtpproxy": "SmtpProxy",
    "spm": "Spm",
    "streamingclient": "StreamingClient",
    "ubadatasvc": "UbaDataSvc",
    "ui": "Ui",
    "vpe": "Vpe",
    "vpemanager": "VpeManager",
}


def _resolve_ref(spec: dict, value: dict) -> dict:
    """Resolve a local OpenAPI reference."""
    seen: set[str] = set()
    while isinstance(value, dict) and "$ref" in value:
        ref = value["$ref"]
        if ref in seen:
            return {}
        seen.add(ref)
        node = spec
        for part in ref.removeprefix("#/").split("/"):
            node = node.get(part, {})
        value = node
    return value if isinstance(value, dict) else {}


def _pagination_collection_path(spec: dict, operation: dict) -> tuple[str, ...] | None:
    """Find a unique top-level response array suitable for aggregation."""
    response = _resolve_ref(spec, operation.get("responses", {}).get("200", {}))
    content = response.get("content", {})
    response_schema = next(
        (
            media_type.get("schema", {})
            for content_type, media_type in content.items()
            if content_type in ("application/json", "application/scim+json")
        ),
        {},
    )
    schema = _resolve_ref(spec, response_schema)
    if schema.get("type") == "array":
        return ()

    collections = [
        key for key, value in schema.get("properties", {}).items() if _resolve_ref(spec, value).get("type") == "array"
    ]
    return (collections[0],) if len(collections) == 1 else None


def _pagination_default(spec: dict, parameters: list[dict], name: str, fallback: int) -> int:
    """Read an integer query-parameter default, or use a safe bounded fallback."""
    parameter = next((p for p in parameters if p.get("in") == "query" and p.get("name") == name), {})
    schema = _resolve_ref(spec, parameter.get("schema", {}))
    floor = 1 if name == "limit" else 0
    minimum = schema.get("minimum")
    if isinstance(minimum, int) and not isinstance(minimum, bool):
        floor = max(floor, minimum)
    default = schema.get("default")
    if isinstance(default, int) and not isinstance(default, bool) and default >= floor:
        value = min(default, fallback)
    elif isinstance(default, str) and default.isdigit() and int(default) >= floor:
        value = min(int(default), fallback)
    else:
        value = max(fallback, floor)
    maximum = schema.get("maximum")
    if isinstance(maximum, int) and not isinstance(maximum, bool):
        value = min(value, maximum)
    return max(value, floor)


def _render_pagination_specs(spec: dict) -> tuple[str, int]:
    """Render safe offset/limit metadata for routes with an unambiguous record array."""
    entries: list[tuple[str, tuple[str, ...], int, int, int | None]] = []
    for path, path_item in sorted(spec.get("paths", {}).items()):
        operation = path_item.get("get")
        if not isinstance(operation, dict):
            continue
        parameters = [
            _resolve_ref(spec, parameter)
            for parameter in [*path_item.get("parameters", []), *operation.get("parameters", [])]
        ]
        query_names = {parameter.get("name") for parameter in parameters if parameter.get("in") == "query"}
        if not {"offset", "limit"} <= query_names:
            continue
        collection_path = _pagination_collection_path(spec, operation)
        if collection_path is None:
            continue
        offset_default = _pagination_default(spec, parameters, "offset", 0)
        limit_default = _pagination_default(spec, parameters, "limit", 100)
        limit_parameter = next(
            (p for p in parameters if p.get("in") == "query" and p.get("name") == "limit"),
            {},
        )
        limit_schema = _resolve_ref(spec, limit_parameter.get("schema", {}))
        limit_maximum = limit_schema.get("maximum")
        if not isinstance(limit_maximum, int):
            limit_maximum = None
        entries.append((path, collection_path, offset_default, limit_default, limit_maximum))

    lines = [
        '"""Generated standard pagination metadata from the Netskope OpenAPI specification."""',
        "",
        "from __future__ import annotations",
        "",
        "OFFSET_LIMIT_SPECS: dict[str, tuple[tuple[str, ...], int, int, int | None]] = {",
    ]
    for path, collection_path, offset_default, limit_default, limit_maximum in entries:
        lines.append(f"    {path!r}: ({collection_path!r}, {offset_default}, {limit_default}, {limit_maximum!r}),")
    lines.extend(["}", ""])
    return "\n".join(lines), len(entries)


def tag_to_class_name(tag: str) -> str:
    """Convert an OpenAPI tag name into a PascalCase StrEnum class name."""
    if tag in TAG_CLASS_OVERRIDES:
        return TAG_CLASS_OVERRIDES[tag]
    parts = re.split(r"[^a-zA-Z0-9]+", tag)
    return "".join(p[:1].upper() + p[1:] for p in parts if p)


def path_to_member_name(path: str, tag: str) -> str:
    """Convert an OpenAPI path into an UPPER_SNAKE_CASE enum member name."""
    trimmed = re.sub(r"^/api/v\d+/", "", path)
    # Strip leading tag segment if it matches the tag (e.g. "policy/..." in Policy).
    tag_prefix = f"{tag.lower()}/"
    if trimmed.lower().startswith(tag_prefix):
        trimmed = trimmed[len(tag_prefix) :]
    elif trimmed.lower() == tag.lower():
        trimmed = "ROOT"

    segments = [s for s in trimmed.split("/") if s]
    tokens: list[str] = []
    for seg in segments:
        if seg.startswith("{") and seg.endswith("}"):
            param = seg[1:-1]
            tokens.append("BY_" + re.sub(r"[^a-zA-Z0-9]+", "_", param).upper())
        else:
            # Split camelCase / hyphens / dots into uppercase tokens.
            snake = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", seg)
            snake = re.sub(r"[^a-zA-Z0-9]+", "_", snake).strip("_").upper()
            if snake:
                tokens.append(snake)

    name = "_".join(tokens) if tokens else "ROOT"
    name = re.sub(r"_+", "_", name).strip("_")
    if not name or name[0].isdigit() or keyword.iskeyword(name):
        name = f"EP_{name}"
    return name


def _render_endpoints(spec: dict) -> tuple[str, int, int]:
    """Render endpoint classes from the OpenAPI specification."""
    paths: dict[str, dict] = spec.get("paths", {})
    by_tag: dict[str, list[str]] = defaultdict(list)

    for path in sorted(paths):
        path_item = paths[path]
        tag = "general"
        for method in HTTP_METHODS:
            op = path_item.get(method)
            if isinstance(op, dict) and op.get("tags"):
                tag = op["tags"][0]
                break
        by_tag[tag].append(path)

    lines: list[str] = [
        '"""Declarative Netskope REST API v2 endpoint definitions using StrEnum.',
        "",
        "Auto-generated from docs/netskope-openapi.json by scripts/generate_endpoints.py.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from enum import StrEnum",
        "",
    ]

    all_classes: list[str] = []
    for tag in sorted(by_tag):
        class_name = tag_to_class_name(tag)
        all_classes.append(class_name)
        lines.append("")
        lines.append(f"class {class_name}(StrEnum):")
        lines.append(f'    """Endpoints for the `{tag}` API domain."""')
        lines.append("")

        seen_names: dict[str, int] = {}
        for path in by_tag[tag]:
            member = path_to_member_name(path, tag)
            if member in seen_names:
                seen_names[member] += 1
                member = f"{member}_{seen_names[member]}"
            else:
                seen_names[member] = 1
            lines.append(f'    {member} = "{path}"')

    lines.append("")
    lines.append("__all__ = [")
    lines.extend(f'    "{cls}",' for cls in sorted(all_classes))
    lines.append("]")
    lines.append("")

    return "\n".join(lines), len(all_classes), sum(len(v) for v in by_tag.values())


def _render_manifest(
    spec: dict,
    generated_files: dict[Path, str],
    *,
    endpoint_classes: int,
    pagination_specs: int,
) -> str:
    """Render source provenance, operation counts, and generated-file hashes."""
    paths = spec.get("paths", {})
    get_operations = sum(isinstance(path_item.get("get"), dict) for path_item in paths.values())
    info = spec.get("info", {})
    manifest = {
        "openapi": spec.get("openapi"),
        "api_version": info.get("version") if isinstance(info, dict) else None,
        "source": "Netskope vendor OpenAPI specification",
        "source_url": None,
        "retrieved_at": None,
        "source_revision": info.get("version") if isinstance(info, dict) else None,
        "source_note": "The OpenAPI version and source hash identify this snapshot; its original retrieval timestamp was not preserved.",
        "source_sha256": hashlib.sha256(SPEC_PATH.read_bytes()).hexdigest(),
        "counts": {
            "paths": len(paths),
            "get_operations": get_operations,
            "endpoint_classes": endpoint_classes,
            "pagination_specs": pagination_specs,
        },
        "generated_files": {
            path.relative_to(ROOT).as_posix(): hashlib.sha256(content.encode("utf-8")).hexdigest()
            for path, content in generated_files.items()
        },
    }
    return json.dumps(manifest, indent=2, sort_keys=True) + "\n"


def _check_without_schema_sources() -> None:
    """Check committed generated-file hashes when the vendor spec is absent."""
    if not MANIFEST_OUT_PATH.is_file():
        raise SystemExit(f"Cannot check generated files without {MANIFEST_OUT_PATH.name}.")

    manifest = json.loads(MANIFEST_OUT_PATH.read_text(encoding="utf-8"))
    expected_hashes = manifest.get("generated_files")
    expected_paths = {
        OUT_PATH.relative_to(ROOT).as_posix(),
        PAGINATION_OUT_PATH.relative_to(ROOT).as_posix(),
    }
    current_hashes = {
        path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
        for path in (OUT_PATH, PAGINATION_OUT_PATH)
        if path.is_file()
    }
    source_hash = manifest.get("source_sha256")
    counts = manifest.get("counts")
    expected_count_names = {"paths", "get_operations", "endpoint_classes", "pagination_specs"}
    if (
        not isinstance(source_hash, str)
        or len(source_hash) != 64
        or not isinstance(counts, dict)
        or set(counts) != expected_count_names
        or any(not isinstance(value, int) or isinstance(value, bool) or value < 0 for value in counts.values())
        or set(expected_hashes or {}) != expected_paths
        or current_hashes != expected_hashes
    ):
        raise SystemExit("Generated endpoint files do not match endpoint_manifest.json.")
    if len(current_hashes) != len(expected_paths):
        raise SystemExit("A generated endpoint file is missing; schema hash verification is incomplete.")
    print("Generated endpoint files match endpoint_manifest.json; vendor schema hash was not recomputed.")


def generate(*, check: bool = False) -> None:
    """Generate endpoint metadata and its manifest, or fail if they are stale."""
    if not SPEC_PATH.is_file():
        if check:
            _check_without_schema_sources()
            return
        raise SystemExit(f"OpenAPI specification not found: {SPEC_PATH}")

    spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
    pagination_content, pagination_count = _render_pagination_specs(spec)
    endpoints_content, endpoint_classes, endpoint_count = _render_endpoints(spec)
    generated_files = {
        OUT_PATH: endpoints_content,
        PAGINATION_OUT_PATH: pagination_content,
    }
    manifest_content = _render_manifest(
        spec,
        generated_files,
        endpoint_classes=endpoint_classes,
        pagination_specs=pagination_count,
    )
    expected_files = {**generated_files, MANIFEST_OUT_PATH: manifest_content}

    if check:
        stale_files = [
            str(path.relative_to(ROOT))
            for path, content in expected_files.items()
            if not path.is_file() or path.read_text(encoding="utf-8") != content
        ]
        if stale_files:
            raise SystemExit(f"Generated endpoint files or manifest are stale: {', '.join(stale_files)}")
        print("Generated endpoint files and endpoint_manifest.json are current.")
        return

    for path, content in expected_files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"Generated {endpoint_classes} StrEnum classes ({endpoint_count} paths) -> {OUT_PATH}")
    print(f"Generated {pagination_count} offset/limit pagination specs -> {PAGINATION_OUT_PATH}")
    print(f"Generated schema provenance manifest -> {MANIFEST_OUT_PATH}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated files or the manifest are stale")
    generate(check=parser.parse_args().check)
