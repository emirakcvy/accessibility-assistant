from read_sign import read_sign
from room_check import check_room
from speak import speak
from messages import SPOKEN

target = "B2.17"
sign_text = read_sign("images/sign_match.png")
answer = check_room(target, sign_text)

print("Sign says:", sign_text)
print("Assistant:", answer)
speak(SPOKEN[answer])


