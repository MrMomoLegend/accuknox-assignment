from pathlib import Path
import statistics

import matplotlib.pyplot as plt
import requests


def create_scores_chart():
    try:
        response = requests.get("http://127.0.0.1:8000/scores", timeout=10)
    except requests.ConnectionError:
        print("Start the API first with uvicorn api:app")
        return

    response.raise_for_status()
    students = response.json()

    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]
    average = statistics.mean(scores)

    print(f"Average score: {average:.2f}")

    plt.bar(names, scores)
    plt.axhline(average, color="red", linestyle="--", label=f"Average: {average:.2f}")
    plt.title("Student Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.legend()
    plt.tight_layout()
    plt.savefig(Path(__file__).with_name("scores_chart.png"))


if __name__ == "__main__":
    create_scores_chart()
