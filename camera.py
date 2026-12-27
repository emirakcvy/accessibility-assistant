import cv2

def take_photo(path):
    camera = cv2.VideoCapture(1)

    for _ in range(30):
        camera.read()

    success, frame = camera.read()
    camera.release()

    if success:
        cv2.imwrite(path, frame)
    return success
if __name__ == "__main__":
    print("Photo taken:", take_photo("images/camera.png"))

