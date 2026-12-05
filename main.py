"""ETH Tomorrow: sharpest price call.

Writes the forecast text to /output/entry.txt for the judge.
Market data behind the call (fetched 2026-12-05T16:32Z, Coinbase/OKX/Kraken):
ETH $1,280.46 after a $420.60 flush ($1,662.82 -> $1,242.22); open interest
down $267M across two liquidation waves; second low on 41% less volume;
funding negative; 38.2% retrace of the leg is $1,402.89.
"""

ENTRY = (
    "ETH closes tomorrow's 16:00 UTC hour at $1,400. "
    "Sunday books are thin, shorts pay funding after two liquidation waves "
    "cut open interest by $267M, and the second flush's lower low needed "
    "41% less volume than the first. "
    "Covering runs to $1,400, the 38.2% retrace ($1,403) of the $420.60 leg "
    "and the shelf that trapped the first base. "
    "An hourly close below $1,242 voids it."
)


def output_path():
    """The grader hands the entry /output; fall back to ./output locally."""
    from pathlib import Path

    root = Path("/output")
    try:
        root.mkdir(parents=True, exist_ok=True)
        probe = root / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return root / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main():
    output_path().write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
