import cv2

cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Camera not working ❌")
else:
    print("Camera opened ✅")

while True:
    ret, frame = cam.read()
    if not ret:
        break

    cv2.imshow("Test Camera", frame)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()