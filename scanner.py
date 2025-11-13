#!/usr/bin/env python3
import os, sys, time, json
from web3 import Web3

RPC_URL = os.getenv("RPC_URL", "https://mainnet.infura.io/v3/your_api_key")

def connect(url: str) -> Web3:
    w3 = Web3(Web3.HTTPProvider(url, request_kwargs={"timeout": 20}))
    if not w3.is_connected():
        print(f"❌ Cannot connect to RPC: {url}")
        sys.exit(1)
    return w3

def keccak(data: bytes) -> str:
    return "0x" + Web3.keccak(data).hex()

def get_slot(w3, addr, slot, block):
    try:
        return w3.eth.get_storage_at(addr, slot, block_identifier=block)
    except Exception as e:
        return None

def load_config(path="slot_config.json"):
    with open(path) as f:
        return json.load(f)

def main():
    if not os.path.exists("slot_config.json"):
        print("❌ slot_config.json not found.")
        sys.exit(1)

    cfg = load_config()
    w3 = connect(RPC_URL)

    print(f"🌐 Connected to chainId {w3.eth.chain_id}")

    last_values = {}
    t0 = time.monotonic()

    while True:
        tip = w3.eth.block_number

        for entry in cfg["watch"]:
                if "address" not in entry or "slot" not in entry: print(f"⚠️ Skipping malformed entry: {entry}"); continue
                if not Web3.is_address(entry["address"]): print(f"⚠️ Invalid address in config: {entry['address']}"); continue
            addr = Web3.to_checksum_address(entry["address"])
            slot = int(entry["slot"], 0)

            value = get_slot(w3, addr, slot, tip)
            if value is None:
                print(f"⚠️ Failed to read slot {slot} at {addr}")
                continue

            key = (addr, slot)
            prev = last_values.get(key)

            if prev is not None and prev != value:
                print("⚠️ ANOMALY DETECTED")
                print(f"   Address: {addr}")
                print(f"   Slot: {hex(slot)}")
                print(f"   Prev: 0x{prev.hex()}")
                print(f"   New:  0x{value.hex()}")
                print(f"   Block: {tip}")
                print(f"   Commit: {keccak(addr.encode() + slot.to_bytes(32,'big') + value)}")

            last_values[key] = value

        time.sleep(cfg.get("interval", 2))

        if time.monotonic() - t0 > 3600:
            print("⏱️ Scanner still running…")
            t0 = time.monotonic()

if __name__ == "__main__":
    main()
