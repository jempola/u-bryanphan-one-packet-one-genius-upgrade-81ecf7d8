#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl, to
/output/entry.txt. Stdlib only, deterministic, offline, no input.
"""

import os

# One upgrade, in two beats: the crisp nest (texture + sound) and the lime
# (brightness). Two textures in one bowl, from the packet itself plus oil
# and a lime — nothing to buy that a home cook would not already have.
TRICK = (
    "Fry a fistful of the boiled noodles in smoking oil until they shatter "
    "like glass"
)
FINISH = "then crown the bowl with the crackling nest and a squeeze of lime."
SENTENCE = TRICK + ", " + FINISH


def main():
    # Self-check the competition gate before writing: UTF-8 text of
    # 1 to 180 characters, not only white space, exactly one sentence.
    if not (1 <= len(SENTENCE) <= 180) or not SENTENCE.strip():
        raise SystemExit("entry sentence fails the 1-180 character gate")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("entry sentence must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
