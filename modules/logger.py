
import csv
import os
from datetime import datetime


LOG_FILE = "logs/neuro_route_logs.csv"


def log_request(
    question,
    complexity,
    score,
    selected_model,
    actual_model,
    fallback_used,
    response_time,
    verification_status
):

    os.makedirs("logs", exist_ok=True)

    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow([
                "timestamp",
                "question",
                "complexity",
                "score",
                "selected_model",
                "actual_model",
                "fallback_used",
                "response_time",
                "verification_status"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            question,
            complexity,
            score,
            selected_model,
            actual_model,
            fallback_used,
            round(response_time, 2),
            verification_status
        ])

    print("\nPerformance log saved successfully.")
