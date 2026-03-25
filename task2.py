import csv
import requests

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Open the CSV file
with open("Task 2 - Intern.csv", newline='', encoding='utf-8') as file:
    reader = csv.reader(file)

    # Skip header (if present)
    next(reader)

    for row in reader:
        url = row[0].strip()

        try:
            response = requests.get(url, timeout=10)
            print(f"({response.status_code}) {url}")
        except requests.exceptions.RequestException:
            print(f"(ERROR) {url}")
