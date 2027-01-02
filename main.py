
import sys
import json
from datetime import datetime
import csv
import os
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config
from website_check import WebsiteCheck
from email_alert import send_email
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
        # Website Uptime Checks
    website_checks = []

    for url in config["sites"]:
        website_checks.append(WebsiteCheck(url))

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

    
    print("\n========== WEBSITE UPTIME REPORT ==========")

    for check in website_checks:
        result = check.check_website()

        result["name"] = "Website: " + result["url"]
        results.append(result)
        file_exists = os.path.exists("uptime.csv")

        with open("uptime.csv", "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Time",
                    "URL",
                    "Status Code",
                    "Response MS",
                    "Status"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                result["url"],
                result["status_code"],
                result["response_ms"],
                result["status"]
            ])

        status = result["status"]

        if status == "OK":
            color = GREEN
        elif status == "WARN":
            color = YELLOW
        else:
            color = RED

        print(f"\n{result['url']}: {color}{status}{RESET}")
        print(result["detail"])
        print("Response Time:", result["response_ms"], "ms")
        print("Status Code:", result["status_code"])
        if result["status"] == "FAIL":

            send_email(
                "Website Down Alert!",
                f"Website is not working!\n\n"
                f"Website: {result['url']}\n"
                f"Status: {result['status']}\n"
                f"Details: {result['detail']}"
            )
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

def show_uptime_report():

    try:
        with open("uptime.csv", "r") as file:
            reader = csv.DictReader(file)
            records = list(reader)

    except FileNotFoundError:
        print("No uptime records found!")
        return

    websites = {}

    for record in records:
        url = record["URL"]

        if url not in websites:
            websites[url] = {
                "total": 0,
                "success": 0,
                "response_times": []
            }

        websites[url]["total"] += 1

        if record["Status"] == "OK":
            websites[url]["success"] += 1

        if record["Status Code"] != "0":
            websites[url]["response_times"].append(
                float(record["Response MS"])
            )

    print("\n========== WEBSITE UPTIME SUMMARY ==========")

    for url, data in websites.items():

        total = data["total"]
        success = data["success"]

        uptime = (success / total) * 100

        if data["response_times"]:
            average = sum(data["response_times"]) / len(data["response_times"])
        else:
            average = 0

        print("\nWebsite:", url)
        print("Total Checks:", total)
        print("Successful Checks:", success)
        print("Uptime:", round(uptime, 2), "%")
        print("Average Response Time:", round(average, 2), "ms")

    print("\n============================================")


if __name__ == "__main__":

    if "--summary" in sys.argv:
        show_summary()

    elif "--uptime" in sys.argv:
        show_uptime_report()

    else:
        main()