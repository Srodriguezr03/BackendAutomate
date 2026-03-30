import csv
import os
from datetime import datetime

FILE_PATH = "reports/transactions_report.csv"


def init_report():
    os.makedirs("reports", exist_ok=True)

    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "timestamp",
                "test_name",
                "status",
                "ticket",
                "status_code",
                "response"
            ])


def log_transaction(test_name, status, ticket, response):
    with open(FILE_PATH, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now(),
            test_name,
            status,
            ticket,
            response.status_code,
            response.text
        ])