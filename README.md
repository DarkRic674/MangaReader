# MangaReader

🇫🇷 [Français](#-français) · 🇬🇧 [English](#-english) · 🇯🇵 [日本語](#-日本語) · 🇪🇸 [Español](#-español)

---

## 🇫🇷 Français

**Lecteur de manga 100 % hors ligne, sans publicité.**  
Disponible pour **Windows** et **Android**, développé en Python + Kivy.

Au lancement, une image de démarrage s’affiche pendant 3 secondes, puis la bibliothèque s’ouvre automatiquement.

### Fonctionnalités

- Lecture entièrement hors ligne
- Support des fichiers `.cbz` et des dossiers d’images
- Mode **page par page** ou **webtoon** (défilement vertical)
- Sens de lecture : manga (droite → gauche) ou occidental (gauche → droite)
- Mémorisation automatique de la progression (page en cours, chapitres lus, couvertures)
- Interface multilingue : Français, English, 日本語, Español
- Écrans de démarrage personnalisables
- Thèmes de couleur (fond)

### Organiser tes fichiers

Structure recommandée :

```
MesMangas/
├── Nom de la série/
│   ├── Chapitre 1.cbz
│   ├── Chapitre 2.cbz
│   └── ...
└── Autre série/
    └── Vol 01/
        ├── 001.jpg
        ├── 002.jpg
        └── ...
```

Dans l’application : clique sur **« + Dossier »** et sélectionne le dossier `MesMangas`.  
Les couvertures, la page en cours et les chapitres lus sont mémorisés automatiquement.

### Lecture

| Action                        | Commande                                      |
|-------------------------------|-----------------------------------------------|
| Page suivante / précédente    | Toucher le bord gauche ou droit de l’écran, ou flèches du clavier |
| Afficher / masquer les barres | Toucher le centre de l’écran                  |
| Mode page / défilement        | Bouton « Page / Défil. »                      |
| Sens de lecture               | Bouton « ← Manga »                            |
| Retour                        | Échap ou bouton Retour Android                |

### Paramètres

Accessible via l’icône de roue crantée.

- **Langue** : Français (par défaut), English, 日本語, Español
- **Écran de démarrage** : Yuuki Konno (défaut), Pokégroupe, Argo, Mega Man, Shinon, Kirito & Asuna, Tsukasa, ou Aucun  
  Chaque option dispose d’un bouton **Aperçu** (plein écran pendant 3 s, ou toucher pour fermer)
- **Couleur de fond** : Défaut, Turquoise, Sombre, Lumineux  
  Les images se trouvent dans le dossier `assets/` (`splash_*.jpg` + versions `_wide` pour les écrans larges)
- **Crédits** : bouton en bas de l’écran des paramètres

> Le japonais utilise une police système (Yu Gothic / Meiryo sous Windows, Noto sous Android).  
> L’icône de l’exécutable / de l’APK est définie à la compilation et ne change pas avec l’écran de démarrage.

### Tester sur PC (Windows)

**Important** : utilise **Python 3.12** (les versions plus récentes n’ont pas toujours les dépendances Kivy précompilées).

```bash
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Créer le .exe (Windows)

Double-clique sur `build_exe.bat`  
→ le fichier `dist\MangaReader.exe` est généré  
(icône définie dans `assets\icon.ico`).

La configuration se trouve dans `MangaReader.spec`.

### Créer l’APK (Linux / WSL2 Ubuntu)

**Important sous WSL** :  
copie le projet dans un dossier Linux (pas dans `/mnt/c`, trop lent).  
Le nom du dossier ne doit contenir **ni espaces ni parenthèses**.

```bash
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
```

L’APK est créé dans le dossier `bin/`.  
Pour le récupérer :

```bash
cp bin/*.apk /mnt/c/Users/TON_NOM/Downloads/
```

Le premier build peut prendre 20 à 40 minutes.  
À chaque nouvelle session, réactive l’environnement :

```bash
source ~/venv-apk/bin/activate
```

### Créer l’APK sans rien installer (GitHub Actions)

1. Crée un dépôt GitHub (privé recommandé) et envoie-y le contenu du projet  
   (y compris le fichier `.github/workflows/build-apk.yml`)
2. Onglet **Actions** → **Build APK** → **Run workflow**  
   (compte environ 20-40 min)
3. Une fois terminé : ouvre l’exécution → section **Artifacts** → télécharge `MangaReader-apk`

### Android : accès aux fichiers

Au premier lancement, accepte la permission d’accès au stockage.

Sur **Android 11+**, si le dossier n’est pas visible :
- place tes mangas dans le dossier `Téléchargements`, **ou**
- donne à l’application l’autorisation « Accès à tous les fichiers »  
  (Paramètres → Applications → MangaReader → Autorisations)

---

## 🇬🇧 English

**100% offline manga reader, no ads.**  
Available for **Windows** and **Android**, built with Python + Kivy.

On launch, a splash screen is displayed for 3 seconds, then the library opens automatically.

### Features

- Fully offline reading
- Supports `.cbz` files and image folders
- **Page-by-page** mode or **webtoon** mode (vertical scrolling)
- Reading direction: manga (right → left) or western (left → right)
- Automatic progress saving (current page, read chapters, covers)
- Multilingual interface: Français, English, 日本語, Español
- Customizable splash screens
- Background color themes

### Organize your files

Recommended structure:

```
MyMangas/
├── Series Name/
│   ├── Chapter 1.cbz
│   ├── Chapter 2.cbz
│   └── ...
└── Another Series/
    └── Vol 01/
        ├── 001.jpg
        ├── 002.jpg
        └── ...
```

In the app: click **« + Folder »** and select the `MyMangas` folder.  
Covers, current page, and read chapters are saved automatically.

### Reading

| Action                     | Command                                           |
|----------------------------|---------------------------------------------------|
| Next / Previous page       | Tap left or right edge of the screen, or arrow keys |
| Show / Hide bars           | Tap the center of the screen                      |
| Page / Scroll mode         | « Page / Scroll » button                          |
| Reading direction          | « ← Manga » button                                |
| Back                       | Esc key or Android Back button                    |

### Settings

Accessible via the gear icon.

- **Language**: Français (default), English, 日本語, Español
- **Splash screen**: Yuuki Konno (default), Pokégroupe, Argo, Mega Man, Shinon, Kirito & Asuna, Tsukasa, or None  
  Each option has a **Preview** button (full screen for 3 s, or tap to close)
- **Background color**: Default, Turquoise, Dark, Light  
  Images are located in the `assets/` folder (`splash_*.jpg` + `_wide` versions for large screens)
- **Credits**: button at the bottom of the settings screen

> Japanese uses a system font (Yu Gothic / Meiryo on Windows, Noto on Android).  
> The executable / APK icon is set at build time and does not change with the splash screen.

### Test on PC (Windows)

**Important**: use **Python 3.12** (newer versions often lack precompiled Kivy dependencies).

```bash
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Build the .exe (Windows)

Double-click `build_exe.bat`  
→ generates `dist\MangaReader.exe`  
(icon defined in `assets\icon.ico`).

Configuration is in `MangaReader.spec`.

### Build the APK (Linux / WSL2 Ubuntu)

**Important under WSL**:  
copy the project into a Linux folder (not under `/mnt/c`, too slow).  
The folder name must contain **no spaces and no parentheses**.

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip git zip unzip openjdk-17-jdk autoconf libtool \
    pkg-config zlib1g-dev libncurses-dev cmake libffi-dev libssl-dev build-essential

cp -r "/mnt/c/Users/YOUR_NAME/Downloads/MangaReader" ~/MangaReader
cd ~/MangaReader

python3 -m venv ~/venv-apk
source ~/venv-apk/bin/activate
pip install --upgrade pip
pip install buildozer cython

buildozer android debug
```

The APK is created in the `bin/` folder.  
To retrieve it:

```bash
cp bin/*.apk /mnt/c/Users/YOUR_NAME/Downloads/
```

The first build can take 20 to 40 minutes.  
On each new session, reactivate the environment:

```bash
source ~/venv-apk/bin/activate
```

### Build the APK without installing anything (GitHub Actions)

1. Create a GitHub repository (private recommended) and upload the project content  
   (including `.github/workflows/build-apk.yml`)
2. Go to the **Actions** tab → **Build APK** → **Run workflow**  
   (takes about 20-40 min)
3. Once finished: open the run → **Artifacts** section → download `MangaReader-apk`

### Android: file access

On first launch, accept the storage access permission.

On **Android 11+**, if the folder is not visible:
- place your mangas in the `Downloads` folder, **or**
- grant the app “All files access”  
  (Settings → Apps → MangaReader → Permissions)

---

## 🇯🇵 日本語

**完全オフラインのマンガリーダー。広告なし。**  
**Windows** と **Android** 対応。Python + Kivy で開発。

起動時にスプラッシュ画像が3秒間表示され、その後ライブラリが自動的に開きます。

### 機能

- 完全オフラインでの閲覧
- `.cbz` ファイルと画像フォルダに対応
- **ページ送り** モードと **ウェブトゥーン** モード（縦スクロール）
- 読み方向：マンガ（右 → 左）または西洋式（左 → 右）
- 進捗の自動保存（現在のページ、読了チャプター、カバー）
- 多言語対応：Français, English, 日本語, Español
- スプラッシュ画面のカスタマイズ
- 背景色テーマ

### ファイルの整理

推奨されるフォルダ構成：

```
MyMangas/
├── シリーズ名/
│   ├── Chapter 1.cbz
│   ├── Chapter 2.cbz
│   └── ...
└── 別のシリーズ/
    └── Vol 01/
        ├── 001.jpg
        ├── 002.jpg
        └── ...
```

アプリ内で **「+ フォルダ」** をタップし、`MyMangas` フォルダを選択してください。  
カバー、現在のページ、読了チャプターは自動的に保存されます。

### 閲覧操作

| 操作                     | 方法                                              |
|--------------------------|---------------------------------------------------|
| 次のページ / 前のページ  | 画面の左右端をタップ、またはキーボードの矢印キー  |
| バーの表示 / 非表示      | 画面中央をタップ                                  |
| ページ / スクロール切替  | 「Page / Scroll」ボタン                           |
| 読み方向                 | 「← Manga」ボタン                                 |
| 戻る                     | Escキー または Androidの戻るボタン                |

### 設定

歯車アイコンからアクセスできます。

- **言語**：Français（デフォルト）、English、日本語、Español
- **スプラッシュ画面**：Yuuki Konno（デフォルト）、Pokégroupe、Argo、Mega Man、Shinon、Kirito & Asuna、Tsukasa、またはなし  
  各項目に **プレビュー** ボタンがあります（3秒間全画面表示、またはタップで閉じる）
- **背景色**：デフォルト、ターコイズ、ダーク、ライト  
  画像は `assets/` フォルダにあります（`splash_*.jpg` + ワイド画面用の `_wide` バージョン）
- **クレジット**：設定画面下部のボタン

> 日本語表示にはシステムフォントを使用します（Windows：Yu Gothic / Meiryo、Android：Noto）。  
> 実行ファイル / APK のアイコンはビルド時に固定され、スプラッシュ画面とは連動しません。

### PCでテスト（Windows）

**重要**： **Python 3.12** を使用してください（それ以降のバージョンでは Kivy の依存関係が事前コンパイルされていない場合があります）。

```bash
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### .exe の作成（Windows）

`build_exe.bat` をダブルクリック  
→ `dist\MangaReader.exe` が生成されます  
（アイコンは `assets\icon.ico` で指定）。

設定ファイルは `MangaReader.spec` です。

### APK の作成（Linux / WSL2 Ubuntu）

**WSL 使用時の注意**：  
プロジェクトを Linux 側のフォルダにコピーしてください（`/mnt/c` 配下は遅すぎます）。  
フォルダ名に **スペースや括弧を含めない** でください。

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip git zip unzip openjdk-17-jdk autoconf libtool \
    pkg-config zlib1g-dev libncurses-dev cmake libffi-dev libssl-dev build-essential

cp -r "/mnt/c/Users/YOUR_NAME/Downloads/MangaReader" ~/MangaReader
cd ~/MangaReader

python3 -m venv ~/venv-apk
source ~/venv-apk/bin/activate
pip install --upgrade pip
pip install buildozer cython

buildozer android debug
```

APK は `bin/` フォルダに作成されます。  
取得するには：

```bash
cp bin/*.apk /mnt/c/Users/YOUR_NAME/Downloads/
```

初回ビルドは 20〜40 分かかる場合があります。  
新しいセッションごとに環境を有効化してください：

```bash
source ~/venv-apk/bin/activate
```

### 何もインストールせずに APK を作成（GitHub Actions）

1. GitHub リポジトリを作成（プライベート推奨）し、プロジェクトをアップロード  
   （`.github/workflows/build-apk.yml` を含む）
2. **Actions** タブ → **Build APK** → **Run workflow**  
   （約 20〜40 分）
3. 完了後：実行結果を開き → **Artifacts** セクションから `MangaReader-apk` をダウンロード

### Android：ファイルアクセス

初回起動時にストレージアクセスの許可を受け入れてください。

**Android 11以降** でフォルダが見えない場合：
- マンガを `Downloads` フォルダに置く、**または**
- アプリに「すべてのファイルへのアクセス」を許可する  
  （設定 → アプリ → MangaReader → 権限）

---

## 🇪🇸 Español

**Lector de manga 100 % offline, sin anuncios.**  
Disponible para **Windows** y **Android**, desarrollado con Python + Kivy.

Al iniciar, se muestra una imagen de inicio durante 3 segundos y luego se abre automáticamente la biblioteca.

### Características

- Lectura completamente offline
- Soporte para archivos `.cbz` y carpetas de imágenes
- Modo **página a página** o modo **webtoon** (desplazamiento vertical)
- Dirección de lectura: manga (derecha → izquierda) u occidental (izquierda → derecha)
- Guardado automático del progreso (página actual, capítulos leídos, portadas)
- Interfaz multilingüe: Français, English, 日本語, Español
- Pantallas de inicio personalizables
- Temas de color de fondo

### Organizar tus archivos

Estructura recomendada:

```
MisMangas/
├── Nombre de la serie/
│   ├── Capítulo 1.cbz
│   ├── Capítulo 2.cbz
│   └── ...
└── Otra serie/
    └── Vol 01/
        ├── 001.jpg
        ├── 002.jpg
        └── ...
```

En la aplicación: pulsa **« + Carpeta »** y selecciona la carpeta `MisMangas`.  
Las portadas, la página actual y los capítulos leídos se guardan automáticamente.

### Lectura

| Acción                      | Comando                                             |
|-----------------------------|-----------------------------------------------------|
| Página siguiente / anterior | Tocar el borde izquierdo o derecho de la pantalla, o flechas del teclado |
| Mostrar / ocultar barras    | Tocar el centro de la pantalla                      |
| Modo página / desplazamiento| Botón « Página / Despl. »                           |
| Dirección de lectura        | Botón « ← Manga »                                   |
| Volver                      | Tecla Esc o botón Atrás de Android                  |

### Ajustes

Accesible desde el icono de engranaje.

- **Idioma**: Français (por defecto), English, 日本語, Español
- **Pantalla de inicio**: Yuuki Konno (por defecto), Pokégroupe, Argo, Mega Man, Shinon, Kirito & Asuna, Tsukasa, o Ninguna  
  Cada opción tiene un botón **Vista previa** (pantalla completa durante 3 s, o tocar para cerrar)
- **Color de fondo**: Por defecto, Turquesa, Oscuro, Claro  
  Las imágenes se encuentran en la carpeta `assets/` (`splash_*.jpg` + versiones `_wide` para pantallas grandes)
- **Créditos**: botón en la parte inferior de la pantalla de ajustes

> El japonés utiliza una fuente del sistema (Yu Gothic / Meiryo en Windows, Noto en Android).  
> El icono del ejecutable / APK se fija en la compilación y no cambia con la pantalla de inicio.

### Probar en PC (Windows)

**Importante**: usa **Python 3.12** (las versiones más recientes no siempre tienen las dependencias de Kivy precompiladas).

```bash
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Crear el .exe (Windows)

Haz doble clic en `build_exe.bat`  
→ se genera `dist\MangaReader.exe`  
(el icono se define en `assets\icon.ico`).

La configuración está en `MangaReader.spec`.

### Crear el APK (Linux / WSL2 Ubuntu)

**Importante bajo WSL**:  
copia el proyecto a una carpeta de Linux (no en `/mnt/c`, es demasiado lento).  
El nombre de la carpeta no debe contener **espacios ni paréntesis**.

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip git zip unzip openjdk-17-jdk autoconf libtool \
    pkg-config zlib1g-dev libncurses-dev cmake libffi-dev libssl-dev build-essential

cp -r "/mnt/c/Users/TU_NOMBRE/Downloads/MangaReader" ~/MangaReader
cd ~/MangaReader

python3 -m venv ~/venv-apk
source ~/venv-apk/bin/activate
pip install --upgrade pip
pip install buildozer cython

buildozer android debug
```

El APK se crea en la carpeta `bin/`.  
Para recuperarlo:

```bash
cp bin/*.apk /mnt/c/Users/TU_NOMBRE/Downloads/
```

La primera compilación puede tardar entre 20 y 40 minutos.  
En cada nueva sesión, reactiva el entorno:

```bash
source ~/venv-apk/bin/activate
```

### Crear el APK sin instalar nada (GitHub Actions)

1. Crea un repositorio en GitHub (privado recomendado) y sube el contenido del proyecto  
   (incluyendo `.github/workflows/build-apk.yml`)
2. Pestaña **Actions** → **Build APK** → **Run workflow**  
   (tarda unos 20-40 min)
3. Una vez terminado: abre la ejecución → sección **Artifacts** → descarga `MangaReader-apk`

### Android: acceso a archivos

En el primer inicio, acepta el permiso de acceso al almacenamiento.

En **Android 11+**, si la carpeta no es visible:
- coloca tus mangas en la carpeta `Descargas`, **o**
- otorga a la aplicación el permiso «Acceso a todos los archivos»  
  (Ajustes → Aplicaciones → MangaReader → Permisos)
