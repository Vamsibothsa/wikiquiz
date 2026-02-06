def generate_quiz(content: str):
    # Mock quiz data (no API needed)
    return [
        {
            "question": "Who is the subject of the article?",
            "options": [
                "Alan Turing",
                "Isaac Newton",
                "Albert Einstein",
                "Charles Babbage"
            ],
            "answer": "Alan Turing",
            "difficulty": "easy",
            "explanation": "The article is about Alan Turing."
        },
        {
            "question": "Which field is Alan Turing associated with?",
            "options": [
                "Biology",
                "Computer Science",
                "Chemistry",
                "Astronomy"
            ],
            "answer": "Computer Science",
            "difficulty": "easy",
            "explanation": "Alan Turing is a pioneer of computer science."
        }
    ]


def generate_related_topics(content: str):
    return [
        "Cryptography",
        "Enigma Machine",
        "Artificial Intelligence",
        "Computer Science History"
    ]
