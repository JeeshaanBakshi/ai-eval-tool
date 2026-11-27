test_cases = [
    {
        "question": "What is the capital of France?",
        "expected_keywords": ["paris"],
    },
    {
        "question": "What is 2 + 2?",
        "expected_keywords": ["4"],
    },
    {
        # Hard on purpose: needs BOTH keywords, so a vague answer should FAIL
        "question": "Explain what a database index is.",
        "expected_keywords": ["lookup", "faster"],
    },
    {
        "question": "What does HTTP status code 404 mean?",
        "expected_keywords": ["not found"],
    },
    {
        "question": "What is the difference between a list and a tuple in Python?",
        "expected_keywords": ["mutable", "immutable"],
    },
]

print(test_cases)
