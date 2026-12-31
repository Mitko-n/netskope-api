# Netskope API - Documentation Hub

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)
[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)
[![Code Style: Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

Welcome to the documentation suite for **`netskope-api`** — a lightweight, synchronous Python 3.12+ client for the Netskope REST API v2 using domain-grouped `StrEnum` classes.

---

## 🧭 Core Documentation

| Guide | Purpose |
|---|---|
| **[Getting Started](./getting_started.md)** | Installation, `.credentials/config.ini` setup, `to_epoch_time`, and first queries |
| **[API Reference](./api_reference.md)** | Complete reference for `NetskopeClient`, `resolve_path`, `to_epoch_time`, constants, and exceptions |
| **[Architecture](./architecture.md)** | Internal design, Mermaid diagrams, path resolution, retry transport, and error mapping |

---

## 📚 Endpoint & Spec References

| Resource | Purpose |
|---|---|
| **[Endpoints Reference](./endpoints_reference.md)** | Complete catalog of all 52 domain `StrEnum` classes and 993 endpoint constants |
| **[Quickstart Notebook](../examples/quickstart.ipynb)** | Interactive notebook demonstrating endpoint usage, `to_epoch_time`, and `utils_api.print_data` |
| **[Extract Endpoint Schemas Notebook](../examples/extract_endpoint_schemas.ipynb)** | Offline notebook to extract and print OpenAPI parameters, request, and response schemas for all 993 endpoints |

---

## 🔗 Related Resources

- **[Package README](../README.md)**: Overview, feature summary, and quick start
- **[GitHub Profile](https://github.com/Mitko-n)**: More SDK repositories by Dimitar Nikolov
