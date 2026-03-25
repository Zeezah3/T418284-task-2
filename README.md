# Outreachy Task 2 - URL Status Checker

## Objective
This script reads a list of URLs from a CSV file and prints their HTTP status codes.

## How it works
- Reads URLs from `Task 2 - Intern.csv`
- Sends HTTP requests using the `requests` library
- Prints results in the format:
  (STATUS CODE) URL

## Requirements
- Python 3
- requests library

Install requests: pip install request

## How to run
python task2.py

## Example Output
(200) https://example.com

(404) https://example.com/page

(ERROR) https://invalid-url.com

## Notes
- Some websites may return errors due to server restrictions or blocking automated requests.

