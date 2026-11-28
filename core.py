"""Logique du lecteur (sans interface) : bibliothèque, chapitres, archives, progression."""
import hashlib
import json
import os
import re
import shutil
import zipfile

IMG_EXT = ('.jpg', '.jpeg', '.png', '.webp', '.gif', '.bmp')
ARCHIVE_EXT = ('.cbz', '.zip', '.cbr', '.rar')


def natural_key(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]


def is_img(name):
    return name.lower().endswith(IMG_EXT)


def is_archive(name):
    return name.lower().endswith(ARCHIVE_EXT)


def _md5(text):
    return hashlib.md5(text.encode('utf-8')).hexdigest()[:16]


# ---------------------------------------------------------------- bibliothèque
def list_series(root):
    """Chaque sous-dossier de `root` est une série."""
    if not os.path.isdir(root):
        return []
    out = []
    for name in sorted(os.listdir(root), key=natural_key):
        p = os.path.join(root, name)
        if os.path.isdir(p) and not name.startswith('.'):
            out.append({'name': name, 'path': p})
    return out


def list_chapters(series_path):
    """Chapitres = archives (cbz/cbr/zip/rar) ou sous-dossiers contenant des images.
    Si le dossier contient directement des images, c'est un chapitre unique."""
    chapters = []
    direct_imgs = False
    for name in sorted(os.listdir(series_path), key=natural_key):
        if name.startswith('.'):
            continue
        p = os.path.join(series_path, name)
        if os.path.isdir(p):
            chapters.append({'name': name, 'path': p})
        elif is_archive(name):
            chapters.append({'name': os.path.splitext(name)[0], 'path': p})
        elif is_img(name):
            direct_imgs = True
    if not chapters and direct_imgs:
        chapters.append({'name': os.path.basename(series_path), 'path': series_path})
    return chapters


# ---------------------------------------------------------------- archives
def _open_archive(path):
    low = path.lower()
    if low.endswith(('.cbz', '.zip')):
        return zipfile.ZipFile(path)
    try:
        import rarfile  # nécessite aussi l'outil `unrar` / `unar` / `bsdtar`
    except ImportError:
        raise RuntimeError("Le format CBR/RAR demande le module 'rarfile' et l'outil 'unrar'. "
                           "Convertis le fichier en CBZ ou installe-les.")
    return rarfile.RarFile(path)


def _archive_images(arc):
    names = [n for n in arc.namelist() if is_img(n) and not n.endswith('/')
             and '__MACOSX' not in n]
    return sorted(names, key=natural_key)


def chapter_pages(path, cache_dir):
    """Retourne la liste ordonnée des fichiers images d'un chapitre
    (extrait l'archive dans le cache si besoin)."""
    if os.path.isdir(path):
        files = [os.path.join(path, f) for f in sorted(os.listdir(path), key=natural_key)
                 if is_img(f)]
        return files
    out = os.path.join(cache_dir, 'chapters', _md5(path + str(os.path.getmtime(path))))
    done = os.path.join(out, '.done')
    if not os.path.exists(done):
        shutil.rmtree(out, ignore_errors=True)
        os.makedirs(out, exist_ok=True)
        with _open_archive(path) as arc:
            for i, name in enumerate(_archive_images(arc)):
                ext = os.path.splitext(name)[1].lower()
                with arc.open(name) as src, open(os.path.join(out, f'{i:05d}{ext}'), 'wb') as dst:
                    shutil.copyfileobj(src, dst)
        open(done, 'w').close()
    return [os.path.join(out, f) for f in sorted(os.listdir(out)) if is_img(f)]


def get_cover(series_path, cache_dir):
    """Image de couverture = 1re page du 1er chapitre (mise en cache)."""
    cdir = os.path.join(cache_dir, 'covers')
    os.makedirs(cdir, exist_ok=True)
    chapters = list_chapters(series_path)
    if not chapters:
        return None
    first = chapters[0]['path']
    if os.path.isdir(first):
        pages = [f for f in sorted(os.listdir(first), key=natural_key) if is_img(f)]
        return os.path.join(first, pages[0]) if pages else None
    target = os.path.join(cdir, _md5(first) + '.img')
    for f in os.listdir(cdir):
        if f.startswith(_md5(first)):
            return os.path.join(cdir, f)
    try:
        with _open_archive(first) as arc:
            imgs = _archive_images(arc)
            if not imgs:
                return None
            ext = os.path.splitext(imgs[0])[1].lower()
            target = os.path.join(cdir, _md5(first) + ext)
            with arc.open(imgs[0]) as src, open(target, 'wb') as dst:
                shutil.copyfileobj(src, dst)
        return target
    except Exception:
        return None


def clear_cache(cache_dir):
    shutil.rmtree(os.path.join(cache_dir, 'chapters'), ignore_errors=True)


# ---------------------------------------------------------------- stockage
class Store:
    """Réglages + progression, enregistrés dans un fichier JSON."""

    def __init__(self, folder):
        os.makedirs(folder, exist_ok=True)
        self.file = os.path.join(folder, 'library.json')
        self.data = {'roots': [], 'progress': {}, 'rtl': False, 'mode': 'page',
                     'lang': 'fr', 'splash': 'yuuki', 'theme': 'default'}
        if os.path.exists(self.file):
            try:
                with open(self.file, encoding='utf-8') as f:
                    self.data.update(json.load(f))
            except Exception:
                pass
        # v2 : le sens de lecture par défaut est désormais « occidental » (une seule fois)
        if not self.data.get('rtl_v2'):
            self.data['rtl'] = False
            self.data['rtl_v2'] = True
            self.save()

    def save(self):
        with open(self.file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=1)

    # progression : {chemin_chapitre: {"page": n, "total": N}}
    def set_progress(self, chapter_path, page, total):
        self.data['progress'][chapter_path] = {'page': page, 'total': total}
        self.save()

    def get_progress(self, chapter_path):
        return self.data['progress'].get(chapter_path)

    def is_read(self, chapter_path):
        p = self.get_progress(chapter_path)
        return bool(p and p['total'] and p['page'] >= p['total'] - 1)

    def last_chapter(self, chapters):
        """Premier chapitre non terminé (ou le dernier commencé)."""
        for ch in chapters:
            if not self.is_read(ch['path']):
                return ch
        return chapters[-1] if chapters else None


# ---------------------------------------------------------------- écrans de démarrage
# (id, nom affiché, fichier, version large optionnelle) - dans le dossier assets/
SPLASHES = [
    ('yuuki', 'Yuuki Konno', 'splash.png', 'splash_wide.png'),
    ('pokegroupe', 'Pokégroupe', 'splash_pokegroupe.jpg', 'splash_pokegroupe_wide.jpg'),
    ('argo', 'Argo', 'splash_argo.jpg', 'splash_argo_wide.jpg'),
    ('megaman', 'Mega Man', 'splash_megaman.jpg', 'splash_megaman_wide.jpg'),
    ('shinon', 'Shinon', 'splash_shinon.jpg', 'splash_shinon_wide.jpg'),
    ('kirito_asuna', 'Kirito & Asuna', 'splash_kirito_asuna.jpg', 'splash_kirito_asuna_wide.jpg'),
    ('tsukasa', 'Tsukasa', 'splash_tsukasa.jpg', 'splash_tsukasa_wide.jpg'),
]


def available_splashes(assets_dir):
    """Écrans de démarrage dont l'image est bien présente."""
    out = []
    for sid, name, f, wide in SPLASHES:
        fp = os.path.join(assets_dir, f)
        if os.path.exists(fp):
            wp = os.path.join(assets_dir, wide) if wide else None
            out.append({'id': sid, 'name': name, 'file': fp,
                        'wide': wp if wp and os.path.exists(wp) else None})
    return out


# ---------------------------------------------------------------- thèmes de couleur
THEMES = {
    'default': dict(bg=(0.09, 0.10, 0.17, 1), bar=(0.06, 0.07, 0.13, 1), card=(0.13, 0.15, 0.25, 1),
                    dim=(0.09, 0.11, 0.18, 1), accent=(0.89, 0.25, 0.35, 1),
                    text=(1, 1, 1, 1), muted=(0.70, 0.70, 0.80, 1)),
    'turquoise': dict(bg=(0.03, 0.19, 0.21, 1), bar=(0.02, 0.13, 0.15, 1), card=(0.06, 0.29, 0.31, 1),
                      dim=(0.04, 0.22, 0.24, 1), accent=(0.0, 0.60, 0.56, 1),
                      text=(1, 1, 1, 1), muted=(0.65, 0.85, 0.85, 1)),
    'dark': dict(bg=(0.03, 0.03, 0.04, 1), bar=(0.0, 0.0, 0.0, 1), card=(0.11, 0.11, 0.13, 1),
                 dim=(0.07, 0.07, 0.08, 1), accent=(0.89, 0.25, 0.35, 1),
                 text=(0.95, 0.95, 0.97, 1), muted=(0.60, 0.60, 0.66, 1)),
    'light': dict(bg=(0.95, 0.96, 0.99, 1), bar=(0.80, 0.84, 0.93, 1), card=(0.86, 0.89, 0.96, 1),
                  dim=(0.91, 0.93, 0.97, 1), accent=(0.89, 0.25, 0.35, 1),
                  text=(0.08, 0.10, 0.18, 1), muted=(0.38, 0.40, 0.50, 1)),
}
THEME_ORDER = ['default', 'turquoise', 'dark', 'light']
