def is_room_code(word):
    if len(word) != 5:
        return False
    if not word[0].isalpha():
        return False
    if not word[1].isdigit():
        return False
    if word[2] != ".":
        return False
    if not word[3:].isdigit():
        return False
    return True

def find_room_codes(sign_text):
    codes = []
    for word in sign_text.upper().split():
        word = word.strip(".,:;()")
        if is_room_code(word):
            codes.append(word)
    return codes

def check_room(target, sign_text):
    target = target.strip(" .,:;()").upper()
    codes = find_room_codes(sign_text)
    if len(codes) != 1:
        return "Unable to read reliably. Request another image."
    elif codes[0] == target:
        return "The code matches."
    else:
        return "Different room code detected."


print(check_room("B2.17", "Room B2.17 - Computer Lab"))
print(check_room("B2.17", "Room B2.71"))
print(check_room("B2.17", "Room B2.?7"))
print(check_room("B2.17", "B2.15 B2.16 B2.17"))
    



