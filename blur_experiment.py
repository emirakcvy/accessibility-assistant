from PIL import Image, ImageFilter

from read_sign import read_sign
from room_check import check_room

image = Image.open("images/sign_match.png")

for blur in range(10, 16):
    path = f"images/blur_{blur}.png"
    
    blurred = image.filter(ImageFilter.GaussianBlur(blur))
    blurred.save(path)

    sign_text = read_sign(path)
    print(blur, "|", sign_text, "|", check_room("B2.17", sign_text))
     

