"""Read-only check of the research index, topic catalogues and local links.

Run with Python 3 from any directory. Checks direct research documents, dated
evidence directories, Markdown inline links, TeX links and inputs and the project's
guide macros. Excludes the contents of evidence directories and literal
historical paths. No network, builds, mathematical checks or certificate runs.
"""
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
INDEX = RESEARCH / "README.md"
FRONTIER = RESEARCH / "frontier"
MAP = RESEARCH / "overview" / "research-map.tex"
TOPICS = dict(AD="all-domains", AP="almost-polya", CH="circular-holes",
              CS="counterexample-searches", EA="eccentric-annuli",
              EI="early-investigations", FT="finite-tests", GR="general-routes",
              MA="matrix-area", SC="simply-connected")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}-")


def links(path, text):
    if path.suffix == ".md":
        for match in re.finditer(r"\]\((?:<([^>]+)>|([^)\s]+))\)", text):
            yield match.group(1) or match.group(2)
        return
    text = re.sub(r"(?m)^\s*%.*$", "", text)
    for target in re.findall(r"\\(?:href|input)\s*\{([^{}]+)\}", text):
        if not re.search(r"#[1-9]", target):  # Skip template parameters.
            yield target
    if path.name == "research-map.tex":
        for key, stem in re.findall(r"\\([A-Z]{2})\{([^{}]+)\}", text):
            if key in TOPICS:
                yield "../" + TOPICS[key] + "/" + stem + ".tex"
        for topic, stem in re.findall(r"\\lk\{([^{}]+)\}\{([^{}#]+)\}", text):
            yield "../" + topic + "/" + stem + ".tex"
    if path.name in {"argument-audit.tex", "reproduction-guide.tex"}:
        for macro, arg in re.findall(r"\\([fTD])\{([^{}#]+)\}", text):
            yield "../" + arg + "/" if macro == "D" else arg


def main():
    expected = set(RESEARCH.glob("*/*.tex"))
    data = {p for p in RESEARCH.glob("*/*") if DATE.match(p.name) and p.is_dir()}
    topics = {p.parent for p in expected | data} - {FRONTIER, MAP.parent}
    topics.update(RESEARCH / name for name in TOPICS.values())
    catalogues = {folder / "README.md" for folder in topics}
    guides = {ROOT / "README.md", INDEX, ROOT / "lean/README.md",
              MAP, FRONTIER / "active-questions.tex"}
    guides.update(RESEARCH.glob("*/README.md"))
    targets = {}
    errors = []
    count = 0
    for guide in sorted(guides | expected | catalogues):
        source = guide.relative_to(ROOT)
        targets[guide] = set()
        if not guide.is_file():
            errors.append(f"Missing guide {source}")
            continue
        text = guide.read_text(encoding="utf-8")
        for raw in links(guide, text):
            if re.match(r"^[a-zA-Z][\w+.-]*:", raw):
                continue
            name, _, fragment = unquote(raw.replace(r"\_", "_").replace(r"\#", "#")).partition("#")
            target = (guide.parent / name).resolve() if name else guide
            notebook_link = (guide == ROOT / "README.md" and name == "../README.md"
                             and target == ROOT.parent / "README.md" and target.is_file())
            if not target.exists() or (ROOT not in target.parents and not notebook_link):
                errors.append(f"{source} has a missing or external local target {raw}")
            elif fragment and target.suffix == ".md" and target.is_file():
                if f'id="{fragment}"' not in target.read_text(encoding="utf-8"):
                    errors.append(f"{source} links to missing Markdown anchor {raw}")
            elif fragment and target.suffix == ".tex" and target.is_file():
                anchor = r"\\(?:hypertarget|ent|label)\s*\{" + re.escape(fragment) + r"\}"
                if not re.search(anchor, target.read_text(encoding="utf-8")):
                    errors.append(f"{source} links to missing TeX anchor {raw}")
            targets[guide].add(target)
            count += 1
    for path in sorted(expected | data | catalogues):
        in_topic = path.parent in topics and path not in catalogues
        owner = path.parent / "README.md" if in_topic else INDEX
        if path not in targets[owner]:
            errors.append(f"Link {path.relative_to(RESEARCH)} directly in {owner.relative_to(ROOT)}")
        if in_topic and path in expected and path not in targets[MAP]:
            errors.append(f"Add a research map link to {path.relative_to(RESEARCH)}")
    print(f"Checked {len(catalogues)} topic catalogues, {count} local links, "
          f"{len(expected)} research documents and {len(data)} evidence directories.")
    if errors:
        for issue in sorted(set(errors)):
            print(issue)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
