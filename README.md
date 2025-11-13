# Slot Anomaly Scanner

A lightweight real-time watchdog for Ethereum contract storage.
It detects unexpected slot flips, oscillations, and other anomaly patterns.

---

## Features

- Watches arbitrary contract slots live.
- Detects changes, oscillations, unexpected resets.
- Generates Keccak commitments for anomaly events.
- Works on any EVM chain (L1 / L2).
- Minimal dependencies (only web3.py).

---

## Installation

1. Install Python 3.9+
2. Install dependencies:
   pip install web3
3. Edit `slot_config.json` to choose slots.

---

## Usage

  python scanner.py

Scanner runs forever and prints anomalies.
Includes a periodic heartbeat message every hour.

---

## Notes

- To watch deep history, use an archive node.
- To increase frequency, set `"interval": 0.5` in JSON.
- Safe to use on Ethereum, Optimism, Arbitrum, Polygon, etc.
