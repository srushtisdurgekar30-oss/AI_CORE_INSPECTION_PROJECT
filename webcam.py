import cv2

# Open the webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Cannot open webcam")
    exit()

image_count = 1

print("Press 'S' to save an image.")
print("Press 'Q' to quit.")

while True:
    ret, frame = camera.read()

    if not ret:
        print("Failed to capture frame")
        break

    cv2.imshow("AI Inspection Camera", frame)

    key = cv2.waitKey(1)

    # Press S to save image
    if key == ord('s') or key == ord('S'):
        filename = f"image_{image_count}.jpg"
        cv2.imwrite(filename, frame)
        print(f"{filename} saved successfully!")
        image_count += 1

    # Press Q to quit
    if key == ord('q') or key == ord('Q'):
        break

camera.release()
cv2.destroyAllWindows()