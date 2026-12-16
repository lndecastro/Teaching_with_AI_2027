"""Import the shared AI Literacy 2027 modules into the Teaching with AI 2027 book.

Part 1 of Teaching with AI 2027 (AI Foundations) reuses Modules 5 to 9 of the
AI Literacy 2027 Edition without change. To keep one source of truth, the
modules are never edited in this repository. Instead, this script copies them
from a checkout of the AI_Literacy_2027 repository and applies only three
mechanical changes:

1. the "# Module N:" title takes its Teaching with AI number;
2. a note under the "Last reviewed" line identifies the page as a shared module;
3. cross-references to AI Literacy pages that are not part of this book become
   links to the published AI Literacy book.

The figures and downloadable files the modules use are copied as well, and a
manifest records the SHA-256 hash of every source file, so that a later import
shows exactly what changed upstream.

Usage (from the repository root):

    python scripts/import_ail_modules.py PATH/TO/AI_Literacy_2027 [--source-label "main, 2026-12-16"]

After importing, build the book with the strict build and review the diff of
book/ail_*.md before committing.
"""

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
from pathlib import Path

AIL_SITE = "https://lndecastro.github.io/AI_Literacy_2027/"

# (AIL file, AIL module number, TwAI file, TwAI module number, TwAI Practice label)
MODULES = [
    ("responsible_ai.md", 5, "ail_responsible_ai.md", 1, "practice-ethics"),
    ("prompt_engineering.md", 6, "ail_prompt_engineering.md", 2, "practice-prompting"),
    ("context_engineering.md", 8, "ail_context_engineering.md", 3, "practice-context"),
    ("agentic_ai.md", 7, "ail_agentic_ai.md", 4, "practice-agents"),
    ("foundation_models_tools.md", 9, "ail_foundation_models_tools.md", 5, "practice-tools"),
]

# Labels defined in AIL pages that are NOT imported: label -> (page, anchor, display title).
EXTERNAL_LABELS = {
    "intro": ("intro.html", "", "AI Literacy 2027"),
    "getting-started": ("getting_started.html", "", "Getting Started with AI Tools"),
    "module-history": ("ai_history.html", "", "A Brief History of AI"),
    "module-branches": ("ai_branches.html", "", "AI and Its Many Branches"),
    "module-learning": ("machine_learning.html", "", "How Machines Learn"),
    "module-genai": ("generative_ai.html", "", "Generative AI and Large Language Models"),
    "module-cases": ("case_studies.html", "", "Case Studies"),
    "case-agentic": ("case_studies.html", "case-agentic", "Case 6: Auditing a research agent's work"),
    "capstone": ("case_studies.html", "capstone", "The AI Literacy capstone"),
    "landscape-snapshot": ("landscape_snapshot.html", "", "Landscape Snapshot"),
    "responsible-use-checklist-intro": ("intro.html", "responsible-use-checklist-intro", "The responsible-use checklist"),
}

REF_PLAIN = re.compile(r"\{ref\}`([A-Za-z0-9_-]+)`")
REF_TEXT = re.compile(r"\{ref\}`([^`<]+?)\s*<([A-Za-z0-9_-]+)>`")
DEFINED_LABEL = re.compile(r"^\(([A-Za-z0-9_-]+)\)=\s*$", re.MULTILINE)
ASSET = re.compile(r"(?<![A-Za-z0-9_/])((?:images|data)/[A-Za-z0-9_.\-/]+\.[A-Za-z0-9]+)")


def external_url(label):
    page, anchor, _ = EXTERNAL_LABELS[label]
    return AIL_SITE + page + (f"#{anchor}" if anchor else "")


def convert(text, ail_no, twai_no, practice_label, imported_labels):
    def text_ref(m):
        label = m.group(2)
        if label in imported_labels:
            return m.group(0)
        if label not in EXTERNAL_LABELS:
            raise SystemExit(f"Unknown label {label}: add it to EXTERNAL_LABELS")
        return f"[{m.group(1).strip()}]({external_url(label)})"

    def plain_ref(m):
        label = m.group(1)
        if label in imported_labels:
            return m.group(0)
        if label not in EXTERNAL_LABELS:
            raise SystemExit(f"Unknown label {label}: add it to EXTERNAL_LABELS")
        return f"[AI Literacy 2027: {EXTERNAL_LABELS[label][2]}]({external_url(label)})"

    text = REF_TEXT.sub(text_ref, text)
    text = REF_PLAIN.sub(plain_ref, text)

    lines = text.splitlines()
    title_pattern = re.compile(rf"^# Module {ail_no}: ")
    for i, line in enumerate(lines):
        if title_pattern.match(line):
            lines[i] = title_pattern.sub(f"# Module {twai_no}: ", line)
            break
    else:
        raise SystemExit(f"Title line '# Module {ail_no}:' not found")

    for i, line in enumerate(lines):
        if line.startswith("*Last reviewed:"):
            banner = [
                "",
                "```{admonition} Shared module from AI Literacy 2027",
                ":class: note",
                f"This module is Module {ail_no} of the [AI Literacy 2027 Edition]({AIL_SITE}). "
                "It appears here without change, except for its module number and for links to AI Literacy "
                "pages that are not part of this book. Where the text mentions \"this program\", its hours or "
                "its capstone, it refers to AI Literacy 2027. "
                "Participants who completed this module in AI Literacy 2027 skip it and complete only its "
                f"TwAI Practice page, {{ref}}`{practice_label}`.",
                "```",
            ]
            lines[i + 1:i + 1] = banner
            break
    else:
        raise SystemExit("'*Last reviewed:' line not found")

    return "\n".join(lines) + "\n"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ail_repo", type=Path, help="Path to a checkout of the AI_Literacy_2027 repository")
    parser.add_argument("--source-label", default="", help="Commit, tag or date of the AIL source")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    target = repo_root / "book"
    source = args.ail_repo.resolve() / "book"
    if not source.is_dir():
        raise SystemExit(f"{source} is not a directory")

    texts = {ail: (source / ail).read_text(encoding="utf-8") for ail, *_ in MODULES}
    imported_labels = set()
    for text in texts.values():
        imported_labels.update(DEFINED_LABEL.findall(text))

    manifest = {
        "source_repository": "https://github.com/lndecastro/AI_Literacy_2027",
        "source_label": args.source_label,
        "imported_on": dt.date.today().isoformat(),
        "modules": [],
        "assets": [],
    }
    assets = set()
    for ail, ail_no, twai, twai_no, practice in MODULES:
        converted = convert(texts[ail], ail_no, twai_no, practice, imported_labels)
        (target / twai).write_text(converted, encoding="utf-8")
        assets.update(ASSET.findall(texts[ail]))
        manifest["modules"].append({
            "ail_file": ail, "ail_module": ail_no, "twai_file": twai, "twai_module": twai_no,
            "sha256": sha256(source / ail),
        })

    for rel in sorted(assets):
        src = source / rel
        if not src.is_file():
            raise SystemExit(f"Asset {rel} not found in the AIL book")
        dst = target / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        manifest["assets"].append({"path": rel, "sha256": sha256(src)})

    (repo_root / "scripts" / "ail_import_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Imported {len(MODULES)} modules and {len(assets)} assets from {source}")


if __name__ == "__main__":
    main()
