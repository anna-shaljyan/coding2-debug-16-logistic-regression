"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "14ebf04d6671499a4d6643c8cee6e1aa"
GRADE_HASH = "d2b65d3e8344cabb1502e519ce2df83231e4a4d3f6e7426ee915850e7cf10e01"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
