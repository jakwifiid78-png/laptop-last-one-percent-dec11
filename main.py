"""Write a dying laptop's last line.

At one percent there is no time for a speech, so the laptop spends its
final charge on the one useful, infuriating fact its owner needed an
hour ago: where the charger was all along.
"""

from pathlib import Path

LINE = "With my last 1%: the charger is in your bag. It was always in your bag."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and LINE == LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
