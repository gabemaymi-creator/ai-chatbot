"""PII detection and redaction helpers to enforce privacy defaults."""

from __future__ import annotations

import hashlib
import re
from typing import List

EMAIL_RE = re.compile(r"[\w\.\-\+]+@[\w\-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(\+?\d[\d\s\-]{7,}\d)")


def detect_pii(text: str) -> List[str]:
    hits = []
    if EMAIL_RE.search(text):
        hits.append("email")
    if PHONE_RE.search(text):
        hits.append("phone")
    return hits


def redact_pii(text: str) -> str:
    masked = EMAIL_RE.sub("[redacted-email]", text)
    masked = PHONE_RE.sub("[redacted-phone]", masked)
    return masked


def hash_pii(value: str) -> str:
    """One-way hash for storing contact hints without raw values."""
    return hashlib.sha256(value.encode("utf-8")).hexdigest()
