"""The privacy gate catches personal data and the repository contains none.

Samples are assembled from fragments so that this file does not trip the scanner.
"""

from __future__ import annotations

import subprocess

import pytest

import scan_privacy
from conftest import ROOT

AT = "@"
LEAKS = {
    "email": "contact: someone" + AT + "gmail.com",
    "ip-address": "host: 192.168." + "1.20",
    "mac-address": "mac a4:c1:38:" + "12:34:56",
    "zigbee-ieee": "ieee 0x00158d00" + "01abcdef",
    "jwt-token": "eyJ" + "a" * 12 + "." + "b" * 12 + "." + "c" * 12,
    "github-token": "ghp_" + "A1" * 18,
    "api-key": "AKIA" + "ABCDEFGHIJKLMNOP",
    "private-key": "-----BEGIN RSA " + "PRIVATE KEY-----",
    "assigned-secret": "pass" + "word: hunter2hunter2",
    "coordinates": "lati" + "tude: -23.55052",
    "registry-id": "device " + "0123456789abcdef" * 2,
    "remote-url": "https://abcdef123456" + ".ui.nabu.casa",
    "user-path": "C:\\Users\\" + "somebody\\notes",
    "cpf-cnpj": "123.456." + "789-09",
    "phone": "+55 11 " + "91234-5678",
}
HARMLESS = [
    "author@users.noreply.github.com and noreply@anthropic.com and a@example.com",
    "192.0.2.10 and 127.0.0.1 are documentation or loopback addresses",
    "password: !secret mqtt_password",
    "password: REDACTED",
    "released in 2026.8.1 at 04:12:00",
    "light.living_room and sensor.outdoor_temperature",
    "commit " + "a" * 40,
    "Signed-off-by: dependabot[bot] <support@github.com>",
]


@pytest.mark.parametrize("rule", LEAKS)
def test_detects(rule):
    assert rule in {finding.rule for finding in scan_privacy.scan_text("file.md", LEAKS[rule])}


def test_every_rule_has_a_sample():
    assert {name for name, _, _ in scan_privacy.RULES} == set(LEAKS)


@pytest.mark.parametrize("line", HARMLESS)
def test_accepts(line):
    assert scan_privacy.scan_text("file.md", line) == []


def test_report_never_contains_the_matched_value():
    finding = scan_privacy.scan_text("file.md", LEAKS["email"])[0]
    assert "someone" not in str(finding)


def run(cwd, *args):
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    run(tmp_path, "init", "-q")
    run(tmp_path, "config", "user.name", "tester")
    run(tmp_path, "config", "user.email", "tester" + AT + "example.com")
    return tmp_path


def test_denylist_matches_whole_words(repo):
    (repo / scan_privacy.DENYLIST).write_text("# names\nZaphod\n", encoding="utf-8")
    words = scan_privacy.load_denylist(repo)
    assert scan_privacy.scan_text("f", "zaphod's room", words)
    assert not scan_privacy.scan_text("f", "zaphodian", words)


def test_staged_scan_reads_the_index_not_the_working_copy(repo):
    (repo / "note.md").write_text(LEAKS["email"], encoding="utf-8")
    run(repo, "add", "note.md")
    (repo / "note.md").write_text("clean", encoding="utf-8")
    assert scan_privacy.scan_repository(repo, staged=True)
    assert not scan_privacy.scan_repository(repo, staged=False)


def test_binary_files_are_refused(repo):
    (repo / "shot.jpg").write_bytes(b"\xff\xd8\x00\x01")
    assert [f.rule for f in scan_privacy.scan_repository(repo)] == ["binary-file"]


def test_history_flags_personal_commit_addresses(repo):
    run(repo, "-c", "user.email=me" + AT + "gmail.com", "commit", "-q", "--allow-empty", "-m", "x")
    assert "email" in {f.rule for f in scan_privacy.scan_history(repo)}


def test_repository_is_clean():
    findings = scan_privacy.scan_repository(ROOT) + scan_privacy.scan_history(ROOT)
    assert findings == [], "\n".join(f"{f.path}:{f.line}: {f.rule}" for f in findings)


@pytest.mark.parametrize("path", [".privacy-denylist", ".env", ".agents/x", ".cache/x", "evals/results/x", "trigger-evals/results/x", ".playwright-mcp/x"])
def test_sensitive_paths_are_ignored(path):
    assert subprocess.run(["git", "check-ignore", "-q", path], cwd=ROOT).returncode == 0
