import json

def get_top_scores():
    try:
        with open("scores.json", "r") as f:
            return json.load(f)
    except:
        return []

def save_score(user, score):
    scores = get_top_scores()
    scores.append({"user": user, "score": score})

    scores = sorted(scores, key=lambda x: x["score"], reverse=True)[:5]

    with open("scores.json", "w") as f:
        json.dump(scores, f)