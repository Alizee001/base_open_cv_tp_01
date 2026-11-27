
import cv2 as cv
import numpy as np

def compute_histogram_ng(img, nb_classes):
    assert len(img.shape) == 2  # S'assure que l'image est en niveaux de gris

    if np.isdtype(img.dtype, 'unsigned integer'):
        max_intensity = np.iinfo(img.dtype).max
    elif np.isdtype(img.dtype, 'real floating'):
        max_intensity = 1.0
    else:
        raise ValueError("Type d'image non supporté pour l'histogramme.")

    # Calcule l'histogramme
    hist = cv.calcHist(images=[img], channels=[0], mask=None,
                       histSize=[nb_classes], ranges=[0, max_intensity])

    # Normalise l'histogramme
    hist = cv.normalize(hist, hist).flatten()

    # Crée une image noire pour dessiner l'histogramme
    hauteur, largeur = 512, 1024
    img_hist = np.zeros((hauteur, largeur), dtype=np.uint8)

    # Détermine la valeur maximale de l'histogramme
    max_val = hist.max()

    for h in range(nb_classes):
        # Calcule les coordonnées de la barre
        p1 = (int(h * largeur / nb_classes), hauteur)
        p2 = (int((h + 1) * largeur / nb_classes),
              int(hauteur - (hist[h] / max_val * hauteur)))

        # Dessine le rectangle rempli en blanc
        cv.rectangle(img_hist, p1, p2, 255, -1)

        # Dessine le contour en gris
        cv.rectangle(img_hist, p1, p2, 127, 1)

    cv.imshow("Histogramme des niveaux de gris", img_hist)


# Question 4 : Charger une image en niveaux de gris
imgNG = cv.imread(r"C:\Users\chamb\Downloads\0340437b8d2e71f80344b44f9ebb5bb07e355846v2_hq.jpg", cv.IMREAD_GRAYSCALE)

# Vérifier que l'image existe
if imgNG is None:
    print("Erreur : image introuvable.")
else:
    # Afficher l'image
    cv.imshow("Image en niveaux de gris", imgNG)

    # Afficher son histogramme
    compute_histogram_ng(imgNG, 256)

    cv.waitKey(0)
    cv.destroyAllWindows()
