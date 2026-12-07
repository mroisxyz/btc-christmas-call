import os

ENTRY = """BTC is $47,600 on Dec 7, 2026: -37% in 30 days from $75,800, +10% off Saturday's $43,042 low. The drop came on record turnover ($86B on Dec 6 against a $30B norm), and Fear & Greed is 8, extreme fear, while perp funding sits near flat (0.001%/8h): leverage is flushed, so this was spot selling, not a forced unwind still in progress. Hashrate holds 969 EH/s, so miners have not capitulated and supply overhang remains; post-halving issuance is ~450 BTC/day against thin holiday bids.

I expect a reflexive bounce capped by lower highs: Christmas Day call $50,500, range $44,000-$57,000, 55% confidence. This is wrong if BTC closes a week under $43,000, spot ETF outflows persist, or funding turns deeply negative."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
