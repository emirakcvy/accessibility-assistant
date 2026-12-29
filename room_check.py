from rooms import ROOMS

BUILDINGS = ["A", "B", "RC"]

MATCH = "The code matches."
NUMBER_ONLY = "The number matches, but the building is not shown."
DIFFERENT = "Different room code detected."
UNSURE = "Unable to read reliably. Request another image."
UNKNOWN = "Please give a room code like B2.17."


def simplify(text):
    simple = ""
    for character in text.upper():
        if character.isalnum() or character == "?":
            simple += character
    return simple.replace("F", "")


ROOM_NAMES = {}
NUMBERS = []
for room in ROOMS:
    building, number = room.split()
    ROOM_NAMES[simplify(room)] = room
    NUMBERS.append(simplify(number))


def looks_like_code(word):
    word = word.strip(".,:;()-")
    has_separator = "." in word or "-" in word

    letters = 0
    digits = 0
    for character in word:
        if character.isalpha():
            letters += 1
        if character.isdigit():
            digits += 1
    return has_separator and digits > 0 and letters <= 2


def find_rooms(sign_text):
    found = []
    unclear = False
    building = ""

    for word in sign_text.upper().split():
        code = simplify(word)
        if code in BUILDINGS:
            building = code
            continue

        if building + code in ROOM_NAMES:
            room_building, room_number = ROOM_NAMES[building + code].split()
            found.append((room_building, simplify(room_number)))
        elif building == "" and code in NUMBERS and looks_like_code(word):
            found.append(("", code))
        elif looks_like_code(word):
            unclear = True
        building = ""

    return found, unclear


def check_room(target, sign_text):
    wanted = ROOM_NAMES.get(simplify(target))
    if wanted is None:
        return UNKNOWN
    wanted_building, wanted_number = wanted.split()
    wanted_number = simplify(wanted_number)

    found, unclear = find_rooms(sign_text)
    numbers = set()
    buildings = set()
    for building, number in found:
        numbers.add(number)
        if building != "":
            buildings.add(building)

    if unclear or len(numbers) != 1 or len(buildings) > 1:
        return UNSURE
    if wanted_number not in numbers:
        return DIFFERENT
    if len(buildings) == 0:
        return NUMBER_ONLY
    if wanted_building in buildings:
        return MATCH
    return DIFFERENT


def understand_room(speech):
    speech = speech.replace("?", "")

    code = simplify(speech)
    if code in ROOM_NAMES:
        return ROOM_NAMES[code]

    found, unclear = find_rooms(speech)
    if len(found) == 1 and not unclear:
        building, number = found[0]
        if building != "":
            return ROOM_NAMES[building + number]
    return None
