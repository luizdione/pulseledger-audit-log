# PulseLedger — Public SHA-256 Pre-Market Audit Anchor Log

Official independent cryptographic timestamp witness for **PulseLedger** ([pulseledger.io](https://pulseledger.io) · [pulseledger.uk](https://pulseledger.uk)).

## Purpose
PulseLedger seals its 0–100 **Volatility & Tail-Risk Thermometer** and **Macro / Macro-Liquidity Pressure** readings into an append-only SHA-256 hash chain across **8 OOS-validated markets**:
- **5 Real-Economy Global Markets (`US | BR | UK | EU | CN`):** sealed every business day prior to market open (`12:00 UTC`, retry `12:40 UTC`).
- **3 Cryptocurrency 24/7 Markets (`BTC | ETH | CRYPTO25` ex-stablecoins & wrapped):** sealed every calendar day at UTC rollover (`00:15 UTC`, retry `00:45 UTC`).

This repository serves exclusively as an independent, read-only public mirror of those cryptographic hashes (`anchors/<MARKET>/<YYYY-MM-DD>.json` and `chains/<MARKET>.json`), making retroactive editing or look-ahead tampering mathematically impossible.

## Anchored Global Markets (8)
| Directory | Market | Benchmark | Public & Commercial-Safe Sources |
|---|---|---|---|
| `anchors/US/` | United States | S&P 500 | Federal Reserve (STLFSI4, NFCI, H.15, H.10, EFFR), EIA, BLS |
| `anchors/BR/` | Brazil | IBOV / B3 | BCB SGS (PTAX, Selic), IBGE (IPCA), Fed Global |
| `anchors/UK/` | United Kingdom | FTSE 100 | Bank of England (SONIA), UK ONS (CPI `D7G7`), Fed H.10 |
| `anchors/EU/` | Eurozone | EURO STOXX 50 | ECB (`ECBDFR`), Eurostat (`HICP`), Fed H.10 |
| `anchors/CN/` | China / HK | Hang Seng | Fed H.10 (`DEXCHUS`), China 3M Interbank, Fed Global |
| `anchors/BTC/` | Bitcoin (24/7) | BTC / USDT | Fed Net Liquidity (`WALCL-WTREGEN-RRPONTSYD`), FRED, DefiLlama, Binance Public Data Vision, Deribit DVOL |
| `anchors/ETH/` | Ethereum (24/7) | ETH / USDT | Fed Net Liquidity, FRED, DefiLlama (Stablecoins + TVL), Binance Public Data Vision, Deribit DVOL |
| `anchors/CRYPTO25/` | Top-25 Ex-Stables (24/7) | Cap-Weighted 20% Cap | Top-25 crypto ex-stablecoins/wrapped (`ALT23` auxiliary), FRED, DefiLlama, CoinGecko, Binance Public Data Vision |

## How It Is Updated
A scheduled workflow ([`update-log.yml`](.github/workflows/update-log.yml)) copies the new records every day after the `00:15 UTC` Crypto 24/7 seal and on weekdays after the `12:00 UTC` Real-Economy seal. It checks the whole chain first and stops without writing if a published record differs from one already stored here. `latest.json` holds the last two records of each market.

The commit date shows when each record was copied. The copy was not running between 2026-12-11 and 2026-12-24, so the records of that period were added together on 2026-12-25 (UTC). The readings of 2026-12-14 to 2026-12-24 were computed with outdated input data and are kept here exactly as published.

## Independent Verification (Zero Trust)
Every record commits to `prev_hash` (starting from 64 zeros) and computes `hash_sha256` over sorted-key canonical JSON (`separators=(",", ":")`) of the 10 public ledger fields.

Verify all anchored chains locally in 1 second (Python 3.9+, zero dependencies):

```bash
python verify_anchors.py
```

Or click **Verify Full Chain in Browser** directly at [https://pulseledger.io](https://pulseledger.io).

## Official Connectors & Channels
- **Public MIT SDKs (Python, MetaTrader 5 `.mqh`, MCP AI Agents, Webhooks):** [luizdione/pulseledger-sdk](https://github.com/luizdione/pulseledger-sdk)
- **Live Dashboard:** [https://pulseledger.io](https://pulseledger.io) · **UK Edition:** [https://pulseledger.uk](https://pulseledger.uk)
- **Live RSS 2.0 Audit Feed:** [https://pulseledger.io/feed.xml](https://pulseledger.io/feed.xml)
- **Official Broadcast Channels:** Telegram [@PulseLedgerIO](https://t.me/PulseLedgerIO) · Bluesky [@pulseledger.io](https://bsky.app/profile/pulseledger.io) · Reddit [r/PulseLedgerIO](https://www.reddit.com/r/PulseLedgerIO/) · X [@PulseLedgerIO](https://x.com/PulseLedgerIO)

---

> **Regulatory & Informational Notice:** PulseLedger publishes strictly statistical macroeconomic and market tail-risk telemetry derived exclusively from 100% public-domain government and central-bank data (CVM Resolution No. 20 / SEC informational publisher safe harbor). Nothing in this repository constitutes investment advice or a recommendation to buy, sell, or hold any security.
>
> *Proprietary backend source code is closed and protected under International Copyright Law (Berne Convention). Only public SHA-256 audit anchors are published here.*
