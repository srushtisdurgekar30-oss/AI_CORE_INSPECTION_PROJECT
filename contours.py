import cv2

# Read image
image = cv2.imread("image_1.jpg")

# Make a copy
output = image.copy()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect edges
edges = cv2.Canny(gray, 100, 200)

# Find contours
contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Draw contours
cv2.drawContours(output, contours, -1, (0, 255, 0), 2)

print("Number of contours:", len(contours))

cv2.imshow("Original", image)
cv2.imshow("Edges", edges)
cv2.imshow("Contours", output)

cv2.waitKey(0)
cv2.destroyAllWindows()