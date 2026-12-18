#!/usr/bin/env python3
import hashlib
from pathlib import Path
CONTENT_HASH_EXPECTED = "75a8061d50bfc9111ce6e945e2f9464d1bb4158a0de152c169ddbd3876fb4446"
FILE_HASH_EXPECTED = "882ff7aa7ae8edbdfefba9f7ede8e13fe0a16979bb5823687996fcc772715138"
raw = Path("blind_test_rules_v2_shared_terms.md").read_bytes()
file_hash = hashlib.sha256(raw).hexdigest()
lines = raw.decode("utf-8").split("\n")
lines2 = [l for l in lines if not l.startswith("SHA256 (content, excluding this line): ")]
reconstructed = "\n".join(lines2).encode("utf-8")
content_hash = hashlib.sha256(reconstructed).hexdigest()
print(f"file_hash    = {file_hash}")
print(f"content_hash = {content_hash}")
if file_hash != FILE_HASH_EXPECTED:
    raise SystemExit("file_hash mismatch")
if content_hash != CONTENT_HASH_EXPECTED:
    raise SystemExit("content_hash mismatch")
print("OK: both hashes match.")
