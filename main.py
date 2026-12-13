"""Your Wallet's One-Line Yelp Review of Your Spending.

One line, at most 199 characters: a worn-out wallet reviews the person
who keeps emptying it, with star-rating energy and specific purchases.
"""

LINE = (
    "★☆☆☆☆ I carried $214 of 'essentials' — a third phone charger, "
    "a candle subscription, 2 a.m. dumplings — while he called it budgeting. "
    "Would not be emptied again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line must fit the 199-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
