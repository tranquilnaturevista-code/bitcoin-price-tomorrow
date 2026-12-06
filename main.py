#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason - entry program.

Writes one 211-character forecast to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).
The forecast is fixed and hand-written for this bounty.

The call: Binance BTC/USDT $45,300 at the 00:00 UTC daily close,
7 Dec 2026 (the day after the entry deadline, 6 Dec 2026 16:05 UTC).
Basis (checked 6 Dec 2026 ~18:52 WIB / 11:52 UTC, Finnhub Binance
BTC/USDT): BTC $45,130, +2.88% on the day; Dec 6 candle open
$43,867, high $45,400, low $40,833; Dec 5 close $43,079 after a
$40,833 low - lowest since Jan 2024, $1.92B liquidated. Bitcoin
crashed from the $59,640 high (3 Dec) to the $40,833 low (5 Dec),
then bounced: RSI 15 (deeply oversold), liquidations shrinking,
Asian session lifting price to $44,600. The classic first bounce
target is the 23.6% Fibonacci retracement of the $59,640 ->
$40,833 range: $45,271, rounded to $45,300. Short covering into
the weekly close carries price to that level; the $43,867 open
holds as support and a break below $43,000 voids the call.

The program validates the text against the competition gate first:
UTF-8 text, 1-280 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "BTC $45,300 on Binance at the 00:00 UTC close, 7 Dec 2026. "
    "After the crash from $59,640 to the $40,833 low, the oversold "
    "bounce retests the 23.6% Fib retracement at $45,271 as shorts "
    "cover into the weekly close."
)


def main():
    text = LINE
    # Gates run in order of cheapest, most basic failure first: blank,
    # then length (the 1-280 character gate), then single-line, then
    # control characters — so the first message names the root problem
    # instead of a later symptom of the same bad input.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 280:
        print(
            "gate failure: entry is %d characters, gate needs 1-280"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
