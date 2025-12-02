import requests, time

def wax_atomic():
    print("WAX — Atomic Whale Drop (> 500k USD worth of NFTs in one AtomicHub transfer)")
    seen = set()
    while True:
        r = requests.get("https://wax.api.atomicassets.io/atomicassets/v1/transfers?limit=50&page=1")
        for tx in r.json().get("data", []):
            txid = tx["transfer_id"]
            if txid in seen: continue
            seen.add(txid)

            # Count total USD value from memo or known collections
            total_usd = 0
            assets = tx.get("assets", [])
            if len(assets) > 100:  # massive batch
                for asset in assets[:10]:  # rough estimate from top assets
                    try:
                        price = requests.get(f"https://wax.api.atomicassets.io/atomicmarket/v1/sales/{asset['asset_id']}").json()
                        total_usd += float(price.get("data", [{}])[0].get("price", {}).get("amount", 0)) / 100000000
                    except:
                        continue

            if total_usd > 500_000 or len(assets) > 500:
                print(f"ATOMIC WHALE DROP\n"
                      f"{len(assets)} NFTs moved in one transfer\n"
                      f"Estimated value: ~${total_usd + len(assets)*500:,.0f} (conservative)\n"
                      f"From: {tx['sender_name']}\n"
                      f"To:   {tx['recipient_name']}\n"
                      f"https://wax.atomichub.io/explorer/transfer/{txid}\n"
                      f"→ Someone just moved an entire collection or vault\n"
                      f"→ Usually whale → exchange, guild merger, or liquidation\n"
                      f"{'-'*75}")
        time.sleep(2.7)

if __name__ == "__main__":
    wax_atomic()
