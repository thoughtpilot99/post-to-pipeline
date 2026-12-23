"""Builds the file you upload to ChatGPT from the pages people read on GitHub.

    python tools/build.py

Writes knowledge/run-this-post.md (the method and the 5 kinds of post). Edit method.md and the files in kinds/, never the built file.
Also checks every file for em dashes, ColdIQ mentions, broken links, missing sections, and the size limit of a custom GPT."""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read().strip()

def kind(path):
    t = read(os.path.relpath(path, ROOT))
    t = re.sub(r"\n## (Try it|Example \(made-up company\))\n.*?(?=\n## |\Z)", "\n", t, flags=re.S)  # samples are for GitHub readers; keep made-up facts away from ChatGPT
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"^# ", "## ", t.replace("\n## ", "\n### ")))

kinds = sorted(glob.glob(os.path.join(ROOT, "kinds", "0[1-5]-*.md")))
open(os.path.join(ROOT, "knowledge", "run-this-post.md"), "w", encoding="utf-8", newline="\n").write(
    "<!-- Built by tools/build.py from method.md and the kinds folder. Edit those files, not this one. -->\n\n"
    + read("method.md") + "\n\n---\n\n# The 5 kinds of post\n\n" + "\n\n---\n\n".join(kind(k) for k in kinds) + "\n")

problems = []
for f in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True):
    t = open(f, encoding="utf-8").read(); name = os.path.relpath(f, ROOT)
    if "\u2014" in t: problems.append(f"{name}: em dash")
    if re.search(r"coldiq", t, re.I): problems.append(f"{name}: mentions ColdIQ")
    for link in re.findall(r"\]\(([^)#]+\.(?:md|png))\)", t):
        if not link.startswith("http") and not os.path.exists(os.path.join(os.path.dirname(f), link)):
            problems.append(f"{name}: broken link {link}")
for k in kinds:
    t = read(os.path.relpath(k, ROOT))
    for part in ["## Say this", "## What you get back", "**The campaign", "**The content", "**The execution plan", "## What good looks like", "## Try it", "## Example (made-up company)"]:
        if part not in t: problems.append(f"{os.path.relpath(k, ROOT)}: missing '{part}'")
instr = read("setup/project-instructions.md").split("---", 1)[1]
if len(instr) > 8000: problems.append(f"project instructions are {len(instr)} characters; custom GPTs allow 8,000")
print(f"built knowledge/run-this-post.md ({len(kinds)} kinds); instructions {len(instr)} characters")
print("\n".join(problems) if problems else "checks passed")
sys.exit(1 if problems else 0)
