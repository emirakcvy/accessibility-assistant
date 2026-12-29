import sys
from pathlib import Path

from read_sign import read_sign
from room_check import MATCH, NUMBER_ONLY, ROOM_NAMES, UNSURE, check_room

folder = Path(sys.argv[1]).expanduser()
counts = {"correct": 0, "unsure": 0, "WRONG": 0}

for path in sorted(folder.iterdir()):
    if path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    code = path.stem.split("_")[0]
    if code != "none" and code not in ROOM_NAMES:
        print("Check this file name:", path.name)
        continue

    sign_text = read_sign(path)

    if code == "none":
        answer = check_room("B F2.17", sign_text)
        result = "correct" if answer == UNSURE else "WRONG"
    else:
        answer = check_room(code, sign_text)
        if answer in [MATCH, NUMBER_ONLY]:
            result = "correct"
        elif answer == UNSURE:
            result = "unsure"
        else:
            result = "WRONG"

    counts[result] += 1
    print(result, "|", path.name, "|", sign_text, "|", answer)

print(counts)
