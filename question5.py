
import cv2 as cv
import numpy as np

def compute_histogram_couleur(img, nb_classes):
    hauteur, largeur = 512, 1024

    couleurs = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
    noms = ["Bleu", "Vert", "Rouge"]

    img_superposee = np.zeros((hauteur, largeur, 3), np.uint8)

    for canal in range(3):
        # Calcul de l'histogramme
        hist = cv.calcHist([img], [canal], None, [nb_classes], [0, 256])

        # Normalisation
        hist = cv.normalize(hist, None, 0, hauteur - 1, cv.NORM_MINMAX)
        hist = hist.flatten()

        # Image pour l'histogramme séparé
        img_hist = np.zeros((hauteur, largeur, 3), np.uint8)

        # Dessin des histogrammes
        for h in range(1, nb_classes):
            x1 = int((h - 1) * largeur / nb_classes)
            x2 = int(h * largeur / nb_classes)

            y1 = int(hauteur - 1 - hist[h - 1])
            y2 = int(hauteur - 1 - hist[h])

            cv.line(img_hist, (x1, y1), (x2, y2), couleurs[canal], 2)
            cv.line(img_superposee, (x1, y1), (x2, y2), couleurs[canal], 2)

    cv.imshow("Histogrammes superposes", img_superposee)


# Chargement de l'image
img = cv.imread(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq.jpg")

if img is None:
    print("Impossible de lire l'image")
else:
    cv.imshow("Image originale", img)
    compute_histogram_couleur(img, 256)

    cv.waitKey(0)
    cv.destroyAllWindows()
