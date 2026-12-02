from pathlib import Path
from collections import Counter
import math


def most_common(lst, n=3):
    # Returns the top n most common elements as (item, count) tuples
    return Counter(lst).most_common(n)

def product_of_most_common(lst, n=3):
    # Extract the top n items, convert to int, and multiply them together
    top_items = [int(item) for item, count in Counter(lst).most_common(n)]
    return math.prod(top_items)
    
def least_common(lst, n=3):
    # Returns the n rarest items as (item, count) tuples
    return Counter(lst).most_common()[-n:] if n > 0 else []


def product_of_least_common(lst, n=3):
    # Extracts the n rarest items, converts to int, and multiplies them
    rarest_items = [int(item) for item, count in least_common(lst, n)]
    return math.prod(rarest_items)

def main():
    current_dir = Path(__file__).parent
    input_path = current_dir / "input.txt"

    lines = input_path.read_text(encoding="utf-8").splitlines()

    print("Part 1")
    print(f"Product of top 3: {product_of_most_common(lines, 3)}")

    print("Part 2")
    print(f"Product of bottom 3: {product_of_least_common(lines, 3)}")


if __name__ == "__main__":
    main()