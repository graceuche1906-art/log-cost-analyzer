import csv


def parse_log_file(filename):
    """Read valid log lines and return (entries, malformed_count)."""
    entries = []
    malformed_count = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            try:
                date, time, level, service, message = line.split(" ", 4)
                if level not in {"ERROR", "WARNING", "INFO"}:
                    raise ValueError("Unknown log level")
                entries.append({
                    "date": date,
                    "time": time,
                    "level": level,
                    "service": service,
                    "message": message
                })
            except ValueError:
                malformed_count += 1

    return entries, malformed_count


def parse_billing_file(filename):
    """Read billing rows and convert cost and budget to numbers."""
    rows = []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["cost"] = float(row["cost"])
            row["budget"] = float(row["budget"])
            rows.append(row)
    return rows
