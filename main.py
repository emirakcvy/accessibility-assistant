from ask_room import ask_for_room
from camera import take_photo
from messages import SPOKEN
from read_sign import read_sign
from room_check import ROOM_NAMES, UNSURE, check_room, simplify
from speak import speak

target = ask_for_room()

if target is None:
    speak("Please type the room.")
    target = input("Room: ")
    while simplify(target) not in ROOM_NAMES:
        speak("I do not know that room. Please try again.")
        target = input("Room: ")

photo = "images/camera.png"
instruction = "Hold the sign in front of the camera."

for attempt in range(3):
    speak(instruction)
    if not take_photo(photo):
        speak("I could not take a photo. Please check the camera.")
        break

    sign_text = read_sign(photo)
    answer = check_room(target, sign_text)
    print("Sign says:", sign_text)
    print("Assistant:", answer)
    speak(SPOKEN[answer])

    if answer != UNSURE:
        break
    instruction = "Please hold it closer and keep it still."
else:
    speak("Please ask someone nearby for help.")
    