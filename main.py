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

canned_answers = {
    # GOOD: contains "paris"
    "What is the capital of France?": "The capital of France is Paris.",
    # GOOD: contains "4"
    "What is 2 + 2?": "2 + 2 equals 4.",
    # BAD: vague, missing "lookup" and "faster"
    "Explain what a database index is.": "It is something databases use.",
    # GOOD: contains "not found"
    "What does HTTP status code 404 mean?": "It means the page was not found.",
    # BAD: only says "immutable", missing "mutable" as its own word
    "What is the difference between a list and a tuple in Python?": "A tuple is immutable.",
}


def fake_chatbot(ques):
    return canned_answers.get(ques,"I dont know")
    
print(fake_chatbot("What is 2 + 2?"))