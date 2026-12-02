"""Throwaway: check every link inside installed (junction-flat) skills."""
import os
import re
import sys

ROOT = r"C:\Users\vadash\.agents\skills"

BACKTICK = re.compile(r"`([^`]+)`")
MDLINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
SKILL_PROTO = re.compile(r"skill://([A-Za-z0-9_-]+(?:/[A-Za-z0-9_./-]+)?)")
SLASH_SKILL = re.compile(r"/skill:([A-Za-z0-9_-]+)")
MD_TOKEN = re.compile(r"([\w./-]+\.md)\b")
FENCED = re.compile(r"```.*?```", re.DOTALL)


def skill_exists(name):
    base = name.split("/")[0]
    return os.path.isfile(os.path.join(ROOT, base, "SKILL.md"))


def rel_exists(from_dir, skill_dir, rel):
    cands = [os.path.normpath(os.path.join(from_dir, rel))]
    if os.path.normpath(from_dir) != os.path.normpath(skill_dir):
        cands.append(os.path.normpath(os.path.join(skill_dir, rel)))
    return any(os.path.exists(p) for p in cands), cands[0]


def is_runtime_state(rel):
    return any(s.startswith(".") and s not in (".", "..")
               for s in rel.replace("\\", "/").split("/"))


def main():
    problems, checked = [], 0
    skills = sorted(d for d in os.listdir(ROOT)
                    if os.path.isdir(os.path.join(ROOT, d)))
    for skill in skills:
        sdir = os.path.join(ROOT, skill)
        for dp, _, fns in os.walk(sdir):
            # do not descend into junctioned subdirs (avoid loops); files only
            for fn in sorted(fns):
                if not fn.endswith(".md"):
                    continue
                fp = os.path.join(dp, fn)
                try:
                    text = open(fp, encoding="utf-8").read()
                except OSError as e:
                    problems.append((fp, "", f"unreadable: {e}"))
                    continue
                rel = os.path.relpath(fp, ROOT)
                text = FENCED.sub("", text)
                for m in SKILL_PROTO.finditer(text):
                    checked += 1
                    if not skill_exists(m.group(1)):
                        problems.append((rel, m.group(0), "no skill dir"))
                for m in SLASH_SKILL.finditer(text):
                    checked += 1
                    if not skill_exists(m.group(1)):
                        problems.append((rel, m.group(0), "no skill dir"))
                for m in MDLINK.finditer(text):
                    t = m.group(1).split("#")[0].strip()
                    if not t or t.startswith(("http://", "https://", "mailto:", "#")):
                        continue
                    if t.startswith("skill://"):
                        continue  # counted above
                    if t.startswith("//"):  # skills-root absolute: //<skill>/path
                        checked += 1
                        target = os.path.normpath(os.path.join(ROOT, t.lstrip("/")))
                        if not os.path.exists(target):
                            problems.append((rel, t, f"missing -> {target}"))
                        continue
                    if t.startswith("/") and len(t.split("/")) > 2:  # /<skill>/path
                        checked += 1
                        target = os.path.normpath(os.path.join(ROOT, t.lstrip("/")))
                        if not os.path.exists(target):
                            problems.append((rel, t, f"missing -> {target}"))
                        continue
                    if not t.startswith("."):
                        continue  # bare names (GLOSSARY.md, docs/...) = project files
                    if is_runtime_state(t):
                        continue  # dot-dirs (.out-of-scope/, .impeccable/) = runtime state
                    checked += 1
                    ok, res = rel_exists(dp, sdir, t)
                    if not ok:
                        problems.append((rel, t, f"missing -> {res}"))
                for m in BACKTICK.finditer(text):
                    mt = MD_TOKEN.search(m.group(1))
                    if not mt:
                        continue
                    t = mt.group(1)
                    if not t.startswith(".") or is_runtime_state(t):
                        continue
                    checked += 1
                    ok, res = rel_exists(dp, sdir, t)
                    if not ok:
                        problems.append((rel, t, f"missing -> {res}"))
    print(f"skills: {len(skills)}  links checked: {checked}  broken: {len(problems)}")
    for fp, link, why in problems:
        print(f"BROKEN {fp}  [{link}]  {why}")
    return 1 if problems else 0


sys.exit(main())
