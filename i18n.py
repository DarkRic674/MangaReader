"""Traductions (fr / en / ja / es) et choix de police - sans dépendance Kivy."""
import os

LANGS = [('fr', 'Français'), ('en', 'English'), ('ja', '日本語'), ('es', 'Español')]

S = {
    'fr': {
        'library': 'Bibliothèque', 'add_folder': '+ Dossier', 'refresh': 'Actualiser',
        'search': 'Rechercher une série...', 'back': '< Retour', 'mark_all': 'Tout marquer lu',
        'empty': "Aucune série.\nAppuie sur « + Dossier » et choisis le dossier qui contient "
                 "tes mangas :\nDossier/Nom de la série/Chapitre (dossier d'images ou .cbz)",
        'read_prefix': 'Lire : ', 'resume_prefix': 'Reprendre : ', 'read_tag': '[lu]',
        'page_short': 'p.{p}/{n}', 'list_btn': '< Liste', 'mode_page': 'Page',
        'mode_scroll': 'Défil.', 'rtl_on': '<- Manga', 'rtl_off': 'Occident ->',
        'chap_prev': '|<  Chap.', 'chap_next': 'Chap.  >|', 'loading': 'Chargement...',
        'error': 'Erreur : {e}', 'no_images': 'Aucune image dans ce chapitre.',
        'pages_scroll': '{n} pages', 'credits': 'Crédits',
        'role_darkric': 'Pour l’idée de base, le développement et les tests.',
        'role_pinguinv11': 'Pour les tests et la chasse au bugs.',
        'empty_folder': 'Dossier vide.',
        'role_kirishowa': 'Pour le peaufinage et le portage Android.',
        'role_jericho': "Pour l'interface qui est basée sur ces travaux.",
        'settings': 'Paramètres', 'language': 'Langue',
        'splash_title': "Changer l'écran de démarrage",
        'splash_note': 'Appliqué au prochain lancement.',
        'splash_credit': 'MangaReader\npar DarkRic et Kirishowa',
        'choose_title': 'Dossier contenant tes mangas', 'cancel': 'Annuler',
        'choose': 'Choisir ce dossier',
        'none': 'Aucun', 'preview': 'Aperçu', 'none_preview': "L'appli s'ouvre directement sur la bibliothèque.",
        'theme_title': 'Changer la couleur de fond', 'theme_default': 'Défaut',
        'theme_turquoise': 'Turquoise', 'theme_dark': 'Sombre', 'theme_light': 'Lumineux',
        'folders_title': 'Dossiers de la bibliothèque', 'folders_note': 'Retire un dossier de la liste (tes fichiers ne sont pas supprimés).',
        'no_folders': 'Aucun dossier ajouté.', 'remove': 'Supprimer',
        'perm_btn': 'Autoriser l\'accès aux fichiers',
        'perm_all_files': "Pour lire tes mangas (.cbz, dossiers d'images), l'appli a besoin d'accéder aux fichiers de ton téléphone. Appuie sur « Autoriser » puis active l'option dans l'écran qui s'ouvre.",
        'perm_allow': 'Autoriser', 'perm_later': 'Plus tard',
    },
    'en': {
        'library': 'Library', 'add_folder': '+ Folder', 'refresh': 'Refresh',
        'search': 'Search a series...', 'back': '< Back', 'mark_all': 'Mark all as read',
        'empty': 'No series yet.\nTap "+ Folder" and choose the folder that contains your '
                 'manga:\nFolder/Series name/Chapter (image folder or .cbz)',
        'read_prefix': 'Read: ', 'resume_prefix': 'Resume: ', 'read_tag': '[read]',
        'page_short': 'p.{p}/{n}', 'list_btn': '< List', 'mode_page': 'Page',
        'mode_scroll': 'Scroll', 'rtl_on': '<- Manga', 'rtl_off': 'Western ->',
        'chap_prev': '|<  Ch.', 'chap_next': 'Ch.  >|', 'loading': 'Loading...',
        'error': 'Error: {e}', 'no_images': 'No images in this chapter.',
        'pages_scroll': '{n} pages', 'credits': 'Credits',
        'role_darkric': 'For the original idea, the development and the testing.',
        'role_pinguinv11': 'For the testing and bug hunting.',
        'empty_folder': 'Empty folder.',
        'role_kirishowa': 'For the polish and the Android port.',
        'role_jericho': 'For the interface, which is based on these works.',
        'settings': 'Settings', 'language': 'Language',
        'splash_title': 'Change the startup screen',
        'splash_note': 'Applied at the next launch.',
        'splash_credit': 'MangaReader\nby DarkRic and Kirishowa',
        'choose_title': 'Folder containing your manga', 'cancel': 'Cancel',
        'choose': 'Choose this folder',
        'none': 'None', 'preview': 'Preview', 'none_preview': 'The app opens directly on the library.',
        'theme_title': 'Change the background color', 'theme_default': 'Default',
        'theme_turquoise': 'Turquoise', 'theme_dark': 'Dark', 'theme_light': 'Bright',
        'folders_title': 'Library folders', 'folders_note': 'Removes a folder from the list (your files are not deleted).',
        'no_folders': 'No folder added.', 'remove': 'Remove',
        'perm_btn': 'Allow file access',
        'perm_all_files': 'To read your manga (.cbz, image folders), the app needs access to the files on your phone. Tap "Allow" then enable the option on the screen that opens.',
        'perm_allow': 'Allow', 'perm_later': 'Later',
    },
    'ja': {
        'library': 'ライブラリ', 'add_folder': '+ フォルダ', 'refresh': '更新',
        'search': 'シリーズを検索...', 'back': '< 戻る', 'mark_all': 'すべて既読にする',
        'empty': 'シリーズがありません。\n「+ フォルダ」を押して、マンガが入っているフォルダを選んでください：\n'
                 'フォルダ/シリーズ名/チャプター（画像フォルダまたは .cbz）',
        'read_prefix': '読む：', 'resume_prefix': '続きから：', 'read_tag': '[既読]',
        'page_short': 'p.{p}/{n}', 'list_btn': '< 一覧', 'mode_page': 'ページ',
        'mode_scroll': 'スクロール', 'rtl_on': '<- マンガ', 'rtl_off': '洋書 ->',
        'chap_prev': '|<  前章', 'chap_next': '次章  >|', 'loading': '読み込み中...',
        'error': 'エラー：{e}', 'no_images': 'この章に画像がありません。',
        'pages_scroll': '{n}ページ', 'credits': 'クレジット',
        'role_darkric': '原案、開発、テスト',
        'role_pinguinv11': 'テストとバグ探し',
        'empty_folder': '空のフォルダです。',
        'role_kirishowa': '仕上げとAndroid移植',
        'role_jericho': 'これらの作品を基にしたインターフェース',
        'settings': '設定', 'language': '言語',
        'splash_title': '起動画面を変更',
        'splash_note': '次回の起動時に反映されます。',
        'splash_credit': 'MangaReader\nDarkRic と Kirishowa 作',
        'choose_title': 'マンガが入っているフォルダ', 'cancel': 'キャンセル',
        'choose': 'このフォルダを選ぶ',
        'none': 'なし', 'preview': 'プレビュー', 'none_preview': 'アプリはライブラリを直接開きます。',
        'theme_title': '背景色を変更', 'theme_default': 'デフォルト',
        'theme_turquoise': 'ターコイズ', 'theme_dark': 'ダーク', 'theme_light': 'ライト',
        'folders_title': 'ライブラリのフォルダ', 'folders_note': 'リストからフォルダを外します（ファイルは削除されません）。',
        'no_folders': 'フォルダが追加されていません。', 'remove': '削除',
        'perm_btn': 'ファイルへのアクセスを許可',
        'perm_all_files': 'マンガ（.cbz や画像フォルダ）を読むには、端末内のファイルへのアクセスが必要です。「許可」を押し、開いた画面でオンにしてください。',
        'perm_allow': '許可', 'perm_later': 'あとで',
    },
    'es': {
        'library': 'Biblioteca', 'add_folder': '+ Carpeta', 'refresh': 'Actualizar',
        'search': 'Buscar una serie...', 'back': '< Volver', 'mark_all': 'Marcar todo como leído',
        'empty': 'No hay series.\nPulsa «+ Carpeta» y elige la carpeta que contiene tus '
                 'mangas:\nCarpeta/Nombre de la serie/Capítulo (carpeta de imágenes o .cbz)',
        'read_prefix': 'Leer: ', 'resume_prefix': 'Continuar: ', 'read_tag': '[leído]',
        'page_short': 'p.{p}/{n}', 'list_btn': '< Lista', 'mode_page': 'Página',
        'mode_scroll': 'Desplaz.', 'rtl_on': '<- Manga', 'rtl_off': 'Occidental ->',
        'chap_prev': '|<  Cap.', 'chap_next': 'Cap.  >|', 'loading': 'Cargando...',
        'error': 'Error: {e}', 'no_images': 'No hay imágenes en este capítulo.',
        'pages_scroll': '{n} páginas', 'credits': 'Créditos',
        'role_darkric': 'Por la idea original, el desarrollo y las pruebas.',
        'role_pinguinv11': 'Por las pruebas y la caza de errores.',
        'empty_folder': 'Carpeta vacía.',
        'role_kirishowa': 'Por el pulido y la adaptación a Android.',
        'role_jericho': 'Por la interfaz, que se basa en estos trabajos.',
        'settings': 'Ajustes', 'language': 'Idioma',
        'splash_title': 'Cambiar la pantalla de inicio',
        'splash_note': 'Se aplica en el próximo inicio.',
        'splash_credit': 'MangaReader\npor DarkRic y Kirishowa',
        'choose_title': 'Carpeta que contiene tus mangas', 'cancel': 'Cancelar',
        'choose': 'Elegir esta carpeta',
        'none': 'Ninguno', 'preview': 'Vista previa', 'none_preview': 'La app se abre directamente en la biblioteca.',
        'theme_title': 'Cambiar el color de fondo', 'theme_default': 'Predeterminado',
        'theme_turquoise': 'Turquesa', 'theme_dark': 'Oscuro', 'theme_light': 'Luminoso',
        'folders_title': 'Carpetas de la biblioteca', 'folders_note': 'Quita una carpeta de la lista (tus archivos no se borran).',
        'no_folders': 'No se ha añadido ninguna carpeta.', 'remove': 'Quitar',
        'perm_btn': 'Permitir el acceso a los archivos',
        'perm_all_files': 'Para leer tus mangas (.cbz, carpetas de imágenes), la app necesita acceder a los archivos del teléfono. Pulsa «Permitir» y activa la opción en la pantalla que se abre.',
        'perm_allow': 'Permitir', 'perm_later': 'Más tarde',
    },
}


def tr(lang, key, **kw):
    txt = S.get(lang, S['fr']).get(key)
    if txt is None:
        txt = S['fr'].get(key, key)
    return txt.format(**kw) if kw else txt


# Polices CJK présentes sur les systèmes courants (Roboto, la police de Kivy, n'a pas le japonais)
_JA_FONTS = [
    r'C:\Windows\Fonts\YuGothM.ttc', r'C:\Windows\Fonts\YuGothR.ttc',
    r'C:\Windows\Fonts\meiryo.ttc', r'C:\Windows\Fonts\msgothic.ttc',
    '/system/fonts/NotoSansCJK-Regular.ttc', '/system/fonts/NotoSansJP-Regular.otf',
    '/system/fonts/NotoSansJP-Regular.ttf', '/system/fonts/SourceHanSansJP-Regular.otf',
    '/system/fonts/DroidSansJapanese.ttf', '/system/fonts/DroidSansFallback.ttf',
    '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
    '/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc',
]


def find_font(lang):
    """'Roboto' (défaut Kivy) sauf pour le japonais : police système compatible."""
    if lang == 'ja':
        for p in _JA_FONTS:
            if os.path.exists(p):
                return p
    return 'Roboto'
