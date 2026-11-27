import cv2 as cv
import numpy as np
from cvzone.HandTrackingModule import HandDetector

# Webcam
cap = cv.VideoCapture(0, cv.CAP_DSHOW)
cap.set(3, 1280)
cap.set(4, 720)

if not cap.isOpened():
    print("Erreur : webcam inaccessible")
    exit()

# Détection des mains
detector = HandDetector(
    staticMode=False,
    maxHands=1,
    detectionCon=0.7,
    minTrackCon=0.5
)

# Couleurs en BGR
couleurs = [
    ("BLEU", (255, 0, 0)),
    ("VERT", (0, 255, 0)),
    ("ROUGE", (0, 0, 255)),
    ("JAUNE", (0, 255, 255)),
    ("VIOLET", (255, 0, 255)),
    ("BLANC", (255, 255, 255)),
    ("GOMME", (0, 0, 0)),
    ("EFFACER", (60, 60, 60))
]

couleur_actuelle = (255, 0, 0)
epaisseur = 8
epaisseur_gomme = 50

dessin = None
ancien_point = None

while True:
    success, img = cap.read()

    if not success:
        print("Erreur de capture")
        break

    # Effet miroir
    img = cv.flip(img, 1)

    h, w, _ = img.shape

    # Initialisation du dessin
    if dessin is None:
        dessin = np.zeros((h, w, 3), np.uint8)

    # Détection de la main
    mains, img = detector.findHands(
        img,
        draw=True,
        flipType=False
    )

    if mains:
        main = mains[0]

        # Position du bout de l'index
        lmList = main["lmList"]
        x, y = lmList[8][0:2]

        # Doigts levés
        doigts = detector.fingersUp(main)

        # Index + majeur : sélection
        if doigts[1] == 1 and doigts[2] == 1:
            ancien_point = None

            # Sélection dans la barre
            if y < 80:
                largeur_bouton = w // len(couleurs)
                index_couleur = x // largeur_bouton

                if 0 <= index_couleur < len(couleurs):
                    nom, couleur = couleurs[index_couleur]

                    if nom == "EFFACER":
                        dessin[:] = 0
                    else:
                        couleur_actuelle = couleur

            cv.rectangle(
                img,
                (x - 15, y - 15),
                (x + 15, y + 15),
                couleur_actuelle,
                2
            )

        # Index seul : dessin
        elif doigts[1] == 1 and doigts[2] == 0:

            if y > 80:
                cv.circle(
                    img,
                    (x, y),
                    10,
                    couleur_actuelle,
                    -1
                )

                if ancien_point is None:
                    ancien_point = (x, y)

                if couleur_actuelle == (0, 0, 0):
                    # Gomme
                    cv.line(
                        dessin,
                        ancien_point,
                        (x, y),
                        (0, 0, 0),
                        epaisseur_gomme
                    )
                else:
                    # Dessin
                    cv.line(
                        dessin,
                        ancien_point,
                        (x, y),
                        couleur_actuelle,
                        epaisseur
                    )

                ancien_point = (x, y)
            else:
                ancien_point = None

        else:
            ancien_point = None

    else:
        ancien_point = None

    # Superposition du dessin
    masque = cv.cvtColor(dessin, cv.COLOR_BGR2GRAY)
    _, masque = cv.threshold(masque, 1, 255, cv.THRESH_BINARY)

    masque_inverse = cv.bitwise_not(masque)

    fond = cv.bitwise_and(
        img, img, mask=masque_inverse
    )

    traits = cv.bitwise_and(
        dessin, dessin, mask=masque
    )

    resultat = cv.add(fond, traits)

    # Dessin de la palette
    largeur_bouton = w // len(couleurs)

    for i, (nom, couleur) in enumerate(couleurs):
        x1 = i * largeur_bouton
        x2 = (i + 1) * largeur_bouton

        cv.rectangle(
            resultat,
            (x1, 0),
            (x2, 80),
            couleur,
            -1
        )

        # Texte blanc ou noir selon le fond
        texte_couleur = (255, 255, 255)

        if nom in ["VERT", "JAUNE", "BLANC"]:
            texte_couleur = (0, 0, 0)

        cv.putText(
            resultat,
            nom,
            (x1 + 10, 45),
            cv.FONT_HERSHEY_SIMPLEX,
            0.5,
            texte_couleur,
            2
        )

        # Indicateur de sélection
        if couleur == couleur_actuelle and nom != "EFFACER":
            cv.rectangle(
                resultat,
                (x1, 0),
                (x2, 80),
                (255, 255, 255),
                3
            )

    # Instructions
    cv.putText(
        resultat,
        "INDEX : Dessiner | INDEX + MAJEUR : Selection",
        (10, h - 45),
        cv.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv.putText(
        resultat,
        "S : Sauvegarder | C : Effacer | ESC : Quitter",
        (10, h - 15),
        cv.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv.imshow("Dessin virtuel - OpenCV", resultat)

    touche = cv.waitKey(1) & 0xFF

    if touche == 27:
        break

    elif touche == ord('c'):
        dessin[:] = 0
        ancien_point = None

    elif touche == ord('s'):
        # Fond blanc pour sauvegarder
        image_sauvegarde = np.ones(
            (h, w, 3),
            np.uint8
        ) * 255

        masque = cv.cvtColor(dessin, cv.COLOR_BGR2GRAY)
        _, masque = cv.threshold(
            masque, 1, 255, cv.THRESH_BINARY
        )

        image_sauvegarde[masque > 0] = dessin[masque > 0]

        cv.imwrite("mon_dessin.png", image_sauvegarde)
        print("Dessin sauvegarde : mon_dessin.png")

cap.release()
cv.destroyAllWindows()
