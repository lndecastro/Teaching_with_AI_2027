"""Regenerate the downloadable ZIP archives from their source folders.

Run from the repository root whenever a file in book/data/cases/, book/data/course_tutor_test/, book/data/feedback_exercise/, or book/data/skills/ changes:

    python scripts/build_archives.py

Then commit the regenerated ZIP files together with the source changes.
book/data/cases/1_education/ is a copy of AI Literacy 2027 Case 1 (fictional course ENV 1101);
update it from AI Literacy, not here.
"""
from pathlib import Path
import zipfile

DATA = Path(__file__).resolve().parent.parent / "book" / "data"

# (source folder, archive path, top-level folder name inside the archive)
ARCHIVES = [
    (DATA / "cases" / "1_education", DATA / "env1101_case.zip", "env1101_case"),
    (DATA / "course_tutor_test", DATA / "course_tutor_test.zip", "course_tutor_test"),
    (DATA / "feedback_exercise", DATA / "feedback_exercise.zip", "feedback_exercise"),
    (DATA / "skills", DATA / "twai_skills_library.zip", "twai_skills_library"),
]

for src, archive, top in ARCHIVES:
    files = sorted(p for p in src.rglob("*") if p.is_file() and not p.name.startswith("."))
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            zf.write(f, f"{top}/{f.relative_to(src).as_posix()}")
    print(f"{archive.name}: {len(files)} files")
