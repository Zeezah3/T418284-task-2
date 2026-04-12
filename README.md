# Outreachy Task 2 - URL Status Checker

## 📌 Project Overview

This project is part of the Outreachy application process (T418284: Outreachy 32 - Addressing the lusophone technological wishlist proposals).

The goal is to create a Python script that reads a list of URLs from a CSV file and prints their HTTP status codes in a structured format.

---

##  What the script does

* Reads URLs from a `.csv` file
* Sends HTTP `HEAD` requests to each URL
* Prints the status code in the format:

  ```
  (STATUS CODE) URL
  ```
* Handles errors gracefully (e.g. network issues, invalid URLs)

---

##  Technologies Used

* Python 3
* csv module
* requests library

---

##  Input Format

The script expects a CSV file named:

```
Task 2 - Intern.csv
```

Each row contains at least one column with a URL.

Example:

```
https://www.example.com
https://www.google.com
```

---

## How to Run

1. Install dependencies:

```bash
pip install requests
```

2. Run the script:

```bash
python Task2.py
```

##  Key Improvements Made

* Replaced `GET` with `HEAD` requests for efficiency
* Added `allow_redirects=True` for accurate status codes
* Improved CSV parsing and error handling
* Handled empty or invalid rows safely


##  Output Example

(200) https://www.google.com
(404) https://example.com/invalid
(ERROR) https://broken-link.com


##  Author

Azeezat Oladunni
Outreachy Applicant


##  Notes

This project demonstrates basic web request handling, CSV parsing, and error handling in Python as part of the Outreachy internship selection process.


