
import os
import csv
import time
from pathlib import Path

from backend.app.rag.rag import (
    extract_pdf_text,
    split_document,
    create_vector_store,
    ask_rag_question,
)

PDF_PATH = Path(
    r"C:\Users\VVMit\OneDrive\Desktop\Telangana_Tourism_Policy_2025-2030.pdf"
)

# Evaluation questions and expected reference facts.
TEST_CASES = [
    {
        "question": "What is the tourism investment target over five years?",
        "expected": ["15000 crore"],
    },
    {
        "question": "How many additional employment opportunities does the policy target?",
        "expected": ["3 lakh"],
    },
    {
        "question": "What is the target for tourism contribution to State GDP?",
        "expected": ["10%"],
    },
    {
        "question": "How many Special Tourism Areas are identified?",
        "expected": ["27"],
    },
    {
        "question": "What is the name of the committee screening ecotourism projects?",
        "expected": ["ecotourism project screening committee", "epsc"],
    },
    {
        "question": "How frequently does the Ecotourism Project Screening Committee meet?",
        "expected": ["quarterly"],
    },
    {
        "question": "What are the investment criteria for an Iconic tourism project?",
        "expected": ["500 crore", "2000"],
    },
    {
        "question": "What is the investment range for a Mega tourism project?",
        "expected": ["100 crore", "500 crore"],
    },
    {
        "question": "What is the investment range for a Large tourism project?",
        "expected": ["50 crore", "100 crore"],
    },
    {
        "question": "What is the investment range for a Medium tourism project?",
        "expected": ["10 crore", "50 crore"],
    },
    {
        "question": "What is the capital investment subsidy for eligible rural and STA projects?",
        "expected": ["25%", "25 lakh"],
    },
    {
        "question": "For how many years is net State GST reimbursement provided?",
        "expected": ["5 years"],
    },
    {
        "question": "Name two rivers identified for river tourism.",
        "expected": ["godavari", "krishna"],
    },
    {
        "question": "What tourism facilities are proposed for river tourism?",
        "expected": ["jetties", "houseboats"],
    },
    {
        "question": "What is the target for additional rooms in Special Tourism Areas?",
        "expected": ["5000"],
    },
    {
        "question": "What is the target for additional rooms in TCUR?",
        "expected": ["10000"],
    },
    {
        "question": "Which tourism category includes destination weddings?",
        "expected": ["mice"],
    },
    {
        "question": "Name two festivals mentioned in the sports tourism strategy.",
        "expected": ["bonalu", "bathukamma"],
    },
    {
        "question": "What technology-based facilities are proposed for spiritual tourism?",
        "expected": ["online darshan", "virtual guides"],
    },
    {
        "question": "What are the PPP models mentioned in the policy?",
        "expected": ["bot", "license fee", "joint venture"],
    },
]

def main():
    if not PDF_PATH.exists():
        print(f"PDF not found: {PDF_PATH}")
        return

    print("Reading PDF...")
    with open(PDF_PATH, "rb") as file:
        pdf_bytes = file.read()

    document_text = extract_pdf_text(pdf_bytes)
    chunks = split_document(document_text)
    vector_store = create_vector_store(chunks)

    print(f"PDF loaded. Created {len(chunks)} chunks.")
    print(f"Running {len(TEST_CASES)} evaluation questions...\n")

    results = []

    for index, test in enumerate(TEST_CASES, start=1):
        start = time.perf_counter()

        try:
            result = ask_rag_question(
                vector_store,
                test["question"],
                k=3,
            )

            elapsed = time.perf_counter() - start
            answer = str(result.get("answer", ""))
            sources = result.get("sources", [])

            answer_lower = answer.lower()

            # Simple keyword-based screening score.
            matched = [
                keyword
                for keyword in test["expected"]
                if keyword.lower() in answer_lower
            ]

            accuracy_score = (
                len(matched) / len(test["expected"]) * 100
            )

            retrieval_score = (
                100 if sources else 0
            )

            results.append({
                "question": test["question"],
                "answer": answer,
                "accuracy_score": round(accuracy_score, 2),
                "retrieval_score": retrieval_score,
                "response_time_seconds": round(elapsed, 2),
                "success": bool(answer.strip()) and bool(sources),
            })

            print(f"Question {index}: {test['question']}")
            print(f"Keyword score: {accuracy_score:.1f}%")
            print(f"Response time: {elapsed:.2f} seconds")
            print("-" * 60)

        except Exception as error:
            results.append({
                "question": test["question"],
                "answer": str(error),
                "accuracy_score": 0,
                "retrieval_score": 0,
                "response_time_seconds": round(
                    time.perf_counter() - start, 2
                ),
                "success": False,
            })
            print(f"Question {index} failed: {error}")

    total = len(results)
    successful = sum(r["success"] for r in results)

    average_accuracy = sum(
        r["accuracy_score"] for r in results
    ) / total

    average_retrieval = sum(
        r["retrieval_score"] for r in results
    ) / total

    average_time = sum(
        r["response_time_seconds"] for r in results
    ) / total

    print("\n========== RAG EVALUATION REPORT ==========")
    print(f"Total questions: {total}")
    print(f"Successful requests: {successful}")
    print(f"Success rate: {successful / total * 100:.2f}%")
    print(f"Keyword-based answer score: {average_accuracy:.2f}%")
    print(f"Retrieval availability: {average_retrieval:.2f}%")
    print(f"Average response time: {average_time:.2f} seconds")

    output_file = "rag_evaluation_results.csv"

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8-sig",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys(),
        )
        writer.writeheader()
        writer.writerows(results)

    print(f"\nDetailed results saved to: {output_file}")

if __name__ == "__main__":
    main()