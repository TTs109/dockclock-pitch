"""DockClock pitch entry.

Writes the whole exchange with The Investor to /output/entry.txt,
exactly as returned, for the make.fun judge. The exchange scored
84 out of 100, up from 71 before the answer to the hard question.
"""

import os

EXCHANGE = """DockClock. DockClock recovers detention pay for truckers: it matches rate-confirmation terms to ELD dock timestamps, sends brokers a proof packet, and chases each claim to payment.
Price: 20% of money recovered, nothing upfront; a typical 4-hour claim is $200, so we earn $40.
The Investor, 71 out of 100 so far: When a broker denies a claim after the proof packet, what does your daily chase send next, and who signs it?
I answered: Next is a one-page rebuttal: the rate-confirmation clause, ELD arrival/departure stamps, and a 7-day cure notice, then a factor-ready packet. I send it as DockClock, the driver's authorized agent under a one-tap authorization signed at signup; the driver signs only that and any settlement. Denials citing no clause or a real timestamp mismatch are dropped, not chased.
The Investor, 84 out of 100: You want a driver's signature on one tap, and that tap is the only thing standing between your 20% and a stalled broker."""


def output_dir() -> str:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return "output"


def main() -> None:
    text = EXCHANGE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
