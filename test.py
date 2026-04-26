import requests

data = {
    "language": "Python",
    "sno": 1,
    "question": "What is Python?",
    "category": "Basics",
    "level": "Easy",
    "A": "Language",
    "B": "Snake",
    "C": "Game",
    "D": "OS",
    "correct": "A",
    "explanation": "Programming language"
}

res = requests.post("http://127.0.0.1:5000/add-question", json=data)
print(res.text)