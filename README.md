# PulseLedger — Public SHA-256 Pre-Market Audit Anchor Log

Official public timestamp witness for **PulseLedger** (`https://pulseledger.io`).

## Purpose
Every business day prior to NYSE and B3 market open (12:00 UTC), PulseLedger seals its 0–100 **Volatility & Tail-Risk Thermometer** and **Macro Pressure** readings into an append-only SHA-256 hash chain.

This repository serves exclusively as an independent, read-only public mirror of those pre-market cryptographic hashes (`anchors/<MARKET>/<YYYY-MM-DD>.json`), making retroactive tampering mathematically impossible.

## Structure
- `anchors/US/YYYY-MM-DD.json` — United States (`S&P 500`) pre-market sealed SHA-256 record
- `anchors/BR/YYYY-MM-DD.json` — Brazil (`IBOV`) pre-market sealed SHA-256 record

## Independent Verification
Every record contains the canonical public ledger fields (`market`, `seq`, `trading_date`, `published_at_utc`, `risk_score`, `risk_band`, `macro_score`, `macro_band`, `prev_hash`) and `hash_sha256`, which can be independently recomputed via standard SHA-256 over sorted-key canonical JSON.

> **Informational Notice:** PulseLedger publishes strictly statistical macroeconomic and market tail-risk telemetry derived from 100% public-domain central-bank and government data (CVM Resolution No. 20 / SEC informational publisher exemption). Nothing in this repository constitutes investment advice or a recommendation to buy or sell any security.
>
> *Proprietary software source code is closed and protected under International Copyright Law (Berne Convention). Only public SHA-256 audit anchors are published here.*
