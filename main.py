"""Entry program for the make.fun contest
"Bitcoin Next Friday: One Number, One Reason".

Running this file writes the one-line Bitcoin price call to
/output/entry.txt, creating the output directory first if needed.
"""

import os

ENTRY = (
    "BTC closes Friday at $44,850: spot ETF outflows meet thin "
    "pre-Christmas liquidity, and the $46,755 low gives way with "
    "no bids underneath."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
