
import sys
import json
from datetime import datetime

import os
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config


# Coloured output
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"


def main():

    path = input("Enter folder path (press Enter for current folder): ")

    if path == "":
        path = os.getcwd()

    if not os.path.isdir(path):
        print("Invalid folder path!")
        return

    config = load_config()

    checks = [
        DiskSpaceCheck(path, config["min_free_percent"]),
        FolderSizeCheck(path, config["max_folder_mb"]),
        LargeFileCheck(path)
    ]

    print("\n========== SYSTEM HEALTH REPORT ==========")

    results = []

    for check in checks:
        result = check.run()
        results.append(result)

        status = result["status"]

        if status == "OK":
            color = GREEN
        elif status == "WARN":
            color = YELLOW
        else:
            color = RED

        print(f"\n{result['name']}: {color}{status}{RESET}")
        print(result["detail"])
        # Save results in history.json

    history_file = "history.json"

    try:
        with open(history_file, "r") as file:
            history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    history.append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "results": results
    })

    history = history[-50:]

    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)

    print("\nResults saved in history.json")
    print("\n==========================================")

    return results

def show_summary():
    try:
        with open("history.json", "r") as file:
            history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No history found!")
        return

    failed_counts = {}

    for run in history:
        for result in run["results"]:
            name = result["name"]

            if name not in failed_counts:
                failed_counts[name] = 0

            if result["status"] == "FAIL":
                failed_counts[name] += 1

    print("\n========== FAILURE SUMMARY ==========")

    for name, count in failed_counts.items():
        print(name, "failed", count, "times")

    print("=====================================")


if __name__ == "__main__":
    if "--summary" in sys.argv:
        show_summary()
    else:
        main()