import cv2

pts = []

def on_mouse(event,  x,  y, flage, params):
    if event == cv2.EVENT_LBUTTONDOWN and len(pts) < 4:
        pts.append([x,y])
        print(f"wja {len(pts)}: ({x}, {y})")

        cv2.circle(params, (x,y),6 , (0,0,255), -1)
        cv2.imshow("pick", params)

        if len(pts) == 4:
            print("\nsrcQuad =", pts)

img = cv2.imread("./images/shu_person.jpg")
canvas = img.copy()

cv2.imshow("pick", canvas)
cv2.setMouseCallback("pick", on_mouse, canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()