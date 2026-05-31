#!/usr/bin/env python3
import json, os, requests, datetime
from pathlib import Path

BASE_URLS = {
    "arxiv": "http://export.arxiv.org/api/query",
    "news": "https://newsapi.org/v2/everything",
    # Add more sources as needed
}

def fetch_arxiv(year):
    # Simple query for AI related papers in given year
    query = f"cat:cs.AI+AND+submittedDate:[{year}01010000+TO+{year}12312359]"
    params = {"search_query": query, "max_results": 20}
    r = requests.get(BASE_URLS["arxiv"], params=params, timeout=30)
    return r.text

def main():
    for year in range(2019, 2027):
        out_dir = Path('data/raw')
        out_dir.mkdir(parents=True, exist_ok=True)
        txt = fetch_arxiv(year)
        (out_dir / f"{year}.json").write_text(txt, encoding='utf-8')
        print(f"Collected arXiv data for {year}")

if __name__ == "__main__":
    main()
