from datetime import date
from scheduler import next_schedule

def test_correct_moves_up_one_box():
    box, next_review = next_schedule(1, True, date(2026, 11, 29))
    assert box == 2
    assert next_review == "2026-12-01"

def test_wrong_resets_to_box_one():
    box, next_review = next_schedule(4, False, date(2026, 11, 29))
    assert box == 1
    assert next_review == "2026-11-30"

def test_correct_at_max_box_stays_at_max():
    box, next_review = next_schedule(5, True, date(2026, 11, 29))
    assert box == 5
    assert next_review == "2026-12-15"

def test_wrong_in_box_one_stays_in_box_one():
    box, next_review = next_schedule(1, False, date(2026, 11, 29))
    assert box == 1
    assert next_review == "2026-11-30"