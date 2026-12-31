"""Tests for generated StrEnum endpoint definitions."""

from __future__ import annotations

import json
from enum import StrEnum
from pathlib import Path

import pytest

import netskope_api
from netskope_api import endpoints

SPEC_PATH = Path(__file__).resolve().parent.parent / "docs" / ".netskope_api_docs" / "netskope-openapi.json"
CORE_PUBLIC_EXPORTS = {
    "DEFAULT_MAX_PAGINATION_PAGES",
    "AuthenticationError",
    "AuthorizationError",
    "BadGatewayError",
    "BadRequestError",
    "ConflictError",
    "GatewayTimeoutError",
    "InternalServerError",
    "NetskopeApiError",
    "NetskopeClient",
    "NetskopeConnectionError",
    "NetskopeTimeoutError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "UnprocessableEntityError",
    "endpoints",
    "to_epoch_time",
}


def test_package_public_exports_are_explicit_and_stable() -> None:
    expected_exports = CORE_PUBLIC_EXPORTS | set(endpoints.__all__)

    assert set(netskope_api.__all__) == expected_exports
    assert len(netskope_api.__all__) == len(expected_exports)
    for name in endpoints.__all__:
        assert getattr(netskope_api, name) is getattr(endpoints, name)


def test_strenum_endpoints_structure() -> None:
    enum_classes = [getattr(endpoints, name) for name in endpoints.__all__]
    assert len(enum_classes) == 52

    actual_paths: set[str] = set()
    for cls in enum_classes:
        assert issubclass(cls, StrEnum)
        for member in cls:
            actual_paths.add(str(member))

    assert len(actual_paths) == 993


def test_endpoint_manifest_records_available_provenance() -> None:
    manifest_path = Path(__file__).resolve().parents[1] / "endpoint_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest["source"] == "Netskope vendor OpenAPI specification"
    assert manifest["source_revision"] == manifest["api_version"]
    assert manifest["retrieved_at"] is None
    assert len(manifest["source_sha256"]) == 64


@pytest.mark.skipif(not SPEC_PATH.is_file(), reason="Local vendor OpenAPI spec excluded from Git repository")
def test_all_openapi_paths_present_in_strenums() -> None:
    with SPEC_PATH.open("r", encoding="utf-8") as f:
        spec = json.load(f)

    expected_paths = set(spec["paths"].keys())
    enum_classes = [getattr(endpoints, name) for name in endpoints.__all__]
    actual_paths = {str(member) for cls in enum_classes for member in cls}
    assert actual_paths == expected_paths
