"""Lecteur de manga hors ligne (Windows / Android) - Kivy.
Lit des dossiers d'images et des archives CBZ/ZIP (CBR/RAR avec 'rarfile')."""
import os
import sys
import threading

from kivy.config import Config

try:                                  # Windows : indispensable pour le sélecteur de dossier (PyInstaller)
    import win32timezone  # noqa: F401
except Exception:
    pass

_ANDROID = 'ANDROID_ARGUMENT' in os.environ or hasattr(sys, 'getandroidapilevel')
if not _ANDROID:
    Config.set('graphics', 'fullscreen', 'auto')   # plein écran au démarrage (F11 pour basculer)
    Config.set('graphics', 'resizable', '1')
    Config.set('input', 'mouse', 'mouse,disable_multitouch')   # supprime le rond rouge au clic

from kivy.animation import Animation
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import (BooleanProperty, ListProperty, NumericProperty,
                             ObjectProperty, StringProperty)
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.modalview import ModalView
from kivy.uix.screenmanager import FadeTransition, NoTransition, Screen, ScreenManager

import core
import i18n

ANDROID = 'ANDROID_ARGUMENT' in os.environ or hasattr(sys, 'getandroidapilevel')


def res(rel):
    """Chemin d'une ressource (compatible PyInstaller)."""
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel)


KV = r'''
#:import dp kivy.metrics.dp

<Label>:
    font_name: app.font

<TextInput>:
    font_name: app.font

<Bar@BoxLayout>:
    size_hint_y: None
    height: dp(52)
    padding: dp(8), dp(6)
    spacing: dp(8)
    canvas.before:
        Color:
            rgba: app.c_bar
        Rectangle:
            pos: self.pos
            size: self.size

<Btn@Button>:
    background_normal: ''
    background_color: app.c_card
    color: app.c_text
    size_hint_x: None
    width: dp(110)
    font_size: '13sp'
    shorten: True
    text_size: self.width - dp(6), self.height
    halign: 'center'
    valign: 'middle'

<LangButton>:
    background_normal: ''
    font_name: self.fname

<AccentBtn@Button>:
    background_normal: ''
    background_color: app.c_accent
    color: 1, 1, 1, 1
    bold: True

<SplashView>:
    orientation: 'vertical'
    canvas.before:
        Color:
            rgba: 1, 1, 1, 1
        Rectangle:
            pos: self.pos
            size: self.size
    Image:
        source: root.source
        fit_mode: 'cover'
    Label:
        text: app.tr('splash_credit', app.lang)
        color: 0, 0, 0, 1
        font_size: '12sp'
        halign: 'center'
        valign: 'middle'
        size_hint_y: None
        height: dp(42)
        canvas.before:
            Color:
                rgba: 1, 1, 1, 1
            Rectangle:
                pos: self.pos
                size: self.size

<SplashScreen>:
    name: 'splash'
    SplashView:
        source: app.splash_path

<LibraryScreen>:
    name: 'library'
    canvas.before:
        Color:
            rgba: app.c_bg
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        orientation: 'vertical'
        Bar:
            spacing: dp(4)
            Label:
                text: app.tr('library', app.lang)
                color: app.c_text
                bold: True
                font_size: '16sp'
                halign: 'left'
                text_size: self.size
                valign: 'middle'
                shorten: True
            Btn:
                text: app.tr('add_folder', app.lang)
                font_size: '12sp'
                width: dp(72)
                on_release: root.add_folder()
            Btn:
                text: app.tr('refresh', app.lang)
                font_size: '12sp'
                width: dp(80)
                on_release: root.refresh()
            Btn:
                width: dp(40)
                on_release: app.go('settings')
                Image:
                    source: app.gear_path
                    size_hint: None, None
                    size: dp(26), dp(26)
                    center: self.parent.center
        BoxLayout:
            size_hint_y: None
            height: dp(44)
            padding: dp(8), dp(4)
            TextInput:
                id: search
                hint_text: app.tr('search', app.lang)
                multiline: False
                background_color: app.c_card
                foreground_color: app.c_text
                hint_text_color: app.c_muted
                cursor_color: app.c_accent
                on_text: root.filter(self.text)
        Label:
            id: empty
            text: '' if root.has_series else app.tr('empty', app.lang)
            color: app.c_muted
            halign: 'center'
            text_size: self.width - dp(40), None
            size_hint_y: None if root.has_series else 1
            height: 0 if root.has_series else self.texture_size[1]
            opacity: 0 if root.has_series else 1
        ScrollView:
            do_scroll_x: False
            bar_width: dp(6)
            GridLayout:
                id: grid
                cols: max(2, int(self.width / dp(170)))
                size_hint_y: None
                height: self.minimum_height
                padding: dp(10)
                spacing: dp(10)
                row_default_height: dp(260)
                row_force_default: True

<SeriesCard>:
    orientation: 'vertical'
    canvas.before:
        Color:
            rgba: app.c_card
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(8)]
    padding: dp(6)
    spacing: dp(4)
    Image:
        id: cover
        source: root.cover
        fit_mode: 'cover'
        opacity: 1 if root.cover else 0.25
    Label:
        text: root.title
        color: app.c_text
        size_hint_y: None
        height: dp(40)
        font_size: '13sp'
        halign: 'center'
        valign: 'middle'
        text_size: self.width, self.height
        shorten: True
        shorten_from: 'right'
        max_lines: 2

<SeriesScreen>:
    name: 'series'
    canvas.before:
        Color:
            rgba: app.c_bg
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        orientation: 'vertical'
        Bar:
            Btn:
                text: app.tr('back', app.lang)
                width: dp(90)
                on_release: app.go('library')
            Label:
                text: root.title
                color: app.c_text
                bold: True
                font_size: '17sp'
                halign: 'left'
                valign: 'middle'
                text_size: self.size
                shorten: True
        BoxLayout:
            size_hint_y: None
            height: dp(60) if root.chapters else 0
            opacity: 1 if root.chapters else 0
            disabled: not root.chapters
            padding: dp(10), dp(8)
            spacing: dp(8)
            AccentBtn:
                text: root.resume_text
                on_release: root.resume()
            Btn:
                text: app.tr('mark_all', app.lang)
                width: dp(150)
                on_release: root.mark_all()
        Label:
            text: '' if root.chapters else app.tr('empty_folder', app.lang)
            color: app.c_muted
            size_hint_y: None
            height: 0 if root.chapters else dp(48)
            opacity: 0 if root.chapters else 1
        ScrollView:
            do_scroll_x: False
            bar_width: dp(6)
            BoxLayout:
                id: chapters
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                padding: dp(10), 0
                spacing: dp(4)

<SplashOption>:
    size_hint_y: None
    height: dp(64)
    padding: dp(6)
    spacing: dp(10)
    canvas.before:
        Color:
            rgba: app.c_accent if root.selected else app.c_card
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(8)]
    Image:
        source: root.image
        size_hint_x: None
        width: dp(52)
        fit_mode: 'cover'
        opacity: 1 if root.image else 0
    Label:
        text: root.name
        color: (1, 1, 1, 1) if root.selected else app.c_text
        bold: root.selected
        halign: 'left'
        valign: 'middle'
        text_size: self.size
        shorten: True
    Btn:
        id: preview_btn
        text: app.tr('preview', app.lang)
        width: dp(96)
        on_release: app.preview_splash(root.sid)

<SettingsScreen>:
    name: 'settings'
    canvas.before:
        Color:
            rgba: app.c_bg
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        orientation: 'vertical'
        Bar:
            Btn:
                text: app.tr('back', app.lang)
                width: dp(90)
                on_release: app.go('library')
            Label:
                text: app.tr('settings', app.lang)
                color: app.c_text
                bold: True
                font_size: '17sp'
                halign: 'left'
                valign: 'middle'
                text_size: self.size
        ScrollView:
            do_scroll_x: False
            bar_width: dp(6)
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                padding: dp(12)
                spacing: dp(10)
                Label:
                    text: app.tr('language', app.lang)
                    color: app.c_text
                    bold: True
                    font_size: '15sp'
                    size_hint_y: None
                    height: dp(30)
                    halign: 'left'
                    valign: 'middle'
                    text_size: self.size
                GridLayout:
                    id: langs
                    cols: 2
                    size_hint_y: None
                    height: self.minimum_height
                    spacing: dp(8)
                    row_default_height: dp(44)
                    row_force_default: True
                Label:
                    text: app.tr('splash_title', app.lang)
                    color: app.c_text
                    bold: True
                    font_size: '15sp'
                    size_hint_y: None
                    height: dp(36)
                    halign: 'left'
                    valign: 'bottom'
                    text_size: self.size
                Label:
                    text: app.tr('splash_note', app.lang)
                    font_size: '12sp'
                    color: app.c_muted
                    size_hint_y: None
                    height: dp(20)
                    halign: 'left'
                    valign: 'middle'
                    text_size: self.size
                BoxLayout:
                    id: splashes
                    orientation: 'vertical'
                    size_hint_y: None
                    height: self.minimum_height
                    spacing: dp(8)
                Label:
                    text: app.tr('theme_title', app.lang)
                    color: app.c_text
                    bold: True
                    font_size: '15sp'
                    size_hint_y: None
                    height: dp(36)
                    halign: 'left'
                    valign: 'bottom'
                    text_size: self.size
                GridLayout:
                    id: themes
                    cols: 2
                    size_hint_y: None
                    height: self.minimum_height
                    spacing: dp(8)
                    row_default_height: dp(44)
                    row_force_default: True
                Label:
                    text: app.tr('folders_title', app.lang)
                    color: app.c_text
                    bold: True
                    font_size: '15sp'
                    size_hint_y: None
                    height: dp(36)
                    halign: 'left'
                    valign: 'bottom'
                    text_size: self.size
                Label:
                    text: app.tr('folders_note', app.lang)
                    font_size: '12sp'
                    color: app.c_muted
                    size_hint_y: None
                    height: dp(34)
                    halign: 'left'
                    valign: 'middle'
                    text_size: self.size
                BoxLayout:
                    id: folders
                    orientation: 'vertical'
                    size_hint_y: None
                    height: self.minimum_height
                    spacing: dp(6)
                BoxLayout:
                    id: android_box
                    orientation: 'vertical'
                    size_hint_y: None
                    height: self.minimum_height
                Btn:
                    text: app.tr('credits', app.lang)
                    size_hint_x: 1
                    size_hint_y: None
                    height: dp(46)
                    on_release: app.go('credits')

<FolderRow>:
    size_hint_y: None
    height: dp(52)
    padding: dp(8), dp(4)
    spacing: dp(8)
    canvas.before:
        Color:
            rgba: app.c_card
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(8)]
    Label:
        text: root.path
        color: app.c_text
        font_size: '12sp'
        halign: 'left'
        valign: 'middle'
        text_size: self.size
        shorten: True
        shorten_from: 'left'
    Btn:
        text: app.tr('remove', app.lang)
        width: dp(104)
        on_release: app.remove_root(root.path)

<CreditRow>:
    size_hint_y: None
    height: dp(76)
    padding: dp(8)
    spacing: dp(10)
    canvas.before:
        Color:
            rgba: app.c_card
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(8)]
    Image:
        source: root.avatar
        size_hint_x: None
        width: dp(60)
    Label:
        text: root.pseudo
        color: app.c_text
        bold: True
        font_size: '15sp'
        size_hint_x: None
        width: dp(90)
        halign: 'left'
        valign: 'middle'
        text_size: self.size
    Label:
        text: root.role
        font_size: '13sp'
        color: app.c_text
        halign: 'right'
        valign: 'middle'
        text_size: self.size

<CreditsScreen>:
    name: 'credits'
    canvas.before:
        Color:
            rgba: app.c_bg
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        orientation: 'vertical'
        Bar:
            Btn:
                text: app.tr('back', app.lang)
                width: dp(90)
                on_release: app.go('settings')
            Label:
                text: app.tr('credits', app.lang)
                color: app.c_text
                bold: True
                font_size: '17sp'
                halign: 'left'
                valign: 'middle'
                text_size: self.size
        ScrollView:
            do_scroll_x: False
            bar_width: dp(6)
            BoxLayout:
                id: rows
                orientation: 'vertical'
                padding: dp(10)
                spacing: dp(8)
                size_hint_y: None
                height: self.minimum_height

<ReaderScreen>:
    name: 'reader'
    canvas.before:
        Color:
            rgba: 0.02, 0.02, 0.04, 1
        Rectangle:
            pos: self.pos
            size: self.size
    FloatLayout:
        id: content
        on_touch_up: root.on_content_touch(*args)
        Label:
            id: loading
            text: root.status
            color: 1, 1, 1, 1
            pos_hint: {'center_x': .5, 'center_y': .5}
    BoxLayout:
        id: topbar
        orientation: 'vertical'
        size_hint: 1, None
        height: dp(52) if root.show_ui else 0
        pos_hint: {'top': 1}
        opacity: 1 if root.show_ui else 0
        disabled: not root.show_ui
        Bar:
            Btn:
                text: app.tr('list_btn', app.lang)
                width: dp(80)
                on_release: root.close()
            Label:
                text: root.chapter_title
                color: app.c_text
                shorten: True
                halign: 'left'
                valign: 'middle'
                text_size: self.size
            Btn:
                text: app.tr('mode_page', app.lang) if root.mode == 'page' else app.tr('mode_scroll', app.lang)
                width: dp(70)
                on_release: root.toggle_mode()
            Btn:
                text: app.tr('rtl_on', app.lang) if root.rtl else app.tr('rtl_off', app.lang)
                width: dp(95)
                on_release: root.toggle_rtl()
    BoxLayout:
        id: bottombar
        orientation: 'vertical'
        size_hint: 1, None
        height: dp(52) if root.show_ui else 0
        opacity: 1 if root.show_ui else 0
        disabled: not root.show_ui
        Bar:
            Btn:
                text: app.tr('chap_prev', app.lang)
                width: dp(80)
                on_release: root.change_chapter(-1)
            Btn:
                text: '<'
                width: dp(50)
                on_release: root.step(-1)
            Label:
                text: root.page_text
                color: app.c_text
                font_size: '13sp'
                halign: 'center'
                valign: 'middle'
                text_size: self.size
                shorten: True
            Btn:
                text: '>'
                width: dp(50)
                on_release: root.step(1)
            Btn:
                text: app.tr('chap_next', app.lang)
                width: dp(80)
                on_release: root.change_chapter(1)
'''


# ------------------------------------------------------------------ widgets
class SplashView(BoxLayout):
    source = StringProperty('')


class SplashScreen(Screen):
    pass


class PreviewView(ModalView):
    """Aperçu plein écran : se ferme au toucher (ou après 3 secondes)."""

    def on_touch_down(self, touch):
        self.dismiss()
        return True


class SeriesCard(BoxLayout):
    title = StringProperty('')
    cover = StringProperty('')
    path = StringProperty('')

    def on_touch_up(self, touch):
        if self.collide_point(*touch.pos) and touch.grab_current is None \
                and not touch.is_mouse_scrolling and abs(touch.dx) < 10 and abs(touch.dy) < 10:
            App.get_running_app().open_series(self.title, self.path)
            return True
        return super().on_touch_up(touch)


class PageImage(Image):
    """Image pleine largeur, hauteur proportionnelle (mode défilement)."""

    def __init__(self, **kw):
        super().__init__(**kw)
        self.fit_mode = 'fill'
        self.size_hint_y = None
        self.height = dp(400)
        self.bind(texture=self._fit, width=self._fit)

    def _fit(self, *a):
        if self.texture and self.texture.width:
            self.height = self.width * self.texture.height / self.texture.width


# ------------------------------------------------------------------ écrans
class LibraryScreen(Screen):
    has_series = BooleanProperty(True)
    _all = ListProperty([])

    def on_pre_enter(self, *a):
        if not self._all:
            self.refresh()

    def add_folder(self):
        App.get_running_app().choose_folder(self._folder_chosen)

    def _folder_chosen(self, path):
        app = App.get_running_app()
        if path and path not in app.store.data['roots']:
            app.store.data['roots'].append(path)
            app.store.save()
        self.refresh()

    def refresh(self):
        app = App.get_running_app()
        series = []
        for root in app.store.data['roots']:
            series += core.list_series(root)
        self._all = series
        self.has_series = bool(series)
        self.filter(self.ids.search.text)
        threading.Thread(target=self._load_covers, args=(list(series),), daemon=True).start()

    def filter(self, text):
        grid = self.ids.grid
        grid.clear_widgets()
        t = text.strip().lower()
        self._cards = {}
        for s in self._all:
            if t and t not in s['name'].lower():
                continue
            card = SeriesCard(title=s['name'], path=s['path'],
                              cover=getattr(self, '_covers', {}).get(s['path'], ''))
            self._cards[s['path']] = card
            grid.add_widget(card)

    def _load_covers(self, series):
        app = App.get_running_app()
        if not hasattr(self, '_covers'):
            self._covers = {}
        for s in series:
            if s['path'] in self._covers:
                continue
            try:
                c = core.get_cover(s['path'], app.cache_dir)
            except Exception:
                c = None
            if c:
                self._covers[s['path']] = c
                Clock.schedule_once(lambda dt, p=s['path'], c=c: self._set_cover(p, c))

    def _set_cover(self, path, cover):
        card = getattr(self, '_cards', {}).get(path)
        if card:
            card.cover = cover


class SeriesScreen(Screen):
    title = StringProperty('')
    path = StringProperty('')
    resume_text = StringProperty('')
    chapters = ListProperty([])

    def load(self, title, path):
        self.title, self.path = title, path
        self.resume_text = ''
        try:
            self.chapters = core.list_chapters(path)
        except OSError:
            self.chapters = []
        self.rebuild()

    def rebuild(self):
        app = App.get_running_app()
        box = self.ids.chapters
        box.clear_widgets()
        for i, ch in enumerate(self.chapters):
            prog = app.store.get_progress(ch['path'])
            read = app.store.is_read(ch['path'])
            suffix = '   ' + app.tr('read_tag') if read else (
                '   (' + app.tr('page_short', p=prog['page'] + 1, n=prog['total']) + ')'
                if prog else '')
            b = Button(text=ch['name'] + suffix, size_hint_y=None, height=dp(46),
                       background_normal='', halign='left', valign='middle',
                       background_color=app.c_card if not read else app.c_dim,
                       color=app.c_text if not read else app.c_muted)
            b.bind(size=lambda w, s: setattr(w, 'text_size', (s[0] - dp(20), s[1])))
            b.bind(on_release=lambda w, i=i: app.open_reader(self.chapters, i))
            box.add_widget(b)
        last = app.store.last_chapter(self.chapters)
        if not last:
            self.resume_text = ''
        if last:
            started = any(app.store.get_progress(c['path']) for c in self.chapters)
            self.resume_text = app.tr('resume_prefix' if started else 'read_prefix') + last['name']

    def refresh_texts(self):
        if self.path:
            self.rebuild()

    def resume(self):
        app = App.get_running_app()
        last = app.store.last_chapter(self.chapters)
        if last:
            app.open_reader(self.chapters, self.chapters.index(last))

    def mark_all(self):
        app = App.get_running_app()
        for ch in self.chapters:
            if not app.store.is_read(ch['path']):
                app.store.set_progress(ch['path'], 0, 1)
        self.rebuild()


class LangButton(Button):
    fname = StringProperty('Roboto')


class SplashOption(BoxLayout):
    sid = StringProperty('')
    name = StringProperty('')
    image = StringProperty('')
    selected = BooleanProperty(False)

    def on_touch_up(self, touch):
        if self.ids.preview_btn.collide_point(*touch.pos):      # bouton Aperçu : on laisse faire
            return super().on_touch_up(touch)
        if self.collide_point(*touch.pos) and touch.grab_current is None \
                and not touch.is_mouse_scrolling and abs(touch.dx) < 10 and abs(touch.dy) < 10:
            App.get_running_app().set_splash(self.sid)
            return True
        return super().on_touch_up(touch)


class FolderRow(BoxLayout):
    path = StringProperty('')


class SettingsScreen(Screen):
    def on_pre_enter(self, *a):
        self.build()

    @staticmethod
    def _style(app, selected):
        return dict(background_color=app.c_accent if selected else app.c_card,
                    color=(1, 1, 1, 1) if selected else app.c_text)

    def build(self):
        app = App.get_running_app()
        # langues
        langs = self.ids.langs
        langs.clear_widgets()
        for code, label in i18n.LANGS:
            b = LangButton(text=label, fname=i18n.find_font(code),
                           **self._style(app, code == app.lang))
            b.bind(on_release=lambda w, c=code: app.set_lang(c))
            langs.add_widget(b)
        # écrans de démarrage
        box = self.ids.splashes
        box.clear_widgets()
        current = app.store.data.get('splash', 'yuuki')
        for sp in core.available_splashes(res('assets')):
            box.add_widget(SplashOption(sid=sp['id'], name=sp['name'], image=sp['file'],
                                        selected=(sp['id'] == current)))
        box.add_widget(SplashOption(sid='none', name=app.tr('none'), image='',
                                    selected=(current == 'none')))
        # couleur de fond
        themes = self.ids.themes
        themes.clear_widgets()
        cur_theme = app.store.data.get('theme', 'default')
        for key in core.THEME_ORDER:
            b = LangButton(text=app.tr('theme_' + key), fname=app.font,
                           **self._style(app, key == cur_theme))
            b.bind(on_release=lambda w, k=key: app.set_theme(k))
            themes.add_widget(b)
        # dossiers de la bibliothèque
        fbox = self.ids.folders
        fbox.clear_widgets()
        roots = app.store.data['roots']
        if not roots:
            fbox.add_widget(Label(text=app.tr('no_folders'), color=app.c_muted,
                                  size_hint_y=None, height=dp(30)))
        for r in roots:
            fbox.add_widget(FolderRow(path=r))
        # Android : bouton pour (re)demander l'accès aux fichiers
        abox = self.ids.android_box
        abox.clear_widgets()
        if ANDROID:
            b = Button(text=app.tr('perm_btn'), size_hint_y=None, height=dp(46),
                       background_normal='', **self._style(app, False))
            b.bind(on_release=lambda *_: app.ask_all_files(force=True))
            abox.add_widget(b)


class CreditRow(BoxLayout):
    avatar = StringProperty('')
    pseudo = StringProperty('')
    role = StringProperty('')


class CreditsScreen(Screen):
    PEOPLE = [
        ('darkric', 'DarkRic', "Pour l'idée de base et le développement."),
        ('kirishowa', 'Kirishowa', 'Pour le peaufinage et le portage Android.'),
        ('jericho', 'Jericho', "Pour l'interface qui est basée sur ces travaux."),
        ('pinguinv11', 'Pinguinv11', 'Pour les tests et la chasse au bugs.'),
    ]

    def on_pre_enter(self, *a):
        app = App.get_running_app()
        rows = self.ids.rows
        rows.clear_widgets()
        for key, pseudo, _ in self.PEOPLE:
            rows.add_widget(CreditRow(avatar=res(f'assets/avatar_{key}.png'), pseudo=pseudo,
                                      role=app.tr('role_' + key)))


class ReaderScreen(Screen):
    status = StringProperty('')
    chapter_title = StringProperty('')
    page_text = StringProperty('')
    show_ui = BooleanProperty(True)
    mode = StringProperty('page')      # 'page' ou 'scroll'
    rtl = BooleanProperty(False)       # False = occidental (gauche -> droite), True = manga
    page = NumericProperty(0)

    chapters = []
    index = 0
    pages = []
    _widget = None
    _gen = 0            # numéro du chargement en cours (ignore les résultats périmés)
    _hold = 0           # +1 / -1 : flèche haut/bas maintenue (défilement continu)
    _hold_ev = None

    def on_enter(self, *a):
        Window.bind(on_key_down=self._key, on_key_up=self._key_up)

    def on_leave(self, *a):
        Window.unbind(on_key_down=self._key, on_key_up=self._key_up)
        self._stop_hold()

    def start(self, chapters, index):
        app = App.get_running_app()
        self.mode = app.store.data.get('mode', 'page')
        self.rtl = app.store.data.get('rtl', False)
        self.chapters, self.index = chapters, index
        self.load_chapter()

    # -------- chargement
    def load_chapter(self, last_page=False):
        ch = self.chapters[self.index]
        self.chapter_title = ch['name']
        self.status = App.get_running_app().tr('loading')
        self.pages = []
        self._clear()
        self._stop_hold()
        self._gen += 1
        threading.Thread(target=self._load_thread, args=(ch, last_page, self._gen),
                         daemon=True).start()

    def _load_thread(self, ch, last_page, gen):
        app = App.get_running_app()
        try:
            pages = core.chapter_pages(ch['path'], app.cache_dir)
        except Exception as e:
            msg = app.tr('error', e=str(e))
            Clock.schedule_once(lambda dt: self._set_status(msg, gen))
            return
        Clock.schedule_once(lambda dt: self._loaded(pages, last_page, gen))

    def _set_status(self, msg, gen):
        if gen == self._gen:
            self.status = msg

    def _loaded(self, pages, last_page, gen):
        if gen != self._gen:        # on a quitté / changé de chapitre entre-temps
            return
        app = App.get_running_app()
        if not pages:
            self.status = app.tr('no_images')
            return
        self.status = ''
        self.pages = pages
        prog = app.store.get_progress(self.chapters[self.index]['path'])
        if last_page:
            self.page = len(pages) - 1
        elif prog and not app.store.is_read(self.chapters[self.index]['path']):
            self.page = min(prog['page'], len(pages) - 1)
        else:
            self.page = 0
        self.render()

    def _clear(self):
        if self._widget is not None:
            self.ids.content.remove_widget(self._widget)
            self._widget = None

    # -------- affichage
    def render(self):
        from kivy.uix.scrollview import ScrollView
        from kivy.uix.boxlayout import BoxLayout as BL
        self._clear()
        if self.mode == 'page':
            self._widget = Image(source=self.pages[self.page], fit_mode='contain',
                                 size_hint=(1, 1), pos_hint={'x': 0, 'y': 0})
        else:
            sv = ScrollView(do_scroll_x=False, bar_width=dp(6), size_hint=(1, 1),
                            scroll_wheel_distance=dp(70), smooth_scroll_end=10)
            col = BL(orientation='vertical', size_hint_y=None)
            col.bind(minimum_height=col.setter('height'))
            for p in self.pages:
                col.add_widget(PageImage(source=p))
            sv.add_widget(col)
            self._widget = sv
        self.ids.content.add_widget(self._widget, index=len(self.ids.content.children))
        self._update_text()
        self._save()

    def refresh_texts(self):
        if self.pages:
            self._update_text()

    def _update_text(self):
        n = len(self.pages)
        self.page_text = (f'{self.page + 1} / {n}' if self.mode == 'page'
                          else App.get_running_app().tr('pages_scroll', n=n))

    def _save(self):
        if self.pages:
            page = self.page if self.mode == 'page' else 0
            App.get_running_app().store.set_progress(
                self.chapters[self.index]['path'], page, len(self.pages))

    # -------- navigation
    def step(self, d):
        """d = +1 page suivante, -1 page précédente (indépendant du sens de lecture)."""
        if not self.pages or self._widget is None:
            return
        if self.mode == 'scroll':
            self._scroll_page(d)
            return
        new = self.page + d
        if new >= len(self.pages):
            self._save_end()
            self.change_chapter(1)
        elif new < 0:
            self.change_chapter(-1, last_page=True)
        else:
            self.page = new
            self.render()

    # -------- défilement doux (mode vertical)
    def _sv(self):
        w = self._widget
        return w if (self.mode == 'scroll' and w is not None and hasattr(w, 'scroll_y')
                     and w.children) else None

    def _scroll_page(self, d):
        """Saut d'un écran, animé (flèches gauche/droite, espace, Page suiv./préc., boutons)."""
        sv = self._sv()
        if sv is None:
            return
        room = sv.children[0].height - sv.height
        if room <= 1:                              # chapitre plus court que l'écran
            if d > 0:
                self._save_end()
                self.change_chapter(1)
            return
        if d > 0 and sv.scroll_y <= 0.001:         # déjà tout en bas -> chapitre suivant
            self._save_end()
            self.change_chapter(1)
            return
        target = min(1.0, max(0.0, sv.scroll_y - d * 0.9 * sv.height / room))
        Animation.cancel_all(sv, 'scroll_y')
        Animation(scroll_y=target, duration=0.28, t='out_quad').start(sv)

    def _start_hold(self, d):
        """Flèche haut/bas maintenue : défilement continu et régulier."""
        if self._hold == d:
            return                                 # répétition automatique du clavier
        sv = self._sv()
        if sv is None or not self.pages:
            return
        if d > 0 and sv.scroll_y <= 0.001:
            self._save_end()
            self.change_chapter(1)
            return
        self._hold = d
        Animation.cancel_all(sv, 'scroll_y')
        if self._hold_ev is None:
            self._hold_ev = Clock.schedule_interval(self._hold_tick, 0)

    def _hold_tick(self, dt):
        sv = self._sv()
        if sv is None or not self._hold:
            self._stop_hold()
            return False
        room = sv.children[0].height - sv.height
        if room > 1:
            speed = dp(650)                        # pixels par seconde
            sv.scroll_y = min(1.0, max(0.0, sv.scroll_y - self._hold * speed * min(dt, 0.05) / room))

    def _stop_hold(self):
        self._hold = 0
        if self._hold_ev is not None:
            self._hold_ev.cancel()
            self._hold_ev = None

    def _save_end(self):
        if self.pages:
            App.get_running_app().store.set_progress(
                self.chapters[self.index]['path'], len(self.pages) - 1, len(self.pages))

    def change_chapter(self, d, last_page=False):
        new = self.index + d
        if 0 <= new < len(self.chapters):
            self.index = new
            self.load_chapter(last_page)
        elif d > 0:
            self.close()

    def on_content_touch(self, widget, touch):
        if touch.is_mouse_scrolling or not widget.collide_point(*touch.pos):
            return
        # un glissement n'est pas un appui
        if abs(touch.x - touch.ox) > dp(15) or abs(touch.y - touch.oy) > dp(15):
            return
        # appui sur une barre : on ne tourne pas la page
        if self.show_ui and (touch.y > self.height - dp(52) or touch.y < dp(52)):
            return
        x = touch.x / self.width
        if x < 0.3:
            self.step(1 if self.rtl else -1)
        elif x > 0.7:
            self.step(-1 if self.rtl else 1)
        else:
            self.show_ui = not self.show_ui

    def toggle_mode(self):
        self.mode = 'scroll' if self.mode == 'page' else 'page'
        app = App.get_running_app()
        app.store.data['mode'] = self.mode
        app.store.save()
        if self.pages:
            self.render()

    def toggle_rtl(self):
        self.rtl = not self.rtl
        app = App.get_running_app()
        app.store.data['rtl'] = self.rtl
        app.store.save()

    def close(self):
        self._stop_hold()
        self._save()
        self._clear()
        self._gen += 1              # ignore tout chargement encore en cours
        self.pages = []             # plus d'action clavier possible sur un écran vide
        app = App.get_running_app()
        app.sm.get_screen('series').rebuild()
        app.go('series', 'right')

    def _key(self, win, key, scancode, codepoint, modifier):
        if key == 276:          # gauche
            self.step(1 if self.rtl else -1)
        elif key == 275:        # droite
            self.step(-1 if self.rtl else 1)
        elif key in (32, 281):  # espace / page suivante
            self.step(1)
        elif key == 280:        # page précédente
            self.step(-1)
        elif key in (273, 274) and self.mode == 'scroll':   # haut / bas : défilement continu
            self._start_hold(1 if key == 274 else -1)
        else:
            return False
        return True

    def _key_up(self, win, key, *a):
        if (key == 274 and self._hold == 1) or (key == 273 and self._hold == -1):
            self._stop_hold()
        return False


# ------------------------------------------------------------------ application
class MangaReaderApp(App):
    title = 'Manga Reader'
    splash_path = StringProperty('')
    icon_path = StringProperty(res('assets/icon.png'))
    gear_path = StringProperty(res('assets/gear.png'))
    lang = StringProperty('fr')
    c_bg = ListProperty(core.THEMES['default']['bg'])
    c_bar = ListProperty(core.THEMES['default']['bar'])
    c_card = ListProperty(core.THEMES['default']['card'])
    c_dim = ListProperty(core.THEMES['default']['dim'])
    c_accent = ListProperty(core.THEMES['default']['accent'])
    c_text = ListProperty(core.THEMES['default']['text'])
    c_muted = ListProperty(core.THEMES['default']['muted'])
    font = StringProperty('Roboto')

    def tr(self, key, lang=None, **kw):
        return i18n.tr(lang or self.lang, key, **kw)

    def on_lang(self, inst, value):
        self.font = i18n.find_font(value)
        if getattr(self, 'sm', None) is not None:
            self.sm.get_screen('series').refresh_texts()
            self.sm.get_screen('reader').refresh_texts()

    def resolve_splash(self, sid=None):
        sid = sid or self.store.data.get('splash', 'yuuki')
        if sid == 'none':
            return ''
        avail = core.available_splashes(res('assets'))
        item = next((x for x in avail if x['id'] == sid), avail[0])
        wide = (not ANDROID) or Window.width > Window.height
        return item['wide'] if (wide and item['wide']) else item['file']

    def apply_theme(self, name):
        t = core.THEMES.get(name, core.THEMES['default'])
        self.c_bg, self.c_bar, self.c_card = list(t['bg']), list(t['bar']), list(t['card'])
        self.c_dim, self.c_accent = list(t['dim']), list(t['accent'])
        self.c_text, self.c_muted = list(t['text']), list(t['muted'])
        Window.clearcolor = tuple(t['bg'])

    def remove_root(self, path):
        roots = self.store.data['roots']
        if path in roots:
            roots.remove(path)
            self.store.save()
        self.sm.get_screen('library').refresh()
        self.sm.get_screen('settings').build()

    def set_theme(self, name):
        self.store.data['theme'] = name
        self.store.save()
        self.apply_theme(name)
        self.sm.get_screen('settings').build()
        self.sm.get_screen('series').refresh_texts()

    def preview_splash(self, sid):
        path = self.resolve_splash(sid)
        if sid == 'none' or not path:
            view = PreviewView(size_hint=(1, 1), auto_dismiss=False, background='',
                               background_color=self.c_bg, overlay_color=(0, 0, 0, 0))
            lbl = Label(text=self.tr('none_preview'), color=self.c_text, halign='center',
                        valign='middle')
            lbl.bind(size=lambda w, sz: setattr(w, 'text_size', (sz[0] - dp(40), None)))
            view.add_widget(lbl)
        else:
            view = PreviewView(size_hint=(1, 1), auto_dismiss=False, background='',
                               background_color=(1, 1, 1, 1), overlay_color=(0, 0, 0, 0))
            view.add_widget(SplashView(source=path))
        ev = Clock.schedule_once(lambda dt: view.dismiss(), 3)
        view.bind(on_dismiss=lambda *a: ev.cancel())
        view.open()

    def set_lang(self, code):
        self.store.data['lang'] = code
        self.store.save()
        self.lang = code
        self.sm.get_screen('settings').build()

    def set_splash(self, sid):
        self.store.data['splash'] = sid
        self.store.save()
        self.splash_path = self.resolve_splash()
        self.apply_theme(self.store.data.get('theme', 'default'))
        self.sm.get_screen('settings').build()

    def build(self):
        self.icon = res('assets/icon.png')
        Window.clearcolor = (0.09, 0.10, 0.17, 1)
        self.store = core.Store(self.user_data_dir)
        self.lang = self.store.data.get('lang', 'fr')
        self.splash_path = self.resolve_splash()
        self.cache_dir = os.path.join(self.user_data_dir, 'cache')
        os.makedirs(self.cache_dir, exist_ok=True)
        Builder.load_string(KV)
        self.sm = ScreenManager(transition=FadeTransition(duration=0.35))
        self.sm.add_widget(SplashScreen())
        self.sm.add_widget(LibraryScreen())
        self.sm.add_widget(SeriesScreen())
        self.sm.add_widget(SettingsScreen())
        self.sm.add_widget(CreditsScreen())
        self.sm.add_widget(ReaderScreen())
        Window.bind(on_keyboard=self._on_keyboard)
        if self.splash_path:
            Clock.schedule_once(lambda dt: self.go('library'), 3)   # splash : 3 secondes
        else:                                                       # option « Aucun »
            self.sm.transition = NoTransition()
            self.sm.current = 'library'
            self.sm.transition = FadeTransition(duration=0.35)
        return self.sm

    # navigation
    def go(self, name, direction=None):
        self.sm.current = name

    def open_series(self, title, path):
        s = self.sm.get_screen('series')
        s.load(title, path)
        self.go('series')

    def open_reader(self, chapters, index):
        self.sm.get_screen('reader').start(chapters, index)
        self.go('reader')

    # touche Retour / Échap
    def _on_keyboard(self, window, key, *a):
        if key == 292 and not ANDROID:       # F11
            Window.fullscreen = False if Window.fullscreen else 'auto'
            return True
        if key == 27:
            cur = self.sm.current
            if cur == 'reader':
                self.sm.get_screen('reader').close()
                return True
            if cur == 'credits':
                self.go('settings')
                return True
            if cur in ('series', 'settings'):
                self.go('library')
                return True
            return cur == 'splash'
        return False

    # Android
    def on_start(self):
        if ANDROID:
            self._android_orientation()
            Window.bind(size=lambda *a: self._android_orientation())
            Clock.schedule_once(lambda dt: self._android_orientation(), 1.0)
            Clock.schedule_once(lambda dt: self._android_permissions(), 0.6)

    def _android_orientation(self):
        """SCREEN_ORIENTATION_USER : suit le réglage « rotation automatique » du téléphone."""
        try:
            from android.runnable import run_on_ui_thread
            from jnius import autoclass
            act = autoclass('org.kivy.android.PythonActivity').mActivity

            @run_on_ui_thread
            def apply():
                act.setRequestedOrientation(2)
            apply()
        except Exception:
            pass

    def _android_permissions(self):
        """Fenêtre système d'autorisation (photos et vidéos / stockage), puis accès aux fichiers."""
        try:
            from android.permissions import request_permissions
        except Exception:
            return
        perms = ['android.permission.READ_MEDIA_IMAGES', 'android.permission.READ_MEDIA_VIDEO',
                 'android.permission.READ_EXTERNAL_STORAGE']

        def done(permissions, grants):
            Clock.schedule_once(lambda dt: self.ask_all_files(), 0.5)

        try:
            request_permissions(perms, done)
        except Exception:
            pass

    def _all_files_granted(self):
        try:
            from jnius import autoclass
            if autoclass('android.os.Build$VERSION').SDK_INT < 30:
                return True
            return bool(autoclass('android.os.Environment').isExternalStorageManager())
        except Exception:
            return True

    def ask_all_files(self, force=False):
        """Android 11+ : les fichiers .cbz exigent « Accès à tous les fichiers »."""
        if not ANDROID or self._all_files_granted():
            return
        if not force and self.store.data.get('all_files_asked'):
            return
        self.store.data['all_files_asked'] = True
        self.store.save()
        box = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(12))
        lbl = Label(text=self.tr('perm_all_files'), halign='center', valign='middle')
        lbl.bind(size=lambda w, sz: setattr(w, 'text_size', (sz[0], None)))
        row = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        later = Button(text=self.tr('perm_later'))
        allow = Button(text=self.tr('perm_allow'), background_color=self.c_accent)
        row.add_widget(later)
        row.add_widget(allow)
        box.add_widget(lbl)
        box.add_widget(row)
        pop = Popup(title=self.tr('perm_btn'), title_font=self.font, content=box,
                    size_hint=(0.9, 0.55), auto_dismiss=False)

        def go(*a):
            pop.dismiss()
            self._open_all_files_settings()
        allow.bind(on_release=go)
        later.bind(on_release=pop.dismiss)
        pop.open()

    def _open_all_files_settings(self):
        try:
            from jnius import autoclass
            act = autoclass('org.kivy.android.PythonActivity').mActivity
            Intent = autoclass('android.content.Intent')
            Settings = autoclass('android.provider.Settings')
            Uri = autoclass('android.net.Uri')
            intent = Intent(Settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION)
            intent.setData(Uri.parse('package:' + act.getPackageName()))
            act.startActivity(intent)
        except Exception:
            pass

    def default_folder(self):
        if ANDROID:
            for p in ('/storage/emulated/0/Download', '/storage/emulated/0', '/sdcard'):
                if os.path.isdir(p):
                    return p
        return os.path.expanduser('~')

    # sélecteur de dossier
    def choose_folder(self, callback):
        from kivy.uix.filechooser import FileChooserListView
        start = self.store.data['roots'][-1] if self.store.data['roots'] else self.default_folder()
        fc = FileChooserListView(path=start if os.path.isdir(start) else self.default_folder(),
                                 dirselect=True, filters=[lambda folder, name: os.path.isdir(
                                     os.path.join(folder, name))])
        box = BoxLayout(orientation='vertical', spacing=dp(6))
        box.add_widget(fc)
        row = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(6))
        cancel = Button(text=self.tr('cancel'))
        ok = Button(text=self.tr('choose'), background_color=self.c_accent)
        row.add_widget(cancel)
        row.add_widget(ok)
        box.add_widget(row)
        pop = Popup(title=self.tr('choose_title'), title_font=self.font, content=box,
                    size_hint=(0.95, 0.9))

        def choose(*a):
            pop.dismiss()
            callback(fc.path)
        ok.bind(on_release=choose)
        cancel.bind(on_release=pop.dismiss)
        pop.open()


if __name__ == '__main__':
    MangaReaderApp().run()
