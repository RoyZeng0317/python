import cv2

try:
    img = cv2.imread('cat.jpg')
    if img is None:
        raise ValueError('影像讀取失敗')

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
except (ValueError, cv2.error) as e:
    print(f"{e}: 找不到影像進行讀取")