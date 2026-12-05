#!/usr/bin/env python3
"""make.fun entry: Rapid BTC Call Sprint.

One short market call for this evening, written to entry.txt in the
output folder. The call was made from a three-source price check at
14:18 WIB on 5 December 2026 (OKX, CoinGecko, Kraken): Bitcoin bounced
off a flush down to $41,540, then stalled twice under the same
$44,700-$45,500 ceiling with the day still down about 12%.
"""
import os
from pathlib import Path

CALL = (
    "BTC stalls under $45,500 into tonight: bounced off $41,540, stopped "
    "twice at the same ceiling, day still -12% - resistance wins this round."
)

LIMIT = 160  # the contest's character cap for the call line


def main() -> None:
    if len(CALL) > LIMIT:
        raise SystemExit(f"call is {len(CALL)} chars, limit is {LIMIT}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(CALL + "\n", encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    main()
