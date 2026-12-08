"""Write the one-sentence office joke entry."""

import os

JOKE = "Our Monday stand-up ran so long that the teammate who said 'no blockers' became one."


def main() -> None:
    assert 1 <= len(JOKE) <= 199, "entry must fit the 1-199 character gate"
    assert JOKE.endswith("."), "entry must be one complete sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
