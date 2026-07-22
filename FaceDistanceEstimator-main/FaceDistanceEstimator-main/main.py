import cv2
import math
# Load Haar Cascade
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# Open Webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
while True:

    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    frame_height, frame_width = frame.shape[:2]
    cx = frame_width // 2
    cv2.line(frame, (cx, 0), (cx, frame_height), (255, 0, 0), 2)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(30, 30)
    )

    for (x, y, w, h) in faces:
        REAL_FACE_WIDTH = 16      # cm
        FOCAL_LENGTH = 1138        # pixels
        distance = (REAL_FACE_WIDTH * FOCAL_LENGTH) / w
        face_center_x = x + (w // 2)
        angle = math.degrees(math.atan((face_center_x - cx) / FOCAL_LENGTH))
        cv2.rectangle(frame,
                  (x, y),
                  (x + w, y + h),
                  (0, 255, 0),
                  2)
        cv2.putText(frame,
                f"Width: {w}px",
                (x, y - 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2)
        cv2.putText(frame,
                f"Distance: {distance:.1f} cm",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 0, 0),
                2)
        cv2.putText(frame,
                    f"Angle: {angle:.1f} deg",
                    (x, y + h + 25),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 0, 255),
                    2)

    cv2.imshow("Face Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()