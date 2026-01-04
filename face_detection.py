import cv2
import os

image_path = os.path.join("images", "test.png")
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found or unable to load.")
    exit()

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
detected_faces = face_cascade.detectMultiScale(gray_image, scaleFactor=1.3, minNeighbors=5)
face_count = len(detected_faces)

for (x, y, w, h) in detected_faces:
    cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)
    cv2.putText(image, f"Faces detected: {face_count}", (20,40), cv2.FONT_HERSHEY_SIMPLEX, 1, (20, 255, 0), 2)

cv2.imshow("Detected Faces", image)
cv2.waitKey(0)
cv2.destroyAllWindows()