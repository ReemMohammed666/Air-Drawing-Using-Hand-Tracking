
import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Could not open camera.")
else:
    print("Camera is working! Press Q to quit.")

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Could not read camera frame.")
            break

        frame = cv2.flip(frame, 1)
        cv2.imshow("Air Drawing - Camera Test", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()

