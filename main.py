from camera import take_photo
from messages import SPOKEN
from read_sign import read_sign
from room_check import ROOM_NAMES, check_room, simplify
from speak import speak

speak("Which room are you looking for?")
target = input("Room: ")

while simplify(target) not in ROOM_NAMES:
    speak("I do not know that room. Please try again.")
    target = input("Room: ")
photo = "images/camera.png"

speak("Hold the sign in front of the camera.")

if take_photo(photo):
    sign_text = read_sign(photo)
    answer = check_room(target, sign_text)
    print("Sign says:", sign_text)
    print("Assistant:", answer)
    speak(SPOKEN[answer])
else:
    speak("I could not take a photo. Please check the camera.")
