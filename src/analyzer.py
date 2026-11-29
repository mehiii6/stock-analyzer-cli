
import argparse
import csv
from statistics import mean


def load_prices(file_path: str) -> list[float]:
    with open(file_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        prices = [float(row["Close"]) for row in reader]

    if not prices or any(price <= 0 for price in prices):
        raise ValueError("Prices must be positive and non-empty.")

    return prices


def calculate_returns(prices: list[float]) -> list[float]:
    return [
        (prices[i] - prices[i - 1]) / prices[i - 1] * 100
        for i in range(1, len(prices))
    ]


def analyze_prices(prices: list[float]) -> dict:
    return {
        "days": len(prices),
        "average": mean(prices),
        "minimum": min(prices),
        "maximum": max(prices),
        "total_return": (prices[-1] / prices[0] - 1) * 100,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Stock Analyzer CLI"
    )

    parser.add_argument(
        "file",
        help="Path to the stock CSV file"
    )

    parser.add_argument(
        "--daily",
        action="store_true",
        help="Show daily returns"
    )

    args = parser.parse_args()

    prices = load_prices(args.file)
    results = analyze_prices(prices)

    print("=== Stock Analysis Report ===")

    for key, value in results.items():
        print(f"{key}: {value:.2f}")

    if args.daily:
        print("\nDaily Returns:")

        for day, value in enumerate(
            calculate_returns(prices), start=2
        ):
            print(f"Day {day}: {value:.2f}%")


if __name__ == "__main__":
    main()
