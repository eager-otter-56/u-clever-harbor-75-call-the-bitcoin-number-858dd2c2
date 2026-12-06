import os

# Call the Bitcoin Number — BTC price at 00:00 UTC 8 Dec 2026 + one reason sentence.
# Grounded live (Finnhub, 2026-12-06 00:40 UTC): spot $43,185; Dec 5 close $45,028
# (high $45,937.50); Dec 6 high $45,923.97 — two failed tests of the $45,884
# resistance; COINOTAG support $40,940; liquidations ~$3.79B.
ENTRY_TEXT = "Dec 8 00:00 UTC: $41,000. Two failed tests of the $45,884 resistance leave sellers in charge after the $3.79B flush, so price grinds down to the $40,940 support cluster. Wrong if Dec 7 closes above $45,884."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate: 1-280 chars, UTF-8, not only whitespace (competition gate).
    # Counted by hand and by machine: 206 chars.
    assert 1 <= len(ENTRY_TEXT) <= 280, "entry must be 1-280 chars"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    # Read-back check: what was written is exactly the entry, and the mode stuck.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY_TEXT, "entry.txt content mismatch"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry.txt mode must be 0644"


if __name__ == "__main__":
    main()
