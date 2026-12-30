"""Mirrors the public PulseLedger chains into this repository. Zero dependencies.

Past records are never rewritten: if the published chain does not extend the one already
stored here, the script stops with an error and changes nothing.
"""

from __future__ import annotations

import json
import sys
import tempfile
import urllib.request
from pathlib import Path

from verify_anchors import verify_chain_file

ROOT = Path(__file__).parent
MARKETS = ("US", "BR", "UK", "EU", "CN", "BTC", "ETH", "CRYPTO25")
OPTIONAL_MARKETS = {"BTC", "ETH", "CRYPTO25"}
SOURCE = "https://pulseledger.io/api/public/verify?market="


def fetch_chain(market: str) -> dict:
    req = urllib.request.Request(SOURCE + market, headers={"User-Agent": "pulseledger-audit-log/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def check_chain(market: str, chain: dict, stored: list[dict]) -> None:
    records = chain["records"]
    if not records or chain["market"] != market or any(r["market"] != market for r in records):
        raise ValueError(f"{market}: unexpected payload")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "chain.json"
        path.write_text(json.dumps(chain), encoding="utf-8")
        ok, _, detail = verify_chain_file(path)
    if not ok:
        raise ValueError(f"{market}: {detail}")
    if records[: len(stored)] != stored:
        raise ValueError(f"{market}: the published chain rewrites records already stored here")


def dump(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def update(root: Path = ROOT, fetch=fetch_chain) -> list[str]:
    """Validates the five chains first; only then writes. Returns the new records, e.g. ["US 2026-12-28"]."""
    chains, stored = {}, {}
    for market in MARKETS:
        file = root / "chains" / f"{market}.json"
        stored[market] = json.loads(file.read_text(encoding="utf-8"))["records"] if file.exists() else []
        chain = fetch(market)
        if not chain.get("records") and market in OPTIONAL_MARKETS and not stored[market]:
            continue
        chains[market] = chain
        check_chain(market, chains[market], stored[market])

    added = []
    for market, chain in chains.items():
        new = chain["records"][len(stored[market]) :]
        for rec in new:
            anchor = {
                "schema": "pulseledger-sha256-anchor/v1",
                **rec,
                "verify_url": SOURCE + market,
                "informational_only": True,
            }
            dump(root / "anchors" / market / f"{rec['trading_date']}.json", anchor)
            added.append(f"{market} {rec['trading_date']}")
        if new:
            dump(root / "chains" / f"{market}.json", chain)
    if added or not (root / "latest.json").exists():
        latest = {m: c["records"][-2:] for m, c in chains.items()}
        dump(root / "latest.json", {"schema": "pulseledger-latest/v1", "informational_only": True, "markets": latest})
    return added


if __name__ == "__main__":
    new_records = update()
    print("New records: " + (", ".join(new_records) or "none"))
    sys.exit(0)
