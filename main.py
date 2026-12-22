import os

LINES = [
    "The Necklace at Breakfast — one 10.00 g bottle, 18% oils, 60 drops = 1.80 g. Count drops or weigh grams; both roads reach the same gold.",
    "Base 12 drops/0.36 g: musk 5, vanilla 4, cedar 2, blackberry 1.",
    "Heart 28 drops/0.84 g: jasmine 7, lily-of-the-valley 5, tuberose 5, rose 3, freesia 3, plum 2, orchid 2, violet 1.",
    "Top 20 drops/0.60 g: magnolia 5, pear 4, mandarin 4, bergamot 3, peach 2, melon 2.",
    "Perfumer's alcohol 8.20 g. Base first, swirl 10 seconds; heart next, swirl again. Top and alcohol last, cap, shake 20 seconds, label the date.",
    "Rest 14 days dark at 18-22C, shake days 1, 3, 7: pear-magnolia sparkle at breakfast, jasmine-rose bouquet by lunch, musk-vanilla-cedar warmth till evening.",
    "Too sweet? Swap 1 vanilla for 1 cedar. Too heady? Swap 2 tuberose for 2 freesia. Patch-test inside the elbow, wait 24 hours, skip if it itches or reddens.",
]


def validate_lines(lines):
    """Keep the card complete: every tier present, no blank line, and
    the whole text inside the 900-character gate so a beginner reads
    one short recipe, not an essay."""
    if not lines or any(not line.strip() for line in lines):
        raise ValueError("recipe lines must all be non-empty")
    text = "\n".join(lines)
    for tier in ("Base", "Heart", "Top"):
        if tier not in text:
            raise ValueError(f"missing {tier} tier")
    if len(text) > 900:
        raise ValueError("recipe text over the 900-character gate")
    return lines


def recipe_text():
    return "\n".join(validate_lines(LINES)) + "\n"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe_text())


if __name__ == "__main__":
    main()
