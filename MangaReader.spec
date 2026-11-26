# -*- mode: python ; coding: utf-8 -*-
# Configuration PyInstaller pour Kivy sous Windows.
import os
from kivy_deps import sdl2, glew
from kivy.tools.packaging.pyinstaller_hooks import get_deps_minimal, hookspath, runtime_hooks

# DLL SDL2 / glew nécessaires à l'affichage
dlls = []
for d in sdl2.dep_bins + glew.dep_bins:
    for f in os.listdir(d):
        if f.lower().endswith('.dll'):
            dlls.append((os.path.join(d, f), '.'))

try:
    from kivy_deps import angle
    for d in angle.dep_bins:
        for f in os.listdir(d):
            if f.lower().endswith('.dll'):
                dlls.append((os.path.join(d, f), '.'))
except Exception:
    pass

deps = get_deps_minimal(video=None, audio=None, camera=None, spelling=None)
deps['binaries'] = list(deps.get('binaries', [])) + dlls
deps['hiddenimports'] = list(deps.get('hiddenimports', [])) + [
    'win32timezone', 'win32file', 'win32api', 'pywintypes']

a = Analysis(
    ['main.py'],
    pathex=[],
    datas=[('assets', 'assets')],
    hookspath=hookspath(),
    runtime_hooks=runtime_hooks(),
    noarchive=False,
    **deps,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='MangaReader',
    icon='assets/icon.ico',
    debug=False,
    strip=False,
    upx=False,
    console=False,
)
