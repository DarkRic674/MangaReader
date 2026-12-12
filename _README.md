# Manga Reader (hors ligne)

Lecteur de manga sans pub, 100 % hors ligne, pour Windows et Android (Python + Kivy).
Au lancement : ton image s'affiche 3 secondes, puis la bibliothèque s'ouvre.

## Organiser tes fichiers
    MesMangas/
      Nom de la série/
        Chapitre 1.cbz          (ou un dossier d'images)
        Chapitre 2.cbz
      Autre série/
        Vol 01/ 001.jpg 002.jpg ...

Dans l'appli : « + Dossier » -> choisis `MesMangas`. Les couvertures, la page
en cours et les chapitres lus sont mémorisés automatiquement.

## Lecture
- Toucher le bord gauche/droit de l'écran (ou flèches du clavier) = page suivante/précédente
- Toucher le centre = afficher/masquer les barres
- Bouton « Page / Défil. » : mode page par page ou webtoon (défilement vertical)
- Bouton « <- Manga » : sens de lecture droite -> gauche (manga) ou gauche -> droite
- Échap / bouton Retour Android = revenir en arrière

## Paramètres (icône roue crantée)
- **Langue** : français (défaut), English, 日本語, Español.
- **Changer l'écran de démarrage** : Yuuki Konno (défaut), Pokégroupe, Argo, Mega Man, Shinon,
  Kirito & Asuna, Tsukasa, ou Aucun. Chaque ligne a un bouton **Aperçu** (plein écran, 3 s ou toucher pour fermer).
- **Changer la couleur de fond** : Défaut, Turquoise, Sombre, Lumineux.
  Les images sont dans `assets/` (`splash_*.jpg` + version `_wide` pour les écrans larges).
- **Crédits** : bouton en bas des paramètres.
- Le japonais utilise une police du système (Yu Gothic / Meiryo sous Windows, Noto sous Android).
- L'icône de l'exe / de l'APK est fixée à la compilation : elle ne change pas avec l'écran de démarrage.

## Tester sur PC
Utilise **Python 3.12** (les versions plus récentes n'ont pas toujours de Kivy précompilé,
d'où l'erreur « kivy_deps.gstreamer_dev »).
    py -3.12 -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python main.py

## Créer le .exe (sous Windows)
Double-clique `build_exe.bat` -> `dist\MangaReader.exe` (icône = assets\icon.ico).
La configuration est dans `MangaReader.spec`.

## Créer l'APK (Linux / WSL2 Ubuntu)
IMPORTANT sous WSL : copie le projet dans le dossier Linux (pas dans /mnt/c, trop lent et le nom
du dossier ne doit pas contenir d'espaces ni de parenthèses), et utilise un environnement virtuel.

    sudo apt update
    sudo apt install -y python3-venv python3-pip git zip unzip openjdk-17-jdk autoconf libtool \
        pkg-config zlib1g-dev libncurses-dev cmake libffi-dev libssl-dev build-essential
    cp -r "/mnt/c/Users/TON_NOM/Downloads/MangaReader" ~/MangaReader
    cd ~/MangaReader
    python3 -m venv ~/venv-apk
    source ~/venv-apk/bin/activate
    pip install --upgrade pip
    pip install buildozer cython
    buildozer android debug

L'APK est créé dans `bin/` (récupère-le avec `cp bin/*.apk /mnt/c/Users/TON_NOM/Downloads/`).
Le premier build est long (20-40 min). À chaque nouvelle session : `source ~/venv-apk/bin/activate`.

## Créer l'APK sans rien installer (GitHub Actions)
1. Crée un dépôt GitHub (privé conseillé) et envoie-y le contenu de ce dossier
   (y compris `.github/workflows/build-apk.yml`).
2. Onglet **Actions** > **Build APK** > **Run workflow**. Compte ~20-40 min.
3. Quand c'est vert : ouvre l'exécution > section **Artifacts** > télécharge `MangaReader-apk`.

## Android : accès aux fichiers
Au premier lancement, accepte l'accès au stockage. Sur Android 11+, si le dossier
n'est pas visible, place tes mangas dans `Téléchargements` ou donne à l'appli
« Accès à tous les fichiers » dans Paramètres > Applications > Manga Reader.
