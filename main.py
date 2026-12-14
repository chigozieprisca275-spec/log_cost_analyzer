import sys
from parsers import parse_logs, parse_billing
from report import save_json, save_csv
from tabulate import tabulate


if len(sys.argv) != 3:
    print("Usage: python main.py <log_file> <billing_file>")
    raise SystemExit(1)


log_file = sys.argv[1]
billing_file = sys.argv[2]


log_counts, malformed = parse_logs(log_file)
team_costs, team_budgets = parse_billing(billing_file)
cost_report = {}

for team, cost in team_costs.items():
    budget = team_budgets[team]

    if cost > budget:
        status = "Over budget"
    else:
        status = "Within budget"

    cost_report[team] = {
        "cost": round(cost, 2),
        "budget": round(budget, 2),
        "status": status,
        "over_by": round(max(cost - budget, 0), 2)

    }

log_table = []

for service, counts in log_counts.items():
    log_table.append([
        service,
        counts["ERROR"],
        counts["WARNING"]
    ])

print("\nLOG SUMMARY")
print(tabulate(
    log_table,
    headers=["Service", "Errors", "Warnings"],
    tablefmt="grid"
))

cost_table = []

for team, details in cost_report.items():
    cost_table.append([
        team,
        details["cost"],
        details["budget"],
        details["status"],
        details["over_by"]
    ])

print("\nTEAM COST SUMMARY")
print(tabulate(
    cost_table,
    headers=["Team", "Cost", "Budget", "Status", "Over By"],
    tablefmt="grid"
))

print(f"\nMalformed lines skipped: {malformed}")

save_json(cost_report, "report.json")
save_csv(cost_report, "report.csv")

print("\nReports saved: report.json and report.csv")