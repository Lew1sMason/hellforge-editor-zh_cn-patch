"""Isolate the four corrected display strings and simulated values from the game."""
import hashlib
import json
from pathlib import Path
import shutil

build = Path(__file__).resolve().parents[2] / "build/editor-0.5.0-beta"
preview = build / "block-5"
dll = (preview / "hellforge_editor.dll").read_bytes()
if hashlib.sha256(dll).hexdigest() != "11dd4052a71e250c3d818097030d6da1934b0eabf803ac84e64a10137ad67021":
    raise ValueError("Unexpected Editor DLL")
for arrow in "↑→↓←":
    proper = arrow.encode()
    broken = proper.decode("latin1").encode() + b"\0"
    if dll.count(broken) != 1:
        raise ValueError(arrow)
    dll = dll.replace(broken, proper.ljust(len(broken), b"\0"))
review = preview / "review-r3"
review.mkdir(exist_ok=True)
(review / "editor-preview.dll").write_bytes(dll)
shutil.copyfile(build.parent / "editor-0.4.2/inspection-sweep/inspect-overlay.exe", review / "review.exe")
for path in (preview / "bilingual").iterdir():
    if path.is_file() and path.name != "editor-settings.json":
        shutil.copyfile(path, review / path.name)
(review / "translations").mkdir(exist_ok=True)
shutil.copyfile(preview / "bilingual/translations/zh-cn.tsv", review / "translations/zh-cn.tsv")
(review / "editor-settings.json").write_text(json.dumps({"language":"zh-cn","ui_scale":1.5}), encoding="utf-8")
(review / "open-preview.bat").write_bytes(
    b'@echo off\r\npushd "%~dp0" || exit /b 1\r\n'
    b'start "" review.exe .\\editor-preview.dll . .\\initial.bmp --call-preview\r\npopd\r\n')
