def create_score():
    return {
        "user": 0,
        "computer": 0
    }

def update_score(score, result):
    if result == "user":
        score["user"] += 1
    elif result == "computer":
        score["computer"] += 1