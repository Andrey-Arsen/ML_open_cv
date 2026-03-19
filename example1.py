import cv2
import mediapipe as mp

mp_face_detection = mp.solutions.face_detection
FDetect = mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
cap.set(3, 1280)  # Set width
cap.set(4, 720)   # Set height

while True:
    # Capture frame
    _,image = cap.read()

    # Convert the BGR image to RGB
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Process the image for face detection
    results = FDetect.process(rgb_image)
    
    # Draw detections if any
    if results.detections:
        for detection in results.detections:
            mp_drawing.draw_detection(image, detection)
    
    # Display the frame
    cv2.imshow('MediaPipe Face Detection', image)
    cv2.moveWindow('MediaPipe Face Detection', 0, 0)

    # Break the loop if 'q' is pressed
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
#cv2.destroyAllWindows()
