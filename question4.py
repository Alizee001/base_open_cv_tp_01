import cv2
import sys
img = cv2.imread(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq.jpg")
if img is None:
    sys.exit("Impossible de lire l'image")


#representer les images dans les espaces colorimétriques RGB, HSV, YUV, CIELAB, CMY et XYZ 
imgHSV = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
imgYUV = cv2.cvtColor(img, cv2.COLOR_BGR2YUV)
imgCIELAB = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
imgCMY = 255 - img
imgXYZ = cv2.cvtColor(img, cv2.COLOR_BGR2XYZ)


# enrefistrer les images dans les espaces colorimétriques HSV, YUV, CIELAB, CMY et XYZ
cv2.imwrite(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq_HSV.jpg", imgHSV)
cv2.imwrite(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq_YUV.jpg", imgYUV)
cv2.imwrite(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq_CIELAB.jpg", imgCIELAB)
cv2.imwrite(r"C:\Users\chamb\Downloads\0340437b8de71f80344b44f9ebb5bb07e355846v2_hq_CMY.jpg", imgCMY)
cv2.imwrite(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq_XYZ.jpg", imgXYZ)

cv2.imshow("Image", img)
cv2.imshow("Image en HSV", imgHSV)
cv2.imshow("Image en YUV", imgYUV)
cv2.imshow("Image en CIELAB", imgCIELAB)
cv2.imshow("Image en CMY", imgCMY)
cv2.imshow("Image en XYZ", imgXYZ)  

cv2.waitKey(0)