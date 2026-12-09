#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade (make.fun bounty
u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).

Writes the winning one-line upgrade to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), with no trailing newline.

Candidate selection (6 lines, all 1-180 chars, judged head-to-head
against the judge brief: deliciousness > practicality > vivid detail
> single best focus):

1. Egg ribbon + lime (149 chars) — vivid ("silky ribbons") and
   practical, but two moves (egg, then lime) dilute the single focus,
   and the "hawker-stall bowl" payoff is generic.
2. WINNER — Peanut butter + chilli crisp (162 chars): "Stir a
   spoonful of peanut butter and chilli crisp into the broth until
   it turns creamy, nutty, and fiery — a 30-second upgrade that
   tastes like a restaurant bowl." One stir-in move from pantry
   staples (max practicality), a triple sensory payoff (creamy,
   nutty, fiery), and a clear restaurant-grade claim. The most
   delicious, most vivid, and most single-minded of the six.
3. Soft-boiled egg, jammy yolk (135 chars) — practical and vivid
   ("jammy", "golden") but the most obvious upgrade anyone would
   pick; least original of the six.
4. Garlic-butter fry (126 chars) — vivid ("smoky, glossy") but a
   two-step process with an extra pan, so less practical, and the
   payoff ("dangerously slurpable") is vaguer than #2.
5. Miso + butter (131 chars) — vivid ("silky and savoury") and
   practical, but two ingredients and a weaker payoff than #2's
   triple sensory hit.
6. Chilli oil + fried shallots (148 chars) — vivid ("sizzle, crunch,
   smell") but lists TWO additions, failing the single-best-focus
   criterion, and a topping is less transformative than a broth
   upgrade.

Winner: candidate 2. It beats #3/#5 on originality and vividness,
#1/#6 on single focus, and #4 on practicality, while matching or
beating all of them on deliciousness.

Verification note: the winning line is exactly 162 characters
(counted with len(ENTRY) in Python, em dash U+2014 included), inside
the 1-180 gate with 18 characters to spare, and the program re-checks
that bound on every run before writing anything.
"""


def entry_report(text: str) -> str:
    """One-line audit summary: chars, bytes, and gate verdict."""
    n_chars = len(text)
    n_bytes = len(text.encode("utf-8"))
    verdict = "VALID" if 1 <= n_chars <= 180 and text.strip() else "INVALID"
    return f"{verdict}: {n_chars} chars, {n_bytes} bytes, no trailing newline"

import os

ENTRY = (
    "Stir a spoonful of peanut butter and chilli crisp into the broth "
    "until it turns creamy, nutty, and fiery \u2014 a 30-second upgrade "
    "that tastes like a restaurant bowl."
)


def validate_entry(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-180 characters, not whitespace only."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry is {len(text)} chars, gate requires 1-180")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)
    print(entry_report(ENTRY))


if __name__ == "__main__":
    main()
