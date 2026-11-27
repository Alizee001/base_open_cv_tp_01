import cv2
import sys
img = cv2.imread(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq.jpg")
if img is None:
    sys.exit("Impossible de lire l'image")
cv2.imshow("Image", img)
cv2.waitKey(0)