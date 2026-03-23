import cv2

def authenticate():
    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cam.isOpened():
        print("❌ Camera not detected")
        return False

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    print("👤 Look at camera for authentication")

    while True:
        ret, frame = cam.read()
        if not ret:
            print("❌ Failed to read frame")
            return False

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        cv2.imshow("Face Authentication", frame)

        # ✅ If face detected
        if len(faces) > 0:
            print("✅ Face detected - Access granted")
            cam.release()
            cv2.destroyAllWindows()
            return True

        # Press ESC to cancel
        if cv2.waitKey(1) == 27:
            print("❌ Authentication cancelled")
            cam.release()
            cv2.destroyAllWindows()
            return False