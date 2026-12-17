#!/usr/bin/env python3
import hashlib
from pathlib import Path
CONTENT_HASH_EXPECTED = "62a322eb36b463c5f16bf7714342c35d8445ba51e0cfab8a973e046f436f1ffd"
FILE_HASH_EXPECTED = "41c56df9b0113953252d61cc2d37a878814b12e512360aec45fc3e86cbc8928d"
raw = Path("blind_test_rules_v2.md").read_bytes()
file_hash = hashlib.sha256(raw).hexdigest()
lines = raw.decode("utf‑8").split("\n")
lines2 = [l for l in lines if not l.startswith("SHA256 (content, excluding this line): ")]
reconstructed = "\n".join(lines2).encode("utf‑8")
content_hash = hashlib.sha256(reconstructed).hexdigest()
print(f"file_hash    = {file_hash}")
print(f"content_hash = {content_hash}")
assert file_hash == FILE_HASH_EXPECTED, "file_hash mismatch"
assert content_hash == CONTENT_HASH_EXPECTED, "content_hash mismatch"
print("OK: both hashes match.")
