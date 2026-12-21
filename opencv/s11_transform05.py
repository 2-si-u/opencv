# wja 1: (202, 146)
# wja 2: (387, 177)
# wja 3: (323, 350)
# wja 4: (121, 310)

# srcQuad = [[202, 146], [387, 177], [323, 350], [121, 310]]


# 비스듬한 카드를 정면으로 세우기

import cv2
import numpy as np

img = cv2.imread("./images/card_m.jpg")
if img is None:
    raise FileNotFoundError("파일을 찾을 수 없습니다.")

w, h = 400, 500
srcQuad = np.array([
    [202, 146], # 좌상단
    [387, 177], # 우상단
    [323, 350], # 우하단
    [121, 310], # 좌하단
], dtype=np.float32)

dstQuad = np.array([
    [0,0],
    [w,0],
    [w, h],
    [0, h],
], dtype=np.float32)

pers = cv2.getPerspectiveTransform(srcQuad, dstQuad)
dst = cv2.warpPerspective(img, pers, (w, h))
cv2.imshow("img", img)
cv2.imshow("dst", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()
