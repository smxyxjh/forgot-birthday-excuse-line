"""Birthday excuse entry.

Prints one polished excuse line. The sentence is assembled from
checked fragments so the final wording stays exact and readable,
instead of being buried in one long literal that is easy to typo.
"""

from __future__ import annotations

import sys

# The joke turns on three beats: denial, early remembering, and
# the brain treating that early effort as the whole job.
OPENING = "I didn't forget your birthday"
EARLY_MEMORY = "I remembered it three weeks early"
CONSEQUENCE = "so my brain filed it under 'done' and clocked out"

EXPECTED = (
    "I didn't forget your birthday; I remembered it three weeks "
    "early, so my brain filed it under 'done' and clocked out."
)


def clean_fragment(fragment: str, name: str) -> str:
    """Return a fragment, rejecting empty, padded, or doubled spaces."""
    if not isinstance(fragment, str):
        raise TypeError(f"{name} must be a string")
    cleaned = fragment.strip()
    if not cleaned or cleaned != fragment or "  " in cleaned:
        raise ValueError(f"{name} must be non-empty, unpadded, single-spaced")
    if cleaned.endswith((".", ";", ",")):
        raise ValueError(f"{name} must not carry its own punctuation")
    return cleaned


def build_excuse() -> str:
    """Assemble the excuse with the punctuation the joke needs."""
    opening = clean_fragment(OPENING, "opening")
    early = clean_fragment(EARLY_MEMORY, "early memory")
    consequence = clean_fragment(CONSEQUENCE, "consequence")
    # A semicolon keeps the denial and the confession in one breath;
    # the comma before "so" marks the lazy conclusion that follows.
    return f"{opening}; {early}, {consequence}."


def check_excuse(text: str) -> str:
    """Verify wording and punctuation before the line is shown."""
    if text != EXPECTED or text.count(";") != 1 or text.count(",") != 1:
        raise ValueError(f"unexpected excuse text: {text!r}")
    if "three weeks early" not in text or not text.endswith("clocked out."):
        raise ValueError("excuse must keep the early-memory and clocked-out beats")
    return text


def main() -> int:
    """Print the excuse and report success to the caller."""
    try:
        excuse = check_excuse(build_excuse())
    except (TypeError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
