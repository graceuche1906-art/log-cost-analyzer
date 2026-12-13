import csv
import json
from collections import Counter, defaultdict
from datetime import datetime


def summarize_logs(entries):
    """Count ERROR and WARNING entries for each service."""
    counts = defaultdict(lambda: {"ERROR": 0, "WARNING": 0})
    minute_counts = Counter()

    for entry in entries:
        service = entry["service"]
        if entry["level"] in {"ERROR", "WARNING"}:
            counts[service][entry["level"]] += 1
        minute = datetime.strptime(
            f'{entry["date"]} {entry["time"]}', "%Y-%m-%d %H:%M:%S"
        ).strftime("%Y-%m-%d %H:%M")
        minute_counts[minute] += 1

    result = [
        {"service": service, "ERROR": values["ERROR"], "WARNING": values["WARNING"]}
        for service, values in sorted(counts.items())
    ]
    busiest_minute = None
    if minute_counts:
        busiest_minute = {
            "minute": minute_counts.most_common(1)[0][0],
            "events": minute_counts.most_common(1)[0][1]
        }
    return result, busiest_minute


def summarize_billing(rows):
    """Total cost and budget per team and identify over-budget teams."""
    totals = defaultdict(lambda: {"total_cost": 0.0, "total_budget": 0.0})
    for row in rows:
        team = row["team"]
        totals[team]["total_cost"] += row["cost"]
        totals[team]["total_budget"] += row["budget"]

    return [
        {
            "team": team,
            "total_cost": round(values["total_cost"], 2),
            "total_budget": round(values["total_budget"], 2),
            "over_budget": values["total_cost"] > values["total_budget"]
        }
        for team, values in sorted(totals.items())
    ]


def save_json(log_summary, billing_summary, malformed_count, busiest_minute,
              filename="report.json"):
    report_data = {
        "log_summary": log_summary,
        "billing_summary": billing_summary,
        "malformed_log_lines_skipped": malformed_count,
        "busiest_minute": busiest_minute
    }
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)


def save_csv(log_summary, billing_summary, filename="report.csv"):
    """Write both report types to one CSV using clearly labeled sections."""
    fields = ["report_type", "service", "ERROR", "WARNING",
              "team", "total_cost", "total_budget", "over_budget"]
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for item in log_summary:
            writer.writerow({
                "report_type": "log",
                "service": item["service"],
                "ERROR": item["ERROR"],
                "WARNING": item["WARNING"]
            })
        for item in billing_summary:
            writer.writerow({
                "report_type": "billing",
                "team": item["team"],
                "total_cost": f'{item["total_cost"]:.2f}',
                "total_budget": f'{item["total_budget"]:.2f}',
                "over_budget": "Yes" if item["over_budget"] else "No"
            })
