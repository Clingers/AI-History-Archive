#!/usr/bin/env python3
import json, os
from pathlib import Path

def curate_year(year):
    raw_path = Path('data/raw') / f"{year}.json"
    if not raw_path.is_file():
        print(f"No raw data for {year}")
        return []
    # Very naive: just return first 5 lines as items
    with raw_path.open('r', encoding='utf-8') as f:
        content = f.read()
    # In real case parse XML; here we just stub
    items = [f"Item {i+1} for {year}" for i in range(5)]
    return items

def main():
    out_dir = Path('content')
    out_dir.mkdir(parents=True, exist_ok=True)
    for year in range(2019, 2027):
        items = curate_year(year)
        md_path = out_dir / str(year) / '_index.md'
        md_path.parent.mkdir(parents=True, exist_ok=True)
        with md_path.open('w', encoding='utf-8') as f:
            f.write('---\n')
            f.write(f'title: "{year} AI Milestones"\n')
            f.write(f'date: {year}-01-01\n')
            f.write('---\n\n')
            f.write('## Key Breakthroughs\n\n')
            for item in items:
                f.write(f'- {item}\n')
        print(f'Generated {md_path}')

if __name__ == '__main__':
    main()
