import json
import csv


def save_json(data, filename):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def save_csv(data, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["team", "cost", "budget", "status", "over_by"])
        for team, details in data.items():
            writer.writerow([team, details["cost"], details["budget"], details["status"], details["over_by"]])
