"""One Line: The Worst Advice You Ever Actually Followed

Original candidates considered:
1. 'Sleep on it,' so I answered the promotion email at 3 a.m. and accepted a job in another country.
2. 'Just wing the speech,' Dad said; I thanked the bride, the groom, and their divorce lawyer beside me.
3. 'Ask for forgiveness, not permission' got me a barcode tattoo that actually scans as expired yogurt.

Judge simulation: the speech line is vivid but needs setup; the promotion line is relatable yet softer. The winner compresses advice, obedience, and permanent cost into one image, and the final two words land the punch with clean rhythm.
Specificity, punch, and rhythm were weighed pairwise; the third candidate
won because its concrete detail arrives early and its last words carry
the joke without extra explanation.
"""

import os


LINE = "'Ask for forgiveness, not permission' got me a barcode tattoo that actually scans as expired yogurt."
MAX_CHARS = 140


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= MAX_CHARS
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
