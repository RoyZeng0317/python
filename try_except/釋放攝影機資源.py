import cv2

cap = cv2.VideoCapture(0)

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow('Camera', frame)
        if cv2.waitKey(1) == 27:
            break
except Exception:
    print("攝影機啟動錯誤")
finally:
    cap.release()
    cv2.destroyAllWindows()