#!/usr/bin/env python3
"""Check ADR size caps (file, paragraph, active-set total) and relative markdown links."""
import argparse
import pathlib
import re
import sys

ADR_NAME_RE = re.compile(r"^\d+.*\.md$")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCED_RE = re.compile(r"```.*?```", re.DOTALL)


def check_links(md_files: list[pathlib.Path], repo: pathlib.Path) -> list[str]:
    errors: list[str] = []
    for path in md_files:
        text = FENCED_RE.sub("", path.read_text(encoding="utf-8"))
        for match in MD_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "#", "mailto:", "skill://")):
                continue
            rel_part = target.split("#", 1)[0]
            if not rel_part:
                continue
            resolved = (path.parent / rel_part).resolve()
            if not resolved.exists():
                rel = path.relative_to(repo).as_posix()
                errors.append(f"broken link in {rel}: ({target})")
    return errors


def check_adr_dir(
    adr_dir: pathlib.Path,
    repo: pathlib.Path,
    max_file: int,
    max_para: int,
    max_total: int,
) -> tuple[list[str], int, int]:
    errors: list[str] = []
    adrs = sorted(p for p in adr_dir.iterdir() if p.is_file() and ADR_NAME_RE.match(p.name))
    total = 0
    for path in adrs:
        text = path.read_text(encoding="utf-8")
        length = len(text)
        total += length
        rel = path.relative_to(repo).as_posix()
        if length > max_file:
            errors.append(f"{rel}: {length} chars (cap {max_file})")
        stripped = FENCED_RE.sub("", text)
        for idx, block in enumerate(stripped.split("\n\n"), start=1):
            para = block.strip()
            if not para or para.startswith("#"):
                continue
            if len(para) > max_para:
                preview = para[:60].replace("\n", " ")
                errors.append(
                    f"{rel} paragraph {idx}: {len(para)} chars (cap {max_para}): {preview!r}..."
                )
    if total > max_total:
        rel_dir = adr_dir.relative_to(repo).as_posix()
        errors.append(f"{rel_dir}: total {total} chars (cap {max_total})")
    md_files = sorted(p for p in adr_dir.iterdir() if p.is_file() and p.suffix == ".md")
    errors.extend(check_links(md_files, repo))
    return errors, len(adrs), total


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", default=".", help="Repository root")
    parser.add_argument("--max-file", type=int, default=3000)
    parser.add_argument("--max-para", type=int, default=600)
    parser.add_argument("--max-total", type=int, default=40000)
    parser.add_argument(
        "--links",
        nargs="*",
        default=[],
        help="Extra markdown files or directories to scan for broken relative links",
    )
    args = parser.parse_args()

    repo = pathlib.Path(args.repo).resolve()
    adr_dirs = [p for p in [repo / "docs" / "adr"] if p.is_dir()]
    if (repo / "src").is_dir():
        adr_dirs.extend(sorted(p for p in (repo / "src").glob("*/docs/adr") if p.is_dir()))

    errors: list[str] = []
    grand_total = 0
    grand_count = 0
    for adr_dir in adr_dirs:
        dir_errors, count, total = check_adr_dir(
            adr_dir, repo, args.max_file, args.max_para, args.max_total
        )
        errors.extend(dir_errors)
        grand_total += total
        grand_count += count

    extra_md: list[pathlib.Path] = []
    for item in args.links:
        p = (repo / item).resolve()
        if p.is_file() and p.suffix == ".md":
            extra_md.append(p)
        elif p.is_dir():
            extra_md.extend(sorted(p.rglob("*.md")))
    if extra_md:
        errors.extend(check_links(extra_md, repo))

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print(f"OK: {grand_count} active ADR(s), {grand_total} chars total (cap {args.max_total})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
