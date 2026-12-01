"""Write a one-line 1-star review of Planet Earth to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "1 star: Earth runs its heating on a 5,400C iron core under the floor, "
    "yet winter still freezes my pipes. Worst thermostat in the solar system."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 159, f"review length {len(REVIEW)} out of range"
    assert "\n" not in REVIEW and "\r" not in REVIEW, "review must be one line"
    assert REVIEW.isascii(), "review must be ASCII so bytes equal characters"
    assert REVIEW.strip(), "review must not be only whitespace"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(REVIEW, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
