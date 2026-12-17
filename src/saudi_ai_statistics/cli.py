"""Command-line interface: print the Saudi AI statistics table."""

import argparse

from .loader import load, metadata


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="saudi-ai-stats",
        description="Saudi Arabia AI Statistics 2026 — official AI indicators compiled by SaudiWe (CC BY 4.0).",
    )
    parser.add_argument(
        "--format",
        choices=["table", "csv", "json"],
        default="table",
        help="Output format (default: table).",
    )
    args = parser.parse_args(argv)

    rows = load()
    if args.format == "csv":
        print("statistic,value,change,source,source_url,as_of")
        for r in rows:
            print(
                ",".join(
                    '"' + str(r[k]).replace('"', '""') + '"'
                    for k in ("statistic", "value", "change", "source", "source_url", "as_of")
                )
            )
        return 0
    if args.format == "json":
        import json

        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0

    meta = metadata()
    print(f"{meta.get('title', 'Saudi Arabia AI Statistics 2026')} — {meta.get('publisher', 'SaudiWe')}")
    print(f"Licence: {meta.get('license', 'CC BY 4.0')} · DOI: https://doi.org/10.5281/zenodo.25190857")
    print()
    w_stat = max(len(r["statistic"]) for r in rows)
    w_val = max(len(r["value"]) for r in rows)
    for r in rows:
        change = f" ({r['change']})" if r["change"] else ""
        print(f"{r['statistic']:<{w_stat}}  {r['value']:>{w_val}}{change}  [{r['as_of']}] — {r['source']}")
    print()
    print(f"{len(rows)} indicators. Full bilingual page: https://saudiwe.com/en/saudi-arabia-ai-statistics-2026/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
