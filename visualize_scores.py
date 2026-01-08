import requests
import matplotlib.pyplot as plt

API_URL = "https://jsonplaceholder.typicode.com/comments"

response = requests.get(API_URL)
response.raise_for_status()
data = response.json()


students = [f"Student {i+1}" for i in range(10)]
scores = [item["id"] % 100 for item in data[:10]]

average_score = sum(scores) / len(scores)

# Plot
plt.bar(students, scores)
plt.axhline(average_score, linestyle="--")
plt.title("Student Test Scores")
plt.ylabel("Score")
plt.xlabel("Students")
plt.show()
