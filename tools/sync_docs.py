#!/usr/bin/env python3
"""Keep the skills in step with the official Home Assistant documentation.

Subcommands:
  fetch    Sparse-clone the documentation at the locked commit into .cache/.
  render   Strip site markup from the in-scope pages, for reading while authoring.
  index    Generate the card and template function indexes inside the skills.
  lock     Record the commit and blob hash of every in-scope source file.
  drift    Compare the lock with the latest upstream commit.

The documentation checkout is untrusted input: it is only ever read as text.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MAP_FILE = ROOT / "sources" / "map.json"
LOCK_FILE = ROOT / "sources" / "lock.json"
CACHE = ROOT / ".cache"
CHECKOUT = CACHE / "ha-docs"
RENDERED = CACHE / "rendered"
SITE = "https://www.home-assistant.io"


def load_map() -> dict:
    return json.loads(MAP_FILE.read_text(encoding="utf-8"))


def load_lock() -> dict:
    return json.loads(LOCK_FILE.read_text(encoding="utf-8"))


def git(*args: str, cwd: Path = CHECKOUT) -> str:
    result = subprocess.run(
        ["git", "-c", "core.autocrlf=false", "-c", "core.longpaths=true", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return result.stdout


def match(path: str, pattern: str) -> bool:
    """Glob match where `*` never crosses a directory separator."""
    parts, wanted = path.split("/"), pattern.split("/")
    return len(parts) == len(wanted) and all(
        fnmatch.fnmatchcase(part, glob) for part, glob in zip(parts, wanted)
    )


def tree(ref: str = "HEAD") -> dict[str, str]:
    """Map every file path at `ref` to its blob hash."""
    entries = {}
    for line in git("ls-tree", "-r", ref).splitlines():
        meta, path = line.split("\t", 1)
        entries[path] = meta.split()[2]
    return entries


def in_scope(entries: dict[str, str], source_map: dict) -> dict[str, str]:
    patterns = [p for skill in source_map["skills"].values() for p in skill["scope"]]
    return {
        path: sha
        for path, sha in sorted(entries.items())
        if any(match(path, pattern) for pattern in patterns)
    }


def fetch(ref: str | None) -> None:
    source_map = load_map()
    if ref is None:
        ref = load_lock()["commit"] if LOCK_FILE.exists() else source_map["branch"]
    if not (CHECKOUT / ".git").exists():
        CHECKOUT.mkdir(parents=True, exist_ok=True)
        git("init", "-q")
        git("remote", "add", "origin", source_map["repository"])
        git("config", "core.autocrlf", "false")
    git("sparse-checkout", "set", "--no-cone", *source_map["sparse_patterns"])
    git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", ref)
    git("checkout", "-q", "--detach", "FETCH_HEAD")
    print(f"checked out {git('rev-parse', 'HEAD').strip()}")


# --- parsing ---------------------------------------------------------------

FRONT_MATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)


def split_front_matter(text: str) -> tuple[dict, str]:
    found = FRONT_MATTER.match(text)
    if not found:
        return {}, text
    return yaml.safe_load(found.group(1)) or {}, text[found.end() :]


def strip_markup(text: str, includes: Path, depth: int = 0) -> str:
    """Remove the site's Jekyll tags while leaving Jinja examples untouched."""

    def include(found: re.Match) -> str:
        target = includes / found.group(1)
        if depth < 3 and target.is_file():
            return strip_markup(target.read_text(encoding="utf-8"), includes, depth + 1)
        if not found.group(1).startswith("template_functions/"):
            print(f"warning: include not in checkout: {found.group(1)}", file=sys.stderr)
        return ""

    text = re.sub(r"\{%-?\s*include\s+([\w./-]+\.\w+)[^%]*%\}", include, text)
    text = re.sub(r'\{%\s*my\s+\S+[^%]*?title="([^"]*)"[^%]*%\}', r"\1", text)
    text = re.sub(r"\{%\s*my\s+(\S+)[^%]*%\}", r"[\1 page]", text)
    text = re.sub(r'\{%\s*term\s+"?([^"%]+?)"?(?:\s+\S+)?\s*%\}', r"\1", text)
    text = re.sub(r'\{%\s*icon\s+"openmoji:check-mark"\s*%\}', "yes", text)
    text = re.sub(r'\{%\s*icon\s+"openmoji:cross-mark"\s*%\}', "no", text)
    text = re.sub(r"\{%\s*icon\s+[^%]*%\}", "", text)
    text = re.sub(r"\{%\s*(tip|note|important|caution|warning)\b[^%]*%\}", r"**\1:**", text)
    text = re.sub(r'\{%\s*details\s+"?([^"%]*)"?\s*%\}', r"**\1**", text)
    text = re.sub(
        r"\{%\s*end(?:tip|note|important|caution|warning|details|raw|example|configuration)\s*%\}",
        "",
        text,
    )
    text = re.sub(r"\{%\s*(?:raw|example|options_ui)\s*%\}", "", text)
    text = re.sub(r"\{%\s*(?:configuration\b[^%]*|endoptions_ui\s*)%\}", "", text)
    text = re.sub(r"\{%\s*capture\b.*?\{%\s*endcapture\s*%\}", "", text, flags=re.S)
    text = re.sub(r"<p class=['\"]img['\"]>.*?</p>", "", text, flags=re.S)
    text = re.sub(r"<img\b[^>]*>", "", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    return re.sub(r"\n{3,}", "\n\n", text)


def render() -> None:
    sources = in_scope(tree(), load_map())
    includes = CHECKOUT / "source" / "_includes"
    for path in sources:
        meta, body = split_front_matter((CHECKOUT / path).read_text(encoding="utf-8"))
        head = f"# {meta.get('title', Path(path).stem)}\n\n{meta.get('description', '')}\n\n"
        out = RENDERED / Path(path).with_suffix(".md")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(head + strip_markup(body, includes), encoding="utf-8", newline="\n")
    print(f"rendered {len(sources)} files into {RENDERED.relative_to(ROOT)}")


def configuration_keys(body: str) -> list[tuple[str, bool]]:
    """Return (key, required) for the first documented configuration block."""
    found = re.search(r"\{%\s*configuration\b[^%]*%\}(.*?)\{%\s*endconfiguration\s*%\}", body, re.S)
    if not found:
        return []
    keys: list[list] = []
    for line in found.group(1).splitlines():
        top = re.match(r"([A-Za-z_][\w-]*):\s*$", line)
        if top:
            keys.append([top.group(1), False])
        elif keys and re.match(r"  required:\s*true\s*$", line):
            keys[-1][1] = True
    return [(name, required) for name, required in keys]


def cell(value: object) -> str:
    return " ".join(str(value).split()).replace("|", "\\|")


def generated_header(title: str, commit: str, how_to_read: str) -> str:
    return (
        f"# {title}\n\n"
        "<!-- Generated by tools/sync_docs.py index. Do not edit by hand. -->\n\n"
        f"{how_to_read}\n\n"
        f"Documentation commit: `{commit}`.\n"
    )


def card_index(commit: str) -> str:
    rows, other = [], []
    for page in sorted((CHECKOUT / "source" / "_dashboards").glob("*.markdown")):
        meta, body = split_front_matter(page.read_text(encoding="utf-8"))
        keys = configuration_keys(body)
        required = ", ".join(f"`{k}`" for k, r in keys if r) or "-"
        optional = ", ".join(f"`{k}`" for k, r in keys if not r) or "-"
        link = f"[{cell(meta.get('title', page.stem))}]({SITE}/dashboards/{page.stem}/)"
        row = f"| {link} | {cell(meta.get('description', ''))} | {required} | {optional} |"
        (rows if meta.get("type") == "card" else other).append(row)
    table = "| Page | Purpose | Required keys | Optional keys |\n|---|---|---|---|\n"
    text = generated_header(
        "Card index",
        commit,
        "One row per page of the official card documentation. Keys are the top-level "
        "configuration keys of the first configuration block on the page. Open the "
        "linked page for value types, nested keys and examples.",
    )
    text += "\n## Cards\n\n" + table + "\n".join(rows) + "\n"
    if other:
        text += "\n## Views and other pages\n\n" + table + "\n".join(other) + "\n"
    return text


def function_index(commit: str) -> str:
    groups: dict[str, list[str]] = {}
    for page in sorted((CHECKOUT / "source" / "_template_functions").glob("*.markdown")):
        meta, body = split_front_matter(page.read_text(encoding="utf-8"))
        name = meta.get("function_name", page.stem)
        found = re.search(r"```signature\n(.*?)```", body, re.S)
        signature = cell(found.group(1)) if found else name
        signature = signature.replace("( ", "(").replace(", )", ")").replace(" )", ")")
        flags = "/".join(meta.get("available_as") or []) or "-"
        if meta.get("limited") is False:
            flags += ", not in limited templates"
        since = f", since {meta['since']}" if meta.get("since") else ""
        line = (
            f"- [`{name}`]({SITE}/template-functions/{page.stem}/) — "
            f"{cell(meta.get('description', ''))} `{signature}` ({flags}{since})"
        )
        groups.setdefault(str(meta.get("category", "other")), []).append(line)
    text = generated_header(
        "Template function index",
        commit,
        "Every function, filter and test in the official reference, grouped by category. "
        "Search this file for the name or for a word from the description; do not read "
        "it from top to bottom.",
    )
    text += "\n## Categories\n\n" + ", ".join(sorted(groups)) + "\n"
    for category in sorted(groups):
        text += f"\n## {category}\n\n" + "\n".join(groups[category]) + "\n"
    return text


GENERATORS = {"card-index.md": card_index, "function-index.md": function_index}


def build_indexes() -> dict[Path, str]:
    commit = git("rev-parse", "HEAD").strip()
    return {
        ROOT / "skills" / skill / "references" / name: GENERATORS[name](commit)
        for skill, config in load_map()["skills"].items()
        for name in config.get("generated", [])
    }


def index() -> None:
    for path, text in build_indexes().items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT)}")


def lock() -> None:
    commit, date = git("log", "-1", "--format=%H %cI").split()
    data = {
        "commit": commit,
        "committed_at": date,
        "files": in_scope(tree(), load_map()),
    }
    LOCK_FILE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"locked {len(data['files'])} files at {commit}")


# --- drift -----------------------------------------------------------------


def affected(path: str, source_map: dict) -> list[str]:
    hits = [
        f"{skill}/references/{name}"
        for skill, config in source_map["skills"].items()
        for name, patterns in config["references"].items()
        if any(match(path, pattern) for pattern in patterns)
    ]
    return hits or ["(no reference covers this file)"]


def compare(old: dict[str, str], new: dict[str, str], source_map: dict) -> list[tuple[str, str, list[str]]]:
    changes = []
    for path in sorted(old.keys() | new.keys()):
        if old.get(path) == new.get(path):
            continue
        kind = "added" if path not in old else "removed" if path not in new else "changed"
        changes.append((kind, path, affected(path, source_map)))
    return changes


def drift() -> int:
    source_map, locked = load_map(), load_lock()
    if not (CHECKOUT / ".git").exists():
        fetch(None)
    git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", source_map["branch"])
    changes = compare(locked["files"], in_scope(tree("FETCH_HEAD"), source_map), source_map)
    if not changes:
        print("no drift")
        return 0
    print(f"{len(changes)} source file(s) differ from {locked['commit'][:12]}:")
    for kind, path, references in changes:
        print(f"  {kind:8} {path} -> {', '.join(references)}")
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("fetch").add_argument("--ref", help="commit or branch; default: lock")
    for name in ("render", "index", "lock", "drift"):
        commands.add_parser(name)
    args = parser.parse_args(argv)
    if args.command == "fetch":
        fetch(args.ref)
    elif args.command == "drift":
        return drift()
    else:
        {"render": render, "index": index, "lock": lock}[args.command]()
    return 0


if __name__ == "__main__":
    sys.exit(main())
