#!/usr/bin/env python3
"""
Google Search Script
Usage: python google_search.py "your search query" [--num 10]
"""

import argparse
from googlesearch import search


def google_search(query: str, num_results: int = 10) -> list[str]:
    """Perform a Google search and return a list of result URLs."""
    results = []
    for url in search(query, num_results=num_results, sleep_interval=1):
        results.append(url)
    return results


def main():
    parser = argparse.ArgumentParser(description="Search Google and list result links.")
    parser.add_argument("query", help="Search query string")
    parser.add_argument(
        "--num", type=int, default=10, help="Number of results to fetch (default: 10)"
    )
    args = parser.parse_args()

    print(f'\nSearching Google for: "{args.query}"\n')
    print("-" * 60)

    results = google_search(args.query, args.num)

    if not results:
        print("No results found.")
        return

    for i, url in enumerate(results, start=1):
        print(f"{i:>2}. {url}")

    print("-" * 60)
    print(f"Total results: {len(results)}")


if __name__ == "__main__":
    main()
