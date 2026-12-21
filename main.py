# One line: Santa's excuse for a late Christmas delivery.
# The joke is labour relations at altitude -- the reindeer did not
# get lost, they organised, and Santa had to settle at the door
# with a parcel in his arms. Dental cover and January weekends
# are the specific, believable demands that sell it.
import os

LINE = (
    "Sorry I'm late: the reindeer unionised mid-flight and "
    "wouldn't move until I agreed to dental cover and weekends "
    "off in January."
)


def write_entry():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    assert len(LINE) <= 140, "line must fit the 140-char gate"
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The gate caps the line at 140 characters; this one is 127.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
