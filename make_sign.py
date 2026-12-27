from PIL import Image, ImageDraw

image = Image.new("RGB", (900,400), "white")
draw = ImageDraw.Draw(image)

draw.text((60,60), "Room B2.17", fill="black", font_size=120)
draw.text((60,240), "Computer Lab", fill="black", font_size=70)

image.save("images/sign_match.png")
print("Sign saved.")

image2 = Image.new("RGB", (700,300), "white")
draw2 = ImageDraw.Draw(image2)

draw2.text((100,100), "Room B2.16", fill="black", font_size=90)

image2.save("images/sign_different.png")
print("Sign saved.")


