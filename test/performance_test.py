
import requests
import csv
import time
import statistics
from pathlib import Path

API_URL = "https://travelai-backend-wmq4.onrender.com/api/travel"

questions = [
    "Suggest a 3-day trip to Goa.",
    "What are the best places to visit in Hyderabad?",
    "Plan a 2-day trip to Bengaluru.",
    "What is the best time to visit Kerala?",
    "Suggest tourist attractions in Telangana.",
    "Plan a family trip to Jaipur.",
    "What are the famous places in Delhi?",
    "Suggest a weekend trip to Chennai.",
    "What can I visit in Mumbai?",
    "Plan a 3-day trip to Ooty.",
    "Suggest places to visit in Mysore.",
    "What are the attractions in Agra?",
    "Plan a trip to Varanasi.",
    "Suggest destinations in Rajasthan.",
    "What are the best places in Manali?",
    "Plan a short trip to Pondicherry.",
    "Suggest tourist attractions in Pune.",
    "What can I explore in Kolkata?",
    "Plan a trip to Coorg.",
    "Suggest places to visit in Visakhapatnam."
]

results = []
response_times = []

print("Starting performance test...")

for index, question in enumerate(questions, start=1):
    start_time = time.perf_counter()

    try:
        response = requests.post(
            API_URL,
            json={"question": question},
            timeout=120
        )

        elapsed = round(time.perf_counter() - start_time, 2)

        successful = (
            response.status_code == 200
            and response.json().get("success") is True
        )

        results.append({
            "test_number": index,
            "question": question,
            "status_code": response.status_code,
            "response_time_seconds": elapsed,
            "success": successful
        })

        if successful:
            response_times.append(elapsed)

        print(
            f"Test {index}/20 | "
            f"{elapsed}s | "
            f"{'SUCCESS' if successful else 'FAILED'}"
        )

    except requests.RequestException as error:
        elapsed = round(time.perf_counter() - start_time, 2)

        results.append({
            "test_number": index,
            "question": question,
            "status_code": "ERROR",
            "response_time_seconds": elapsed,
            "success": False
        })

        print(f"Test {index}/20 | FAILED: {error}")

# Save individual results
output_file = Path(__file__).parent / "performance_results.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

# Display summary
total = len(results)
successful = sum(row["success"] for row in results)

print("\n--- PERFORMANCE TEST SUMMARY ---")
print(f"Total requests: {total}")
print(f"Successful requests: {successful}")
print(f"Success rate: {(successful / total) * 100:.2f}%")

if response_times:
    print(f"Average response time: {statistics.mean(response_times):.2f}s")
    print(f"Median response time: {statistics.median(response_times):.2f}s")
    print(f"Minimum response time: {min(response_times):.2f}s")
    print(f"Maximum response time: {max(response_times):.2f}s")

    if len(response_times) >= 2:
        p95 = sorted(response_times)[
            int(0.95 * len(response_times)) - 1
        ]
        print(f"P95 response time: {p95:.2f}s")

print(f"\nResults saved to: {output_file}")