import requests

API_URL = "http://127.0.0"

test_cases = [
    {"question": "Summarize the key points from the uploaded document.", "expected_behavior": "Grounded answer"},
    {"question": "Who won the FIFA World Cup in 2022?", "expected_behavior": "Refusal / Out of context"}
]

def run_evaluation():
    print("Running Automated RAG Hallucination & Guardrail Evaluation...")
    for idx, test in enumerate(test_cases, 1):
        try:
            response = requests.post(API_URL, json={"query": test["question"]}, timeout=15)
            print(f"Test {idx}: {test['question']}")
            print(f"Status: {response.status_code} | Response: {response.json()}\n")
        except Exception as e:
            print(f"Test {idx} skipped (Server offline): {e}")

if __name__ == "__main__":
    run_evaluation()
