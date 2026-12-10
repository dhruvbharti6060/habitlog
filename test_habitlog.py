from datetime import date
import habitlog as h
T = date(2026, 1, 10)
def test_current_streak_alive_before_logging_today():
    assert h.streaks(["2026-01-08", "2026-01-09"], T) == (2, 2)
def test_broken_streak():
    assert h.streaks(["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-09"], T) == (1, 3)
