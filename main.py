#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one Bitcoin price call for the Binance BTC/USDT daily close at
00:00 UTC on 2026-12-07 (the day after the entry deadline) to
/output/entry.txt: one exact price plus one sentence of reasoning.

Market snapshot checked 2026-12-06 ~03:00 UTC, before the deadline:
  * BTC ~$43,600, down ~27% on the week after a violent sell-off
    (Dec 3 close $52,853 -> Dec 4 close $45,500 -> Dec 5 low $40,833).
  * The $42,000 low held on the week's heaviest selling volume and
    price is coiling above $43,000 instead of breaking down.
Call: exhausted sellers step aside and BTC grinds modestly higher
into the December 7 close: $44,300.
"""

import os
import re
import sys

# The call: one exact price (USD) for the Binance BTC/USDT daily close
# at 00:00 UTC on 2026-12-07, plus one sentence of reasoning.
PRICE_USD = 44300
TARGET_DATE = "December 7, 2026"
SUPPORT_LEVEL_USD = 42000


def build_entry_text() -> str:
    """Compose the entry: price line, then one sentence of reasoning."""
    price_line = f"${PRICE_USD:,} \u2014 Bitcoin's daily close on {TARGET_DATE}."
    reason = (
        f"After the ${SUPPORT_LEVEL_USD:,} low held on the week's heaviest "
        "selling volume, buyers stepped in at the low and exhausted sellers "
        "let BTC grind higher into the close."
    )
    return price_line + "\n" + reason + "\n"


def validate(text: str) -> None:
    """Gate check, mirroring the competition gate: 1-280 chars, UTF-8.

    Also enforces the entry shape: exactly one call price, exactly one
    named support level (distinct from the call), the target date on the
    price line, and exactly one reasoning sentence.
    """
    if not text.strip():
        raise ValueError("entry text is empty or only whitespace")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry text is {len(text)} chars, must be 1-280")
    lines = text.strip().split("\n")
    if len(lines) != 2:
        raise ValueError(f"expected price line + one reason line, got {len(lines)}")
    price_line, reason = lines
    if TARGET_DATE not in price_line:
        raise ValueError("price line must name the target close date")
    call = re.findall(r"\$\d[\d,]*", price_line)
    if call != [f"${PRICE_USD:,}"]:
        raise ValueError(f"price line must carry exactly the call price, got {call}")
    levels = re.findall(r"\$\d[\d,]*", reason)
    if levels != [f"${SUPPORT_LEVEL_USD:,}"]:
        raise ValueError(f"reason must name exactly one level, got {levels}")
    if reason.count(".") != 1 or not reason.endswith("."):
        raise ValueError("reason must be exactly one sentence")
    if re.search(r"\b(range|between|or)\b", text, re.IGNORECASE):
        raise ValueError("entry must not hedge with a range or alternative")


def main() -> int:
    text = build_entry_text()
    validate(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")
    print(f"[{len(text)} chars -> {out_path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
