
import cv2 as cv
import numpy as np

# Création d'une image blanche de 512x256
imgNG = np.zeros((256, 512, 1), np.uint16)
imgNG.fill(65535)

# Création du damier
for i in range(256):
    for j in range(512):
        if (i // 16 + j // 16) % 2 == 0:
            imgNG[i, j] = 0

# Affichage
cv.imshow("Damier", imgNG)
cv.waitKey(0)
cv.destroyAllWindows()
