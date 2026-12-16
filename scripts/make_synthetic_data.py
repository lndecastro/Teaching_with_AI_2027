"""Generate the synthetic dataset for the early-support design exercise (Module 19).

The data describe a FICTIONAL past cohort of 40 students in ENV 1101 (Mangrove University, fictional).
No real student is represented. The generator is seeded, so the file is reproducible:

    python scripts/make_synthetic_data.py

Design notes (for instructors; these are the patterns participants should discover):
- Quiz average and assignment completion are related to the final grade.
- LMS hours are only weakly related to the final grade: some students study offline
  (downloaded readings, printed notes), and a few students with accommodations or jobs log
  few hours but do well.
- Discussion posts are related to engagement but also to a participation requirement,
  so they vary little.
"""
import csv
import random
from pathlib import Path

random.seed(2027)
OUT = Path(__file__).resolve().parent.parent / "book" / "data" / "early_support" / "synthetic_env1101_cohort.csv"

rows = []
for i in range(1, 41):
    ability = random.gauss(0, 1)
    offline_studier = random.random() < 0.2
    attendance = max(40, min(100, round(88 + 7 * ability + random.gauss(0, 6))))
    completion = max(30, min(100, round(85 + 10 * ability + random.gauss(0, 8))))
    quiz = max(20, min(100, round(74 + 11 * ability + random.gauss(0, 6))))
    posts = max(3, min(12, round(8 + random.gauss(0, 1.2))))
    lms_hours = round(max(0.5, (1.5 if offline_studier else 4.0) + 0.6 * ability + random.gauss(0, 1.0)), 1)
    final = max(35, min(99, round(0.45 * quiz + 0.35 * completion + 0.15 * attendance + random.gauss(-3, 4))))
    rows.append({
        "student_id": f"S{i:02d}",
        "attendance_pct": attendance,
        "assignment_completion_pct": completion,
        "quiz_avg_pct": quiz,
        "discussion_posts": posts,
        "lms_hours_per_week": lms_hours,
        "final_grade_pct": final,
    })

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(f"Wrote {len(rows)} rows to {OUT}")
