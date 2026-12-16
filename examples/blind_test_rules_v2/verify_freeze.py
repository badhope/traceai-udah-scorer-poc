#!/usr/bin/env python3
import hashlib
from pathlib import Path
CONTENT_HASH_EXPECTED = "0eb335ea60938605803d414994b3fee9d10afddcc138b980a74981261c121166"
FILE_HASH_EXPECTED = "120c70a2e6b925ceb7fe10c86806b68bcde1b9171a09880584a3c53af1d737c4"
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
