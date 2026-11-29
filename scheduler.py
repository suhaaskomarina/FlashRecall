from datetime import timedelta

MAX_BOX = 5
INTERVALS = {1: 1, 2: 2, 3: 4, 4: 8, 5: 16}

# Today needs to be a parameter so that tests can use a fixed date
def next_schedule(box, correct, today):
    if correct:
        new_box = min(box + 1, MAX_BOX)
    else:
        new_box = 1
    next_review = today + timedelta(days=INTERVALS[new_box])
    return new_box, next_review.isoformat()