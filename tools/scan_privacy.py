#!/usr/bin/env python3
"""Block personal data and secrets from entering the repository (LGPD).

Usage:
  scan_privacy.py              scan every tracked and untracked, non-ignored file
  scan_privacy.py --staged     scan the staged content (used by the pre-commit hook)
  scan_privacy.py --history    also require anonymous author and committer addresses

Private words (names of people, rooms, devices) go in `.privacy-denylist`, one per
line. That file is ignored by git on purpose: the list is itself personal data.

A match is reported by file, line and rule, never by value, so that the report can
be pasted into a CI log or an issue.
"""

from __future__ import annotations

import argparse
import ipaddress
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable, NamedTuple

ROOT = Path(__file__).resolve().parents[1]
DENYLIST = ".privacy-denylist"

# Addresses that can identify nobody.
SAFE_EMAIL_DOMAINS = ("example.com", "example.org", "example.net", "users.noreply.github.com")
# support@github.com signs the commits Dependabot makes.
SAFE_EMAILS = ("noreply@anthropic.com", "noreply@github.com", "support@github.com")
SAFE_NETWORKS = tuple(
    ipaddress.ip_network(block)
    for block in (
        "0.0.0.0/32",
        "127.0.0.0/8",
        "192.0.2.0/24",
        "198.51.100.0/24",
        "203.0.113.0/24",
    )
)
# Files whose long hexadecimal strings are git object hashes.
HASH_FILES = ("sources/lock.json",)


class Finding(NamedTuple):
    path: str
    line: int
    rule: str


def _unsafe_email(match: re.Match) -> bool:
    address = match.group(0).lower()
    domain = address.rsplit("@", 1)[1]
    return address not in SAFE_EMAILS and domain not in SAFE_EMAIL_DOMAINS


def _unsafe_ip(match: re.Match) -> bool:
    try:
        address = ipaddress.ip_address(match.group(0))
    except ValueError:
        return False
    return not any(address in network for network in SAFE_NETWORKS)


def _always(_: re.Match) -> bool:
    return True


RULES = (
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), _unsafe_email),
    ("ip-address", re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])"), _unsafe_ip),
    ("mac-address", re.compile(r"(?<![0-9A-Fa-f:])(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}(?![0-9A-Fa-f:])"), _always),
    ("zigbee-ieee", re.compile(r"\b0x[0-9a-fA-F]{16}\b"), _always),
    ("jwt-token", re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"), _always),
    ("github-token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})"), _always),
    ("api-key", re.compile(r"\b(?:AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{35})"), _always),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), _always),
    (
        "assigned-secret",
        re.compile(
            r"(?i)\b(?:password|passwd|api_?key|access_token|client_secret|webhook_id)\b"
            r"[\"']?\s*[:=]\s*[\"']?(?!REDACTED|CHANGE_ME|!secret|\{\{|<)[A-Za-z0-9/+_.-]{8,}"
        ),
        _always,
    ),
    ("coordinates", re.compile(r"(?i)\b(?:latitude|longitude)\b[\"']?\s*[:=]\s*[\"']?-?\d{1,3}\.\d{3,}"), _always),
    ("registry-id", re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])"), _always),
    ("remote-url", re.compile(r"(?i)\b[a-z0-9-]{4,}\.(?:ui\.nabu\.casa|duckdns\.org)\b"), _always),
    ("user-path", re.compile(r"(?i)(?:[a-z]:[\\/]users[\\/]|/(?:c/)?users/|/home/)(?!<|\{|runner\b|user\b)[a-z0-9._-]+"), _always),
    ("cpf-cnpj", re.compile(r"(?<!\d)(?:\d{3}\.\d{3}\.\d{3}-\d{2}|\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})(?!\d)"), _always),
    ("phone", re.compile(r"(?<![\w+])\+\d{2}[ -]?\(?\d{2,3}\)?[ -]?\d{4,5}[ -]?\d{4}(?!\d)"), _always),
)


def load_denylist(root: Path = ROOT) -> list[re.Pattern]:
    path = root / DENYLIST
    if not path.is_file():
        return []
    words = (line.strip() for line in path.read_text(encoding="utf-8").splitlines())
    return [
        re.compile(rf"(?i)(?<!\w){re.escape(word)}(?!\w)")
        for word in words
        if word and not word.startswith("#")
    ]


def scan_text(path: str, text: str, denylist: Iterable[re.Pattern] = ()) -> list[Finding]:
    findings = []
    for number, line in enumerate(text.splitlines(), 1):
        for rule, pattern, unsafe in RULES:
            if rule == "registry-id" and path in HASH_FILES:
                continue
            if any(unsafe(found) for found in pattern.finditer(line)):
                findings.append(Finding(path, number, rule))
        if any(pattern.search(line) for pattern in denylist):
            findings.append(Finding(path, number, "denylist"))
    return findings


def git(root: Path, *args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True).stdout


def candidate_files(root: Path, staged: bool) -> list[str]:
    if staged:
        output = git(root, "diff", "--cached", "--name-only", "-z", "--diff-filter=ACMR")
    else:
        output = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    return sorted({name for name in output.decode("utf-8").split("\0") if name})


def read_candidate(root: Path, name: str, staged: bool) -> bytes | None:
    if staged:
        return git(root, "show", f":{name}")
    path = root / name
    return path.read_bytes() if path.is_file() else None


def scan_repository(root: Path = ROOT, staged: bool = False) -> list[Finding]:
    denylist = load_denylist(root)
    findings = []
    for name in candidate_files(root, staged):
        findings += scan_text(name, name, denylist)  # file names can leak too
        data = read_candidate(root, name, staged)
        if data is None:
            continue
        if b"\0" in data:
            # Images and archives cannot be inspected, so they are refused.
            findings.append(Finding(name, 0, "binary-file"))
            continue
        findings += scan_text(name, data.decode("utf-8", errors="replace"), denylist)
    return findings


def scan_history(root: Path = ROOT) -> list[Finding]:
    head = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=root, capture_output=True)
    if head.returncode:
        return []
    log = git(root, "log", "--all", "--format=%H%x00%ae%x00%ce%x00%B%x01").decode("utf-8")
    denylist = load_denylist(root)
    findings = []
    for entry in filter(str.strip, log.split("\x01")):
        commit, author, committer, message = entry.strip("\n").split("\0", 3)
        label = f"commit {commit[:12]}"
        for found in scan_text(label, "\n".join((author, committer, message)), denylist):
            findings.append(found)
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--staged", action="store_true", help="scan staged content only")
    parser.add_argument("--history", action="store_true", help="also scan commit metadata")
    args = parser.parse_args(argv)
    findings = scan_repository(ROOT, args.staged)
    if args.history:
        findings += scan_history(ROOT)
    for finding in findings:
        print(f"{finding.path}:{finding.line}: {finding.rule}")
    if findings:
        print(f"privacy scan failed: {len(findings)} finding(s)", file=sys.stderr)
        return 1
    print("privacy scan passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
