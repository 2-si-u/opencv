import cv2
import numpy as np

#  1. line: 직선
# cv2.line(이미지, (to), (from), (BGR), 굵기(weight))

img = np.full((500, 500, 3), 255, np.uint8)
# cv2.line(img, (100,100), (200,200), (0, 255, 0), 3)
# cv2.line(img, (300,300), (400,400), (0, 0, 255), 3)


# 2. rectangle: 사각형
# cv2.rectangle(이미지, ( x, y, width, height), (BGR), 굵기(weight))
# cv2.rectangle(img, (100, 100, 200, 200), (255, 0, 0), 1)
# cv2.rectangle(img, (100, 100, 200, 200), (255, 0, 0), -1)
# cv2.rectangle(img, (100, 100, 200, 200), (255, 0, 0), 1, 3)

# 3.circle(원형)
cv2.circle(img, (250, 250), 50, (0, 0, 255), 2)

# 4.putText: 텍스트
# cv2.circle(이미자, "문자열", (시작좌표), 폰트베이스, 폰트크기(ENUM), thinckness, 라인타입)
cv2.putText(img, "Dangerous Diagonal", (30, 200), cv2.FONT_HERSHEY_DUPLEX, 1, cv2.LINE_4)




cv2.imshow("img", img)
cv2.waitKey(0)
