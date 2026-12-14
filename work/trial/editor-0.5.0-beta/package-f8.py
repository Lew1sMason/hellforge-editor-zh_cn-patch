"""Package the verified block-5 build for manual F8 acceptance."""
import json
import runpy
from build_editor import build_editor
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

here = Path(__file__).resolve().parent
pilot = runpy.run_path(str(here / "prepare-preview.py"))
digest = pilot["digest"]
build = pilot["OUTPUT"].parent
source = build / "block-5/english"
catalog = build / "block-5/bilingual"
index = "editor-catalog.json"
if digest(source / index) != pilot["INDEX_SHA"]:
    raise ValueError("Unexpected catalogue")
dll = "hellforge_editor.dll"
patched = build / "editor-r7.dll"
if patched.read_bytes() != build_editor(pilot["ORIGINAL"] / dll, build / "editor-keys.obj"):
    raise ValueError("Rebuild and retest editor-r7.dll first")
targets = ("mods/hellforge-editor/", "app/bundled-mods/hellforge-editor/")
shards = json.loads((source / index).read_bytes())["files"]
files = [dict(name=targets[0]+name, original=digest(source / name), localized=digest(catalog / name))
         for name in shards]
tsv = "translations/zh-cn.tsv"
words = build / "block-5/review-r5" / tsv
files.append(dict(name=targets[0]+tsv, original="absent", localized=digest(words),
                  r2="e0d147cb2ab0ecba9c63f3a66940ddbe3906f8e846f68dd3449dad17bfceee85"))
for folder in targets:
    files.append(dict(name=folder+dll, original=pilot["DLL_SHA"], localized=digest(patched),
                      r6="8389f59bf0c8d27e8484ab93225fc085cd14b0117e151d998653ef5262fd66e9"))
terms = json.loads((here.parent / "terminology-pending.json").read_bytes())["entries"]
pending = [f"{x['source']} → {x['provisional']}（{x['context']}）"
           for x in terms if x["status"] == "pending_final_acceptance"]
notes = (here / "F8.md").read_text(encoding="utf-8") + "\n" + "\n\n".join(pending)
package = build / "HellForge-Editor-0.5.0-beta-zh-CN-F8-bilingual-r7.zip"
with ZipFile(package, "w", compression=ZIP_DEFLATED) as out:
    out.writestr("manifest.json", json.dumps(dict(index=pilot["INDEX_SHA"], files=files), indent=2))
    out.writestr("F8.txt", notes.replace("\n", "\r\n").encode("utf-8-sig"))
    out.write(here / "editor-files.ps1", "editor-files.ps1")
    for mode in ("install", "uninstall"):
        script = f'''@echo off
setlocal DisableDelayedExpansion
if "%~1"=="" (
    echo Drag the HellForge installation folder onto this batch file.
    pause
    exit /b 1
)
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0editor-files.ps1" {mode} "%~f1"
set "result=%errorlevel%"
pause
exit /b %result%
'''
        out.writestr(mode + ".bat", script.replace("\n", "\r\n"))
    for name in shards:
        out.write(catalog / name, "payload/" + name)
    out.write(words, "payload/zh-cn.tsv")
    out.write(patched, "payload/" + dll)
    for name in ("editor-keys.s", "editor-arrows.s", "build_editor.py"):
        out.write(here / name, "source/" + name)
print(package.name, digest(package), len(pending))
