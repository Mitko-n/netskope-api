"""Automated checks for Markdown links/anchors and example notebook hygiene."""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path

from netskope_api import NetskopeClient, endpoints

REPO_ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
_VALID_CLIENT_METHODS = {attr for attr in dir(NetskopeClient) if not attr.startswith("_")}


def _github_heading_slug(raw_heading: str) -> str:
    """Compute a GitHub-style Markdown heading slug preserving '--' from removed punctuation."""
    text = re.sub(r"<[^>]+>", "", raw_heading).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return text.replace(" ", "-")


def _collect_anchors(md_path: Path) -> set[str]:
    content = md_path.read_text(encoding="utf-8")
    anchors = set(re.findall(r'<a\s+id="([^"]+)"', content))
    for line in content.splitlines():
        match = re.match(r"^#{1,6}\s+(.*)$", line)
        if match:
            slug = _github_heading_slug(match.group(1))
            if slug:
                anchors.add(slug)
    return anchors


def test_markdown_links_and_anchors_are_valid() -> None:
    md_files = [REPO_ROOT / "README.md", *sorted((REPO_ROOT / "docs").glob("*.md"))]
    anchor_cache = {path.resolve(): _collect_anchors(path) for path in md_files}
    broken: list[str] = []

    for md_file in md_files:
        for lineno, line in enumerate(md_file.read_text(encoding="utf-8").splitlines(), 1):
            for match in LINK_RE.finditer(line):
                target = match.group(1)
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if "#" in target:
                    path_part, anchor = target.split("#", 1)
                else:
                    path_part, anchor = target, ""
                resolved = (md_file.parent / path_part).resolve() if path_part else md_file.resolve()
                if path_part and not resolved.exists():
                    broken.append(f"{md_file.relative_to(REPO_ROOT)}:{lineno} -> missing file {target}")
                elif anchor and resolved in anchor_cache and anchor not in anchor_cache[resolved]:
                    broken.append(f"{md_file.relative_to(REPO_ROOT)}:{lineno} -> missing anchor {target}")

    assert not broken, "Broken markdown links/anchors:\n" + "\n".join(broken)


def test_example_notebooks_are_clean_and_valid() -> None:
    valid_enums = {name: getattr(endpoints, name) for name in endpoints.__all__}
    issues: list[str] = []
    notebooks = sorted((REPO_ROOT / "examples").glob("*.ipynb"))
    assert notebooks, "Expected example notebooks under examples/"

    for nb_path in notebooks:
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        for idx, cell in enumerate(nb.get("cells", [])):
            if cell.get("cell_type") != "code":
                continue
            if cell.get("execution_count") is not None or cell.get("outputs"):
                issues.append(f"{nb_path.name}:cell {idx} has non-empty execution_count or outputs")
            src = "".join(cell.get("source", []))
            cleaned = "\n".join(line for line in src.splitlines() if not line.lstrip().startswith(("%", "!")))
            tree = ast.parse(cleaned, filename=f"{nb_path.name}#cell-{idx}")
            for node in ast.walk(tree):
                if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
                    cls = valid_enums.get(node.value.id)
                    if cls is not None and not hasattr(cls, node.attr):
                        issues.append(f"{nb_path.name}#cell-{idx}: unknown enum member {node.value.id}.{node.attr}")
                if (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == "client"
                    and node.func.attr not in _VALID_CLIENT_METHODS
                ):
                    issues.append(f"{nb_path.name}#cell-{idx}: unknown client method client.{node.func.attr}()")

    assert not issues, "Example notebook issues:\n" + "\n".join(issues)
