import sys
from pathlib import Path

from tabulate import tabulate

from parsers import parse_log_file, parse_billing_file
from report import (
    summarize_logs, summarize_billing, save_json, save_csv
)


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 main.py app.log billing.csv")
        return 1

    log_path = Path(sys.argv[1])
    billing_path = Path(sys.argv[2])

    for path in (log_path, billing_path):
        if not path.is_file():
            print(f"Error: input file not found: {path}")
            return 1

    try:
        entries, malformed_count = parse_log_file(log_path)
        billing_rows = parse_billing_file(billing_path)
    except (OSError, ValueError, KeyError) as error:
        print(f"Error reading input: {error}")
        return 1

    log_summary, busiest_minute = summarize_logs(entries)
    billing_summary = summarize_billing(billing_rows)

    print("\nLOG SUMMARY")
    print(tabulate(log_summary, headers="keys", tablefmt="grid"))

    display_billing = [
        {
            "Team": item["team"],
            "Total cost": f'{item["total_cost"]:.2f}',
            "Total budget": f'{item["total_budget"]:.2f}',
            "Over budget?": "Yes" if item["over_budget"] else "No"
        }
        for item in billing_summary
    ]
    print("\nBILLING SUMMARY")
    print(tabulate(display_billing, headers="keys", tablefmt="grid"))

    print(f"\nMalformed log lines skipped: {malformed_count}.")
    if busiest_minute:
        print(
            f'Busiest minute: {busiest_minute["minute"]} '
            f'({busiest_minute["events"]} events)'
        )

    save_json(log_summary, billing_summary, malformed_count, busiest_minute)
    save_csv(log_summary, billing_summary)
    print("Reports saved to report.json and report.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
