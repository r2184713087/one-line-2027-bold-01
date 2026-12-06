#!/usr/bin/env python3
"""Write one bold Bitcoin-and-AI prediction for 2027 to /output/entry.txt.

One Line, 2027: The Bold Bitcoin and AI Call ($2, ends 2026-12-07 01:25 CST):
a single bold, checkable prediction tying Bitcoin and AI to 2027, at most
180 characters. Judge: blind head-to-head, weighing how squarely the line
lands on Bitcoin, AI and 2027, how bold and falsifiable it is, how concrete
it gets, and how much punch one line can carry.

Fresh context (2026-12-06): BTC ~$43,200, down sharply from the $60k+
range earlier in the year; AI agents are already signing transactions and
holding wallets, so an agent paying a human in BTC is a concrete,
falsifiable 2027 milestone — not a vague price call.
"""
import os

LINE = (
    "By December 2027, an AI agent will pay a human $500 in Bitcoin for one "
    "hour of labelling the data that trained it — from a wallet no human controls."
)

def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
