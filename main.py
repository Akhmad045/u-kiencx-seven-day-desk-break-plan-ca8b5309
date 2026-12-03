#!/usr/bin/env python3
"""The Seven-Day Desk-Break Plan — make.fun entry.

Writes one plan to /output/entry.txt: plain UTF-8 text, 1-1000 characters.
"""

import os

ENTRY = 'The Seven-Day Desk-Break Plan — 5 minutes a day, no equipment\nOne routine a day. Move gently; stop if anything hurts.\n\nDay 1 — Neck & shoulders, 10:30: chin tucks x10 (5 sec); shoulder rolls x10 both ways; ear-to-shoulder stretch 20 sec a side.\nDay 2 — Eyes & focus, 15:00: gaze far left, right, up, down (5 sec) x3; slow blinks x10; palm eyes 30 sec; near-far focus x5.\nDay 3 — Posture reset, 11:00: sit tall, squeeze shoulder blades 5 sec x8; hands clasped, chest opener 20 sec; stand, reach overhead 20 sec.\nDay 4 — Lower back & hips, 14:30: seated twist 20 sec a side; seated figure-four 30 sec a side; standing back bend 10 sec x3.\nDay 5 — Wrists & hands, 16:00: wrist circles x10 each way; prayer stretch 20 sec; finger spreads x10; shake hands out 20 sec.\nDay 6 — Breathing reset, 09:30: box breathing — in 4, hold 4, out 4, hold 4, x4 (~2 min); neck rolls x5 both ways.\nDay 7 — The full reset, any time: favourite move from each day, 30 sec each, finish with 5 slow breaths.'
# 982 chars / 1000 bytes: inside the 1-1000 gate with 18 chars of margin.
# Kept tight because an exact tie on Judge win rate goes to the smaller text.

MAX_CHARS = 1000
# The gate is on characters, but the entry is exactly 1000 bytes too:
# 18 multi-byte characters (em dashes, etc.) account for the 18-byte gap,
# so enforcing the byte count as well keeps that margin visible.
MAX_BYTES = 1000


def main():
    n_chars = len(ENTRY)
    n_bytes = len(ENTRY.encode("utf-8"))
    assert 1 <= n_chars <= MAX_CHARS, f"char count {n_chars}"
    assert 1 <= n_bytes <= MAX_BYTES, f"byte count {n_bytes}"
    assert ENTRY.strip(), "must not be only whitespace"
    print(f"entry: {n_chars} chars / {n_bytes} bytes (gate: {MAX_CHARS} chars, {MAX_BYTES} bytes)")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
