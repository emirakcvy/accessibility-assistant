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

def has_unclear_code(sign_text):
    for word in sign_text.split():
        word = word.strip(".,:;()")
        if "." in word and not is_room_code(word):
            return True
        return False

def check_room(target, sign_text):
    target = target.strip(" .,:;()").upper()
    codes = find_room_codes(sign_text)
    if len(codes) != 1 or has_unclear_code(sign_text):
        return "Unable to read reliably. Request another image."
    elif codes[0] == target:
        return "The code matches."
    else:
        return "Different room code detected."


    



