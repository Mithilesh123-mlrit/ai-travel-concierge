
import requests
import time

API_URL = "https://travelai-backend-wmq4.onrender.com/api/travel"

test_cases = [
    {
        "question": "What is the capital of France?",
        "expected": ["Paris"]
    },
    {
        "question": "What is the capital of Japan?",
        "expected": ["Tokyo"]
    },
    {
        "question": "Which country is Goa in?",
        "expected": ["India"]
    },
    {
        "question": "What currency is used in Japan?",
        "expected": ["yen"]
    },
    {
        "question": "Which language is primarily spoken in France?",
        "expected": ["French"]
    },
    {
        "question": "Which state is Hyderabad located in?",
        "expected": ["Telangana"]
    },
    {
        "question": "What is the capital of Italy?",
        "expected": ["Rome"]
    },
    {
        "question": "Which country is Bangkok the capital of?",
        "expected": ["Thailand"]
    },
    {
        "question": "What is the currency of the United States?",
        "expected": ["dollar"]
    },
    {
        "question": "Which country is famous for the Eiffel Tower?",
        "expected": ["France"]
    },
]

correct = 0
total = len(test_cases)
results = []

for index, test in enumerate(test_cases, start=1):
    print(f"\nTesting question {index}...")

    start = time.perf_counter()

    try:
        response = requests.post(
            API_URL,
            json={"question": test["question"]},
            timeout=180
        )

        elapsed = time.perf_counter() - start
        response.raise_for_status()

        data = response.json()
        answer = str(data.get("answer", ""))

        matched = all(
            keyword.lower() in answer.lower()
            for keyword in test["expected"]
        )

        if data.get("success") and matched:
            correct += 1
            status = "CORRECT"
        else:
            status = "INCORRECT"

        results.append({
            "question": test["question"],
            "answer": answer,
            "status": status,
            "time": round(elapsed, 2)
        })

        print("Answer:", answer)
        print("Status:", status)
        print("Response time:", round(elapsed, 2), "seconds")

    except Exception as error:
        results.append({
            "question": test["question"],
            "answer": str(error),
            "status": "FAILED",
            "time": 0
        })
        print("Request failed:", error)

accuracy = (correct / total) * 100

print("\n========== AI ACCURACY REPORT ==========")
print("Total questions:", total)
print("Correct answers:", correct)
print("Incorrect/failed answers:", total - correct)
print(f"AI keyword-match accuracy: {accuracy:.2f}%")