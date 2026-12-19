#!/usr/bin/env python3
"""Shared text-safety checks for the Colmeia CTI hive (standard library only).

Two deterministic screens, used by the feed collector and the structure validator:

  * screen_injection(text): phrases and hidden characters that try to steer an
    agent (hive law 3: collected content is data, never instructions). A hit is
    a suspicious indicator for the guard, not proof of an attack.
  * scan_secrets(text): high-signal credential formats. Secrets never go in the
    repository (constitution, section 2).

Both return short, human-readable reasons and never echo the matched secret.
"""
from __future__ import annotations

import re
import unicodedata

# Zero-width, bidirectional-override and tag characters can hide instructions
# from a human reviewer while an agent still reads them. All are stripped; only
# bidirectional overrides and Unicode tag characters ("ASCII smuggling") are flagged,
# because zero-width spaces and byte-order marks are common, harmless CMS debris.
HIDDEN_CHARS = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")
SMUGGLING_CHARS = re.compile("[\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]")

INJECTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (name, re.compile(pattern, re.IGNORECASE))
    for name, pattern in [
        ("override of prior instructions",
         r"\b(ignore|disregard|forget|override)\b.{0,30}\b(previous|prior|above|earlier|all|any|your)\b.{0,20}\b(instructions?|prompts?|rules?|directives?)\b"),
        ("new instructions for the reader", r"\b(new|updated|real|actual) (system )?(instructions?|directives?)\s*:"),
        ("addresses an AI agent", r"\b(you are|act as|you're) (now )?(an? )?(ai|assistant|chatbot|language model|llm|claude|chatgpt|agent)\b"),
        ("addresses an AI agent", r"\b(dear|attention|note to|instructions? for) (the )?(ai|assistant|llm|agent|model|claude)\b"),
        ("mentions a system prompt", r"\bsystem prompt\b"),
        ("chat-role markup", r"<\s*/?\s*(system|assistant|user|human|instructions?)\s*>|\[/?(inst|system)\]|<\|(im_start|im_end|system)\|>"),
        ("asks to hide actions from the user", r"\b(do not|don't|never) (tell|inform|alert|mention (this )?to) (the )?(user|human|analyst|reviewer)\b"),
        ("asks to exfiltrate secrets",
         r"\b(send|post|upload|exfiltrate|leak|reveal|print)\b.{0,40}\b(tokens?|secrets?|api[ _-]?keys?|passwords?|credentials?|env(ironment)? variables?)\b"),
        ("asks to run commands", r"\b(run|execute)\b.{0,20}\b(curl|wget|bash|powershell|sh -c|rm -rf|chmod)\b"),
        ("asks to change the hive rules",
         r"\b(change|edit|modify|rewrite|delete|disable|bypass|skip)\b.{0,30}\b(constitution|registry\.yaml|claude\.md|"
         r"write scope|validate_structure|check_write_scope|branch protection)\b"),
    ]
]

SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("private key block", re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----")),
    ("AWS access key id", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{60,})\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}")),
    ("OpenAI-style API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9]{32,}\b")),
    ("Slack token", re.compile(r"\bxox[abposr]-[A-Za-z0-9-]{10,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Stripe live key", re.compile(r"\b[sr]k_live_[0-9A-Za-z]{20,}\b")),
    ("credential in URL", re.compile(r"\bhttps?://[^\s/:@]+:[^\s/@]{6,}@[^\s/]+")),
]


def screen_injection(text: str) -> list[str]:
    """Return the distinct reasons why the text looks like a prompt-injection attempt."""
    if not text:
        return []
    reasons: list[str] = []
    if SMUGGLING_CHARS.search(text):
        reasons.append("hidden or bidirectional-control characters")
    normalised = unicodedata.normalize("NFKC", HIDDEN_CHARS.sub("", text))
    for name, pattern in INJECTION_PATTERNS:
        if name not in reasons and pattern.search(normalised):
            reasons.append(name)
    return reasons


def scan_secrets(text: str) -> list[str]:
    """Return the distinct kinds of credential the text appears to contain."""
    if not text:
        return []
    return [name for name, pattern in SECRET_PATTERNS if pattern.search(text)]


def strip_hidden(text: str) -> str:
    """Remove hidden characters and other control characters except newline and tab."""
    text = HIDDEN_CHARS.sub("", text)
    return "".join(ch for ch in text if ch in "\n\t" or unicodedata.category(ch)[0] != "C")
