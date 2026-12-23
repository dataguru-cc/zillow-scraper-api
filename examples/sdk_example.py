"""Zillow scraper API: DataGuru Python SDK example.

Runs DataGuru's Zillow APIs and prints the JSON they return:
  - Zillow Property Search: $0.0012 per successful request ($1.20 per 1,000)
  - Zillow Real Estate Agents: $0.0012 per successful request ($1.20 per 1,000)
  - Zillow Property Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py zillow-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def zillow_search(dg):
    """Zillow Property Search: Search homes for sale, for rent or recently sold on Zillow by city, neighborhood, or ZIP code."""
    return dg.call(
        "zillow-search",
        query="Austin",
    )


def zillow_agents(dg):
    """Zillow Real Estate Agents: Search top real estate agents and brokers on Zillow with ratings and recent sales."""
    return dg.call(
        "zillow-agents",
        target="Austin, TX",
    )


def zillow_property_details(dg):
    """Zillow Property Details. Finds a URL with Zillow Property Search first (both calls are billed)."""
    results = zillow_search(dg)
    url = first_url(results, r"https://www\.zillow\.com/homedetails/[\w%./?=&~-]+")
    return dg.call("zillow-property-details", target_input=url)


EXAMPLES = {
    "zillow-search": zillow_search,
    "zillow-agents": zillow_agents,
    "zillow-property-details": zillow_property_details,
}
DEFAULT = ['zillow-search', 'zillow-agents', 'zillow-property-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
