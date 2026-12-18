"""Offline automated tests for the Local LLM for Healthcare Workers guide.

Checks file presence, word counts, no placeholder/stub content, working local
links, license copyright line, README usage section, and privacy disclaimers.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
MANUAL_DIR = ROOT / "manual"
SITE_DIR = ROOT / "site"

MARKDOWN_LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
HTML_LINK = re.compile(r'href=["\']([^"\']+)["\']')
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"xox[pb]-[A-Za-z0-9\-]{20,}"),
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    re.compile(r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*\S+"),
]
PLACEHOLDER_WORDS = ["todo", "fixme", "placeholder", "lorem", "stub", "tbd"]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def list_files(directory: Path, pattern: str):
    return sorted(directory.glob(pattern))


def test_required_files_exist():
    assert (ROOT / "idea.md").is_file()
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "LICENSE").is_file()
    assert (ROOT / "STATUS.md").is_file()
    assert len(list_files(MANUAL_DIR, "*.md")) >= 3
    assert len(list_files(SITE_DIR, "*.html")) >= 3


def test_word_count_meets_minimum():
    total = 0
    for md in list_files(MANUAL_DIR, "*.md"):
        text = read_text(md)
        # Remove fenced code blocks so instructions are not inflated artificially.
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        total += len(text.split())
    assert total >= 3000, f"Manual has {total} words; need 3000+"


def test_no_placeholder_or_stub_content():
    files = list_files(ROOT, "**/*")
    for path in files:
        if path.is_dir() or path.name == ".git" or path == ROOT / "tests" / "test_site.py":
            continue
        if any(part.startswith(".") for part in path.parts) or "__pycache__" in path.parts:
            continue
        if path.suffix in {".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf", ".zip"}:
            continue
        try:
            text = read_text(path)
        except (OSError, UnicodeDecodeError):
            continue
        lowered = text.lower()
        for word in PLACEHOLDER_WORDS:
            assert word not in lowered, f"Placeholder word '{word}' found in {path}"
        for pattern in SECRET_PATTERNS:
            assert not pattern.search(text), f"Possible secret found in {path}"


def test_idea_verdict_is_build():
    lines = read_text(ROOT / "idea.md").strip().splitlines()
    assert lines[-1].strip() == "VERDICT: BUILD"


def test_manual_links_resolve_locally():
    for md in list_files(MANUAL_DIR, "*.md"):
        text = read_text(md)
        for _label, target in MARKDOWN_LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            target = target.split("#")[0]
            if not target:
                continue
            resolved = (md.parent / target).resolve()
            assert resolved.is_file(), f"Broken link {target!r} in {md.name}"


def test_html_links_resolve_locally():
    for html in list_files(SITE_DIR, "*.html"):
        text = read_text(html)
        for target in HTML_LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#")[0]
            if not target:
                continue
            resolved = (html.parent / target).resolve()
            assert resolved.is_file(), f"Broken link {target!r} in {html.name}"


def test_license_copyright_line():
    text = read_text(ROOT / "LICENSE")
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text


def test_readme_usage_section():
    text = read_text(ROOT / "README.md")
    assert re.search(r"^##\s*Usage", text, re.MULTILINE), "README needs a Usage section"
    for command in ["ollama --version", "ollama pull llama3.1:8b", "ollama run llama3.1:8b", "python3 -m pytest tests/"]:
        assert command in text, f"Usage section missing command: {command}"
    assert "Asdale Dynamics, LLC" in text


def test_credit_in_readme():
    text = read_text(ROOT / "README.md")
    assert "Dylan Asdale" in text
    assert "Asdale Dynamics, LLC" in text


def test_privacy_disclaimers_present():
    combined = ""
    for md in list_files(MANUAL_DIR, "*.md"):
        combined += read_text(md).lower()
    assert "education only" in combined
    assert "no medical advice" in combined
    assert "no patient data" in combined or "never with patient data" in combined.replace("never ", "")
