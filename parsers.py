from collections import defaultdict
import csv


def parse_logs(filename):
    log_counts = defaultdict(lambda: {"ERROR": 0, "WARNING": 0})
    malformed = 0

    try: 
        with open(filename, "r") as file:
            for line in file:
                parts = line.split(maxsplit=4)

                if len(parts) != 5:
                    malformed += 1
                    continue

                date = parts[0]
                time = parts[1]
                level = parts[2]
                service = parts[3]
                message = parts[4]

                if level in ("ERROR", "WARNING"):
                    log_counts[service][level] += 1

    except FileNotFoundError:
        print(f"Error: {filename} was not found.")
        raise SystemExit(1)

    return log_counts, malformed


def parse_billing(filename):
    team_costs = defaultdict(float)
    team_budgets = defaultdict(float)
    try: 
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                team = row["team"]
                cost = float(row["cost"])
                budget = float(row["budget"])
                team_costs[team] += cost
                team_budgets[team] += budget

    except FileNotFoundError:
        print(f"Error: {filename} was not found.")
        raise SystemExit(1)

    return team_costs, team_budgets
