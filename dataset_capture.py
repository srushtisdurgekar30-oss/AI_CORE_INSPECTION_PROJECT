
import cv2
import os

# Create dataset folders
correct_folder = "dataset/correct"
incorrect_folder = "dataset/incorrect"

os.makedirs(correct_folder, exist_ok=True)
os.makedirs(incorrect_folder, exist_ok=True)

# Count existing images
correct_count = len(os.listdir(correct_folder))
incorrect_count = len(os.listdir(incorrect_folder))

# Try opening camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera 0 not found. Trying Camera 1...")
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("No camera detected.")
    exit()

print("\n=== Dataset Collector Started ===")
print("Press C = Save Correct Image")
print("Press I = Save Incorrect Image")
print("Press Q = Quit\n")

while True:

    ret, frame = cap.read()

    if not ret:
        print("Unable to read camera frame.")
        break

    # Display information on screen
    cv2.putText(
        frame,
        f"Correct: {correct_count}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Incorrect: {incorrect_count}",
        (10, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        frame,
        "C=Correct  I=Incorrect  Q=Quit",
        (10, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.imshow("Dataset Collector", frame)

    key = cv2.waitKey(1) & 0xFF

    # Save Correct Image
    if key == ord('c'):
        filename = os.path.join(
            correct_folder,
            f"correct_{correct_count + 1}.jpg"
        )
        cv2.imwrite(filename, frame)
        correct_count += 1
        print("Saved:", filename)

    # Save Incorrect Image
    elif key == ord('i'):
        filename = os.path.join(
            incorrect_folder,
            f"incorrect_{incorrect_count + 1}.jpg"
        )
        cv2.imwrite(filename, frame)
        incorrect_count += 1
        print("Saved:", filename)

    # Quit
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

