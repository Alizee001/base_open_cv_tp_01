# TP01 — Prise en main de la bibliothèque OpenCV

TP d’informatique graphique en BUT Informatique, 3e année. Le projet utilise Python, OpenCV et NumPy pour créer des images, étudier leurs couleurs et leurs histogrammes, puis traiter un flux vidéo en temps réel.

## Exercices

| Exercice | Script | Principe |
| --- | --- | --- |
| Préliminaires · Afficher une image | `image.py` | Charger une image avec `imread`, vérifier qu’elle a été lue et l’ouvrir dans une fenêtre OpenCV. |
| Question 0 · Lire un flux vidéo | `video.py`, `flux_video.py` | Capturer une première image de la webcam, puis lire les images en boucle pour afficher la vidéo en direct. La touche Échap ferme le flux. |
| Création d’images · Motifs diagonaux | `creation_image.py` | Génère deux images de 512 × 256 pixels à partir de la somme des coordonnées de chaque pixel. Un cosinus produit les bandes en niveaux de gris. Des fréquences différentes sur les canaux bleu, vert et rouge produisent les bandes multicolores. |
| Question 1 · Créer une image blanche | `question1.py` | Construire une matrice de 256 lignes et 512 colonnes avec un seul canal en 16 bits. La valeur 65 535 représente le blanc. `creation_image.py` illustre aussi la génération de motifs en niveaux de gris et en couleur. |
| Question 2 · Créer un damier | `question2.py` | Reprendre le format de la question 1 et alterner des cases à 0 et à 65 535 pour obtenir un damier noir et blanc. |
| Question 3 · Créer un négatif | `question3.py` | Convertir une image couleur en niveaux de gris, inverser les intensités en calculant 255 moins la valeur de chaque pixel, puis enregistrer le négatif avec `imwrite`. |
| Question 4 · Changer d’espace colorimétrique | `question4.py` | Représenter une même image en RGB, HSV, YUV, CIELAB, CMY et XYZ pour comparer les composantes utilisées dans chaque espace. |
| Question 4 · Tracer un histogramme en niveaux de gris | `question4_2.py` | Regrouper les pixels par classes d’intensité avec `calcHist` et représenter leur fréquence par des barres. |
| Question 5 · Tracer les histogrammes couleur | `question5.py` | Calculer un histogramme pour chacun des canaux bleu, vert et rouge. Les afficher séparément, puis les superposer pour comparer leur répartition. |
| Question 6 · Actualiser un histogramme en direct | `question6.py` | Recalculer les histogrammes couleur à chaque image de la webcam pour observer l’effet des changements d’éclairage et de cadrage. |

## Défi 1 — Suivre une balle en 3D

Le suivi commence par un filtrage en HSV pour isoler la balle dans le flux de la webcam. Le masque permet de repérer son contour et d’en mesurer le centre et l’aire. Le centre donne la position dans l’image. La taille apparente de la balle sert à estimer sa profondeur et à suivre son déplacement dans les trois dimensions.

`defi1.py` affiche le flux, l’image filtrée, le masque et le contour détecté. Le script envoie les coordonnées du centre dans l’image et l’aire du contour en UDP à `127.0.0.1:5052`.

```powershell
.\.venv\Scripts\python.exe defi1.py
```

Présenter une balle dont la couleur correspond aux seuils HSV définis dans `hsvVals`. Utiliser Ctrl+C dans le terminal pour arrêter le script.

## Défi 2 — Dessiner avec la main

`defi2.py` suit le bout de l’index à partir du flux de la webcam. OpenCV utilise un masque pour superposer les traits au flux vidéo affiché en miroir. La palette permet de choisir une couleur, de prendre la gomme ou d’effacer le dessin.

```powershell
.\.venv\Scripts\python.exe defi2.py
```

| Geste ou touche | Action |
| --- | --- |
| Index levé et majeur baissé | Dessiner ou gommer sous la palette. |
| Index et majeur levés | Pointer un bouton de la palette pour le sélectionner. |
| `s` | Enregistrer le dessin sur fond blanc dans `mon_dessin.png`. Chaque sauvegarde remplace la précédente. |
| `c` | Effacer le dessin. |
| Échap | Quitter. |

## Installation et lancement

Depuis la racine du projet, ouvrir PowerShell avec Python 3.14 installé. Une webcam est nécessaire pour les exercices vidéo et les défis.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install opencv-python numpy cvzone==2.0.0 mediapipe==1.2.3
.\.venv\Scripts\python.exe question2.py
```

Pour lancer un autre exercice, remplacer `question2.py` par le nom du script souhaité. Dans les scripts qui chargent une photo, adapter le chemin passé à `imread`. Dans `question3.py` et `question4.py`, adapter aussi les chemins de sauvegarde passés à `imwrite`. Conserver `hand_landmarker.task` à la racine du projet.
