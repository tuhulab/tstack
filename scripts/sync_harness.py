#!/usr/bin/env python3
"""Validate tstack skills and sync the portable flat skills/ harness tree.

Usage:
  python3 scripts/sync_harness.py          # validate and regenerate skills/
  python3 scripts/sync_harness.py --check  # validate and verify skills/ is up to date
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE = ROOT / "guide"
SKILLS_OUT = ROOT / "skills"

META_SKILLS: list[tuple[pathlib.Path, str]] = [
    (GUIDE / "tstack-mode" / "SKILL.md", "tstack-mode"),
    (GUIDE / "self-check" / "SKILL.md", "tstack-self-check"),
    (GUIDE / "reflect" / "SKILL.md", "tstack-reflect"),
]

MANIFESTS = [
    ROOT / "plugin.json",
    ROOT / ".cursor-plugin" / "plugin.json",
    ROOT / ".claude-plugin" / "plugin.json",
]

FORBIDDEN_TERMS = re.compile(
    r"\b(SSI|INFIMM|TrueSignal|Roskilde|Rigs|UCloud|Computerome|uGerm|Statens IT|cloud\.sdu\.dk)\b",
    re.IGNORECASE,
)

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def collect_sources() -> list[tuple[pathlib.Path, str]]:
    sources: list[tuple[pathlib.Path, str]] = list(META_SKILLS)
    for path in sorted((GUIDE / "principles").glob("*/SKILL.md")):
        sources.append((path, f"tstack-principle-{path.parent.name}"))
    for path in sorted((GUIDE / "playbooks").glob("*/SKILL.md")):
        sources.append((path, f"tstack-playbook-{path.parent.name}"))
    return sources


def rewrite_frontmatter_name(text: str, exported_name: str) -> str:
    return re.sub(
        r"(?m)^name:\s*.+$",
        f"name: {exported_name}",
        text,
        count=1,
    )


def validate_sources(sources: list[tuple[pathlib.Path, str]]) -> list[str]:
    errors: list[str] = []
    seen_exported: set[str] = set()

    for src, exported in sources:
        rel = src.relative_to(ROOT)
        if not src.exists():
            errors.append(f"{rel}: missing source file")
            continue

        if exported in seen_exported:
            errors.append(f"{rel}: duplicate exported name {exported!r}")
        seen_exported.add(exported)

        if not SLUG_RE.match(exported) or len(exported) > 64:
            errors.append(f"{rel}: invalid exported skill name {exported!r}")

        text = src.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"{rel}: missing YAML frontmatter")
            continue

        fm = m.group(1)
        nm = re.search(r"^name:\s*(.+)$", fm, re.M)
        dm = re.search(r"^description:\s*(.+)$", fm, re.M)
        slug = src.parent.name
        if not nm or nm.group(1).strip() != slug:
            errors.append(
                f"{rel}: frontmatter name {nm.group(1).strip() if nm else None!r} != dir {slug!r}"
            )
        if not dm or not dm.group(1).strip().startswith("Apply when"):
            errors.append(f"{rel}: description must start with 'Apply when'")

        leak = FORBIDDEN_TERMS.search(text)
        if leak:
            errors.append(f"{rel}: contains forbidden private/org term {leak.group(0)!r}")

    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    leak = FORBIDDEN_TERMS.search(readme_text)
    if leak:
        errors.append(f"README.md: contains forbidden private/org term {leak.group(0)!r}")

    principle_slugs = sorted(p.parent.name for p in (GUIDE / "principles").glob("*/SKILL.md"))
    for checker in [GUIDE / "self-check" / "SKILL.md", GUIDE / "tstack-mode" / "SKILL.md"]:
        checker_text = checker.read_text(encoding="utf-8")
        for slug in principle_slugs:
            if f"`{slug}`" not in checker_text:
                errors.append(f"{checker.relative_to(ROOT)}: missing principle `{slug}`")

    playbook_slugs = sorted(p.parent.name for p in (GUIDE / "playbooks").glob("*/SKILL.md"))
    mode_text = (GUIDE / "tstack-mode" / "SKILL.md").read_text(encoding="utf-8")
    for slug in playbook_slugs:
        if f"guide/playbooks/{slug}/SKILL.md" not in mode_text:
            errors.append(
                f"guide/tstack-mode/SKILL.md: missing playbook guide/playbooks/{slug}/SKILL.md"
            )
    for meta_path, _ in META_SKILLS:
        if meta_path.parent.name == "tstack-mode":
            continue
        rel_meta = meta_path.relative_to(ROOT).as_posix()
        if rel_meta not in mode_text:
            errors.append(f"guide/tstack-mode/SKILL.md: missing meta skill {rel_meta}")

    manifest_versions: dict[str, tuple[str, str]] = {}
    for mp in MANIFESTS:
        rel = mp.relative_to(ROOT)
        if not mp.exists():
            errors.append(f"{rel}: missing plugin manifest")
            continue
        try:
            data = json.loads(mp.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: invalid JSON ({exc})")
            continue
        manifest_versions[str(rel)] = (str(data.get("name", "")), str(data.get("version", "")))

    if len(set(manifest_versions.values())) > 1:
        errors.append(f"Manifest name/version mismatch across files: {manifest_versions}")

    return errors


def build_expected_files(sources: list[tuple[pathlib.Path, str]]) -> dict[pathlib.Path, str]:
    expected: dict[pathlib.Path, str] = {}
    for src, exported in sources:
        content = rewrite_frontmatter_name(src.read_text(encoding="utf-8"), exported)
        expected[SKILLS_OUT / exported / "SKILL.md"] = content
    return expected


def sync_skills(expected: dict[pathlib.Path, str]) -> None:
    if SKILLS_OUT.exists():
        shutil.rmtree(SKILLS_OUT)
    for dst, content in expected.items():
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(content, encoding="utf-8")


def check_skills(expected: dict[pathlib.Path, str]) -> list[str]:
    errors: list[str] = []
    if not SKILLS_OUT.exists():
        return ["skills/ directory does not exist; run 'python3 scripts/sync_harness.py'"]

    actual_files = {p for p in SKILLS_OUT.rglob("*") if p.is_file()}
    expected_files = set(expected.keys())

    for extra in sorted(actual_files - expected_files):
        errors.append(f"unexpected file in skills/: {extra.relative_to(ROOT)}")
    for missing in sorted(expected_files - actual_files):
        errors.append(f"missing file in skills/: {missing.relative_to(ROOT)}")
    for path in sorted(expected_files & actual_files):
        if path.read_text(encoding="utf-8") != expected[path]:
            errors.append(f"out-of-date file in skills/: {path.relative_to(ROOT)}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify source skills, manifests, and generated skills/ without writing.",
    )
    args = parser.parse_args()

    sources = collect_sources()
    errors = validate_sources(sources)
    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    expected = build_expected_files(sources)
    if args.check:
        drift = check_skills(expected)
        if drift:
            print("HARNESS DRIFT DETECTED:", file=sys.stderr)
            for err in drift:
                print(f"  - {err}", file=sys.stderr)
            print("Run 'python3 scripts/sync_harness.py' to regenerate skills/.", file=sys.stderr)
            return 1
        print(f"OK: {len(sources)} skills validated and skills/ harness tree is in sync.")
        return 0

    sync_skills(expected)
    print(f"Synced {len(sources)} skills into skills/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
