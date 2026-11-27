
import cv2 as cv
import numpy as np

def compute_histogram_couleur(img, nb_classes):
    hauteur, largeur = 512, 1024

    couleurs = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
    noms = ["Bleu", "Vert", "Rouge"]

    img_superposee = np.zeros((hauteur, largeur, 3), np.uint8)

    for canal in range(3):
        hist = cv.calcHist([img], [canal], None, [nb_classes], [0, 256])

        hist = cv.normalize(hist, None, 0, hauteur - 1, cv.NORM_MINMAX)
        hist = hist.flatten()

        img_hist = np.zeros((hauteur, largeur, 3), np.uint8)

        for h in range(1, nb_classes):
            x1 = int((h - 1) * largeur / nb_classes)
            x2 = int(h * largeur / nb_classes)

            y1 = int(hauteur - 1 - hist[h - 1])
            y2 = int(hauteur - 1 - hist[h])

            cv.line(img_hist, (x1, y1), (x2, y2), couleurs[canal], 2)
            cv.line(img_superposee, (x1, y1), (x2, y2), couleurs[canal], 2)

    cv.imshow("Histogrammes superposes", img_superposee)


# Ouverture de la webcam
cap = cv.VideoCapture(0)

if not cap.isOpened():
    print("Erreur : impossible d'ouvrir la webcam.")

else:
    while True:
        ret, frame = cap.read()

        if not ret:
            print("Erreur lors de la capture.")
            break

        # Affichage de la webcam
        cv.imshow("Webcam", frame)

        # Calcul des histogrammes en temps réel
        compute_histogram_couleur(frame, 256)

        # Échap pour quitter
        if cv.waitKey(1) == 27:
            break

    cap.release()
    cv.destroyAllWindows()
