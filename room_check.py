from rooms import ROOMS

BUILDINGS = ["A", "B", "RC"]
UNSURE = "Unable to read reliably. Request another image."

def simplify(text):
    simple = ""
    for character in text.upper():
        if character.isalnum() or character == "?":
            simple += character
    return simple.replace("F", "")

ROOM_NAMES = {}
for room in ROOMS:
    ROOM_NAMES[simplify(room)] = room

def find_rooms(sign_text):
    found = []
    unclear = False
    building = ""

    for word in sign_text.split():
        code = simplify(building + word)
        building = ""

        if code in BUILDINGS:                       # just "B": keep it for the next word
            building = code
        elif code in ROOM_NAMES:                    # a real room
            found.append(ROOM_NAMES[code])
        elif "." in word.strip(".,:;()") and not code.isalpha():
            unclear = True

    return found, unclear

def check_room(target, sign_text):
    wanted = ROOM_NAMES.get(simplify(target))
    if wanted is None:
        return "Please give a room code like B2.17."

    found, unclear = find_rooms(sign_text)
    if len(found) != 1 or unclear:
        return UNSURE
    elif found[0] == wanted:
        return "The code matches."
    else:
        return "Different room code detected."
    
def understand_room(speech):
    speech = speech.replace("?", "")

    code = simplify(speech)
    if code in ROOM_NAMES:
        return ROOM_NAMES[code]

    found, unclear = find_rooms(speech)
    if len(found) == 1 and not unclear:
        return found[0]
    return None



