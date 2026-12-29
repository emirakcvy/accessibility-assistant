from ask_room import ask_for_room, ask_yes_no
from camera import take_photo
from messages import SPOKEN
from read_sign import read_sign
from room_check import ROOM_NAMES, UNSURE, check_room, simplify
from speak import speak

PHOTO = "images/camera.png"


def look_at_sign(target):
    instruction = "Hold the sign in front of the camera."

    for attempt in range(3):
        speak(instruction)
        if not take_photo(PHOTO):
            speak("I could not take a photo. Please check the camera.")
            return True

        sign_text = read_sign(PHOTO)
        answer = check_room(target, sign_text)
        print("Sign says:", sign_text)
        print("Assistant:", answer)
        speak(SPOKEN[answer])

        if answer != UNSURE:
            return True
        instruction = "Please hold it closer and keep it still."

    return False


target = ask_for_room()

if target is None:
    speak("Please type the room.")
    target = input("Room: ")
    while simplify(target) not in ROOM_NAMES:
        speak("I do not know that room. Please try again.")
        target = input("Room: ")

while not look_at_sign(target):
    if ask_yes_no("Do you want to try again?") != "yes":
        speak("Okay. Please ask someone nearby for help.")
        break
    