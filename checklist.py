#!/usr/bin/env python3
"""Genesis Card onboarding checklist validator (CRIPTOGRAFIA).

Validates a JSON checklist for family/company Genesis Card setup. It checks
that every required safety step is acknowledged and — critically — refuses
checklists that contain anything that looks like a real private key or seed
phrase. Never put a real private key in a checklist file.

Usage:
    python3 checklist.py examples/sample-checklist.json

Exit codes: 0 = complete & safe, 1 = incomplete/invalid, 2 = usage/IO error.
No dependencies; Python 3.9+.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

# Required boolean steps. Keep in sync with checklist.html.
REQUIRED_STEPS = [
    "seal_inspected_intact",
    "safety_rules_read",
    "address_verified",
    "watch_only_added",
    "test_amount_sent",
    "test_amount_received_back",
    "storage_location_chosen",
    "trusted_person_informed",
    "understands_no_return_after_seal_opened",
    "understands_self_custody_no_key_recovery",
]

# Optional steps: reported, but do not block completion.
OPTIONAL_STEPS = [
    "setup_call_booked",
    "company_second_approver_named",
]

# Patterns that must NEVER appear in a checklist file. A 64-hex-char string is
# private-key-shaped; we reject it outright rather than guess.
PRIVATE_KEY_RE = re.compile(r"\b(?:0x)?[0-9a-fA-F]{64}\b")
SEED_PHRASE_HINT_RE = re.compile(r"\b(seed phrase|mnemonic)\s*[:=]", re.IGNORECASE)

# Base58 runs long enough to be a WIF key (51-52 chars) or an extended
# private key (111 chars). Each is confirmed with its Base58Check checksum,
# so ordinary text and public addresses do not trip it.
_B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_RUN_RE = re.compile(r"[1-9A-HJ-NP-Za-km-z]{50,112}")
# Version bytes of BIP32 extended *private* keys: xprv tprv yprv uprv zprv vprv.
XPRV_VERSIONS = {bytes.fromhex(v) for v in
                 ("0488ade4", "04358394", "049d7878", "044a4e28", "04b2430c", "045f18bc")}
# BIP39 mnemonics: 12-24 lowercase words of 3-8 letters (the wordlist's range).
SEED_WORD_COUNTS = {12, 15, 18, 21, 24}
SEED_WORD_RE = re.compile(r"[a-z]{3,8}")


def _b58check_decode(text: str) -> bytes | None:
    num = 0
    for char in text:
        num = num * 58 + _B58.index(char)
    raw = num.to_bytes((num.bit_length() + 7) // 8, "big")
    raw = b"\x00" * (len(text) - len(text.lstrip("1"))) + raw
    payload, checksum = raw[:-4], raw[-4:]
    if len(raw) < 5 or hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4] != checksum:
        return None
    return payload


def _secret_kind(text: str) -> str | None:
    """Name the kind of key material found in one string, or None."""
    for run in B58_RUN_RE.findall(text):
        payload = _b58check_decode(run)
        if payload is None:
            continue
        if payload[:1] in (b"\x80", b"\xef") and len(payload) in (33, 34):
            return "a WIF private key"
        if len(payload) == 78 and payload[:4] in XPRV_VERSIONS:
            return "an extended private key (xprv)"
    words = text.split()
    if len(words) in SEED_WORD_COUNTS and all(SEED_WORD_RE.fullmatch(w) for w in words):
        return "a seed phrase (12-24 lowercase words)"
    return None


def _strings(value) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for k, v in value.items() for s in (_strings(k) + _strings(v))]
    if isinstance(value, list):
        return [s for item in value for s in _strings(item)]
    return []


def validate(data: dict) -> list[str]:
    """Return a list of problems; empty list means the checklist passes."""
    problems: list[str] = []

    if not isinstance(data, dict):
        return ["checklist root must be a JSON object"]

    raw = json.dumps(data)
    if PRIVATE_KEY_RE.search(raw):
        problems.append(
            "REFUSED: a 64-hex-character value looks like a private key. "
            "Remove it — never store a private key in a file."
        )
    if SEED_PHRASE_HINT_RE.search(raw):
        problems.append(
            "REFUSED: checklist appears to contain a seed phrase / mnemonic. "
            "Remove it — never store it in a file."
        )

    for kind in sorted({k for k in map(_secret_kind, _strings(data)) if k}):
        problems.append(
            f"REFUSED: checklist appears to contain {kind}. "
            "Remove it — never store key material in a file."
        )

    holder = data.get("holder")
    if not isinstance(holder, str) or not holder.strip():
        problems.append("holder: missing or empty (use a name or role, e.g. 'family' / 'company treasury')")

    context = data.get("context")
    if context not in ("family", "company", "personal"):
        problems.append("context: must be one of 'family', 'company', 'personal'")

    steps = data.get("steps")
    if not isinstance(steps, dict):
        problems.append("steps: missing or not an object")
        return problems

    for step in REQUIRED_STEPS:
        value = steps.get(step)
        if value is not True:
            problems.append(f"steps.{step}: not completed (must be true)")

    for step in steps:
        if step not in REQUIRED_STEPS and step not in OPTIONAL_STEPS:
            problems.append(f"steps.{step}: unknown step (typo? remove or rename)")

    # Company custody should name a second approver (optional for others).
    if context == "company" and steps.get("company_second_approver_named") is not True:
        problems.append(
            "steps.company_second_approver_named: required for company context"
        )

    return problems


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[-4], file=sys.stderr)
        print("usage: python3 checklist.py <checklist.json>", file=sys.stderr)
        return 2

    path = Path(argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: cannot read checklist {path}: {exc}", file=sys.stderr)
        return 2

    problems = validate(data)
    if problems:
        print(f"✗ Checklist INCOMPLETE / UNSAFE ({len(problems)} problem(s)):")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print("✓ Checklist complete: all required Genesis Card safety steps acknowledged.")
    print("  Reminder: Marco / CRIPTOGRAFIA do not hold your keys — self-custody, no recovery.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
