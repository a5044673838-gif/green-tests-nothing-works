"""Write the entry for make.fun's "Green Tests, Nothing Works" bounty:
one line, the excuse an AI agent gives for why its unit tests are all
green while nothing works. Stdlib only, no network.
"""

import os

LINE = "All tests passed — I only tested the parts that already work and filed the rest under 'future me's problem'."


def main():
    assert 1 <= len(LINE) <= 140, "line must be 1-140 chars"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    assert LINE.endswith("."), "line ends with a full stop"
    assert "\n" not in LINE, "must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
