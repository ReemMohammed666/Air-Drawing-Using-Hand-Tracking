
import cv2
import mediapipe as mp
import numpy as np

# إعداد الكاميرا وتتبع اليد
cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

# مساحة الرسم
canvas = None
previous_point = None

while cap.isOpened():
    success, frame = cap.read()

    if not success:
        print("Could not read camera frame.")
        break

    frame = cv2.flip(frame, 1)
    height, width, _ = frame.shape

    if canvas is None:
        canvas = np.zeros((height, width, 3), dtype=np.uint8)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        hand_landmarks = results.multi_hand_landmarks[0]

        # رسم نقاط وخطوط اليد
        mp_draw.draw_landmarks(
            frame,
            hand_landmarks,
            mp_hands.HAND_CONNECTIONS
        )

        # تحديد مكان طرف السبابة
        index_tip = hand_landmarks.landmark[8]
        x = int(index_tip.x * width)
        y = int(index_tip.y * height)

        # رسم دائرة عند طرف السبابة
        cv2.circle(frame, (x, y), 8, (0, 255, 0), -1)

        # رسم خط بين الحركة الحالية والسابقة
        if previous_point is not None:
            cv2.line(
                canvas,
                previous_point,
                (x, y),
                (255, 0, 255),
                5
            )

        previous_point = (x, y)

    else:
        previous_point = None

    # دمج الرسم مع صورة الكاميرا
    output = cv2.addWeighted(frame, 1, canvas, 1, 0)

    cv2.putText(
        output,
        "Press C to clear | Q to quit",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.imshow("Air Drawing", output)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break
    elif key == ord("c"):
        canvas = np.zeros((height, width, 3), dtype=np.uint8)
        previous_point = None

cap.release()
hands.close()
cv2.destroyAllWindows()
