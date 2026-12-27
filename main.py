from camera import take_photo
from messages import SPOKEN
from read_sign import read_sign
from room_check import check_room
from speak import speak

target = "B2.17"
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
    