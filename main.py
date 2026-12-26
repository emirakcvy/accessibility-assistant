from read_sign import read_sign
from room_check import check_room

sign_text = read_sign("images/sign_different.png")

print("Sign says:", sign_text)
print("Assistant:", check_room("B2.17", sign_text))
