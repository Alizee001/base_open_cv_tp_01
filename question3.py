import cv2
import sys
img = cv2.imread(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq.jpg")
if img is None:
    sys.exit("Impossible de lire l'image")
cv2.imshow("Image", img)

imgNG = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imwrite(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq_gray.jpg", imgNG)

cv2.imshow("Image en niveaux de gris", imgNG)
cv2.waitKey(0)