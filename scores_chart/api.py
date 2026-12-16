from fastapi import FastAPI


app = FastAPI()

sample_scores = [
    {"name": "Ava", "score": 92},
    {"name": "Liam", "score": 85},
    {"name": "Mia", "score": 78},
    {"name": "Noah", "score": 96},
    {"name": "Emma", "score": 88},
    {"name": "Oliver", "score": 73},
    {"name": "Sophia", "score": 91},
    {"name": "Elijah", "score": 82},
    {"name": "Amelia", "score": 95},
    {"name": "Lucas", "score": 80},
]


@app.get("/scores")
def get_scores() -> list[dict[str, int | str]]:
    return sample_scores
