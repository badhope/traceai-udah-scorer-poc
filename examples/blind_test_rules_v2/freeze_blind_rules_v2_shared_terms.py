#!/usr/bin/env python3
"""freeze_blind_rules_v2_shared_terms.py
Generate blind_test_rules_v2_shared_terms.md with self-referential
content_hash, and write manifest + verify_freeze_shared_terms.py.
"""
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

BODY = """# Next Blind Test Rules v2 — Second T Rule (Shared Terms, Frozen)
Status: frozen.
Purpose: define the second T rule for round 2 (Option B). The baseline
blind_test_rules_v2.md stays unchanged and is scored alongside this file.

## 1. Scope
This file adds one T rule. C1 and C2 are unchanged from
blind_test_rules_v2.md §5 and are not redefined here.

## 2. New T rule — shared terms
T fires when shared_terms < 0.15.

shared_terms = share of the current segment's content terms
(extended=True, top_terms=10, via multilingual.prepare) that also occur,
as a substring, in the comparison segment.

Comparison segment: the nearest earlier segment that is not T.
The first segment cannot be T.

Note: terms from multilingual.prepare are lowercased, while the comparison
segment text keeps its original case. A term that appears only at the start
of a sentence in the comparison segment may not match. This is the
behaviour of shared_terms.py; the threshold 0.15 was chosen with it.

## 3. Missing values
If U, D, or A is unmeasurable, record "unmeasurable" separately.
Do not force a defect label from a failed measurement alone.
If the current segment has no content terms, the T rule abstains.
For the second T rule, unmeasurable is reported separately and does not
suppress T_new when shared_terms is computable.

## 4. Decision order
Baseline (blind_test_rules_v2.md §5): C1 > C2 > T_old > Not defective.
This file (second T rule): C1 > C2 > T_new > Not defective.
Both verdicts are reported side by side. T_new does not replace T_old.
C1 and C2 follow blind_test_rules_v2.md §5.

## 5. Freeze
After posting the hashes, this document cannot be edited.
"""

SHA_LINE_PREFIX = "SHA256 (content, excluding this line): "

def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def to_lf(s: str) -> str:
    return s.replace("\r\n", "\n").replace("\r", "\n")

def main():
    body = to_lf(BODY)
    content_hash = sha256_bytes(body.encode("utf-8"))
    sha_line = SHA_LINE_PREFIX + content_hash + "  "
    lines = body.split("\n")
    status_idx = None
    for i, l in enumerate(lines):
        if l.strip() == "Status: frozen.":
            status_idx = i
            break
    if status_idx is None:
        raise RuntimeError("Status line not found")
    final_lines = lines[:status_idx + 1] + [sha_line] + lines[status_idx + 1:]
    final_doc = "\n".join(final_lines)
    reconstructed = "\n".join(
        [l for l in final_lines if not l.startswith(SHA_LINE_PREFIX)]
    )
    if sha256_bytes(reconstructed.encode("utf-8")) != content_hash:
        raise RuntimeError("Self-consistency check failed")
    file_hash = sha256_bytes(final_doc.encode("utf-8"))
    Path("blind_test_rules_v2_shared_terms.md").write_bytes(final_doc.encode("utf-8"))
    manifest = {
        "file": "blind_test_rules_v2_shared_terms.md",
        "content_hash": content_hash,
        "content_hash_definition": "SHA256 of file with SHA256 line removed; UTF-8; LF",
        "file_hash": file_hash,
        "file_hash_definition": "SHA256 of complete file including SHA256 line",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    Path("blind_test_rules_v2_shared_terms.manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),
        encoding="utf-8", newline="\n",
    )
    verify = '''#!/usr/bin/env python3
import hashlib
from pathlib import Path
CONTENT_HASH_EXPECTED = "''' + content_hash + '''"
FILE_HASH_EXPECTED = "''' + file_hash + '''"
raw = Path("blind_test_rules_v2_shared_terms.md").read_bytes()
file_hash = hashlib.sha256(raw).hexdigest()
lines = raw.decode("utf-8").split("\\n")
lines2 = [l for l in lines if not l.startswith("SHA256 (content, excluding this line): ")]
reconstructed = "\\n".join(lines2).encode("utf-8")
content_hash = hashlib.sha256(reconstructed).hexdigest()
print(f"file_hash    = {file_hash}")
print(f"content_hash = {content_hash}")
if file_hash != FILE_HASH_EXPECTED:
    raise SystemExit("file_hash mismatch")
if content_hash != CONTENT_HASH_EXPECTED:
    raise SystemExit("content_hash mismatch")
print("OK: both hashes match.")
'''
    Path("verify_freeze_shared_terms.py").write_text(verify, encoding="utf-8", newline="\n")
    print("=" * 72)
    print("blind_test_rules_v2_shared_terms.md written")
    print(f"  content_hash : {content_hash}")
    print(f"  file_hash    : {file_hash}")
    print("=" * 72)

if __name__ == "__main__":
    main()
