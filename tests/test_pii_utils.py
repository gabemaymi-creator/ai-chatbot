from src.actions.pii_utils import detect_pii, redact_pii, hash_pii


def test_detect_pii():
    hits = detect_pii("Email me at alex@example.com or +1 555 123 4567")
    assert "email" in hits
    assert "phone" in hits


def test_redact_pii():
    text = redact_pii("Call me at +1 555 123 4567")
    assert "redacted-phone" in text


def test_hash_pii_stable():
    assert hash_pii("abc") == hash_pii("abc")
