"""Isolate the four corrected display strings and simulated values from the game."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil

build = Path(__file__).resolve().parents[2] / "build/editor-0.5.0-beta"
parser = argparse.ArgumentParser()
parser.add_argument("--host", type=Path, default=build.parent / "editor-0.4.2/inspection-sweep/inspect-overlay.exe")
args = parser.parse_args()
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
review = preview / "review-r5"
review.mkdir(exist_ok=True)
(review / "editor-preview.dll").write_bytes(dll)
shutil.copyfile(args.host, review / "review.exe")
for path in (preview / "bilingual").iterdir():
    if path.is_file() and path.name != "editor-settings.json":
        shutil.copyfile(path, review / path.name)
(review / "translations").mkdir(exist_ok=True)
# The keyboard override belongs only to this host, so keep its help local.
words = (preview / "bilingual/translations/zh-cn.tsv").read_text(encoding="utf-8")
help_text = {
    "Type a number   Backspace erase   Tab / ↑↓ confirm   Del cancel":
        "Backspace 删除   Enter / Tab 确认   Esc / Del 取消",
    "The arrows that call it in, 1 to 10 of them. Each player's own: it is matched on their machine.":
        "输入方向键或 U D L R（1 至 10 个），Enter 确认。每名玩家的指令独立。",
}
lines = []
for line in words.split("\n"):
    key = line.partition("\t")[0]
    lines.append(key + "\t" + help_text[key] if key in help_text else line)
(review / "translations/zh-cn.tsv").write_bytes("\n".join(lines).encode())
(review / "editor-settings.json").write_text(json.dumps({"language":"zh-cn","ui_scale":1.5}), encoding="utf-8")
(review / "open-preview.bat").write_bytes(
    b'@echo off\r\npushd "%~dp0" || exit /b 1\r\n'
    b'start "" review.exe .\\editor-preview.dll . .\\initial.bmp --call-preview\r\npopd\r\n')
