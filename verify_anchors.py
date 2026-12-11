"""Zero-dependency local verifier for PulseLedger public SHA-256 chains."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HASH_GENESIS = "0" * 64
CHAIN_FIELDS = (
    "active_pillars_count",
    "macro_band",
    "macro_score",
    "market",
    "prev_hash",
    "published_at_utc",
    "risk_band",
    "risk_score",
    "seq",
    "trading_date",
)


def verify_chain_file(path: Path) -> tuple[bool, int, str]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    records = payload.get("records", [])
    expected_prev = HASH_GENESIS
    for idx, rec in enumerate(records, start=1):
        if rec.get("seq") != idx or rec.get("prev_hash") != expected_prev:
            return False, idx - 1, f"broken link at seq={rec.get('seq')}"
        body = {k: rec[k] for k in CHAIN_FIELDS}
        canonical = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
        computed = hashlib.sha256(canonical).hexdigest()
        if computed != rec.get("hash_sha256"):
            return False, idx - 1, f"hash mismatch at seq={idx} ({rec.get('trading_date')})"
        expected_prev = computed
    return True, len(records), expected_prev[:16]


def main() -> int:
    chains_dir = Path(__file__).parent / "chains"
    ok_all = True
    for file_path in sorted(chains_dir.glob("*.json")):
        ok, count, tail = verify_chain_file(file_path)
        status = "OK" if ok else "FAIL"
        print(f"[{status}] {file_path.stem}: {count} block(s) | head={tail}...")
        if not ok:
            ok_all = False
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
