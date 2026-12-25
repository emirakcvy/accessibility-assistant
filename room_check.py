def normalize(code):
    return code.strip().upper()

def check_room(target, detected):
    target = normalize(target)
    detected = normalize(detected)

    if not detected or "?" in detected:
        return "Unable to read reliably. Request another image."
    elif detected == target:
        return "The code matches."
    else:
        return "Different room code detected."

print(check_room("B217", "B217"))
print(check_room("B217", "B271"))
print(check_room("B217", " b217 "))
print(check_room("B217", "B2?7"))
print(check_room("B217", ""))
