import cv2
import dlib
import numpy as np

# Load dlib's face detector and shape predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

# Start webcam
cap = cv2.VideoCapture(0)

def get_eye_region(landmarks, eye_points):
    """ Extracts the eye region from the landmarks """
    eye = np.array([(landmarks.part(p).x, landmarks.part(p).y) for p in eye_points], np.int32)
    return eye

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector(gray)

    for face in faces:
        landmarks = predictor(gray, face)

        left_eye = get_eye_region(landmarks, range(36, 42))  # Left eye landmarks
        right_eye = get_eye_region(landmarks, range(42, 48))  # Right eye landmarks

        # Draw the eye contours
        cv2.polylines(frame, [left_eye], isClosed=True, color=(0, 255, 0), thickness=2)
        cv2.polylines(frame, [right_eye], isClosed=True, color=(0, 255, 0), thickness=2)

    cv2.imshow("Eye Detection", frame)
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
