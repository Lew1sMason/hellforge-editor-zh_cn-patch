"""Package the verified block-5 build for manual F8 acceptance."""
import json
import runpy
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

here = Path(__file__).resolve().parent
pilot = runpy.run_path(str(here / "prepare-preview.py"))
digest = pilot["digest"]
source = pilot["CATALOG"]
build = pilot["OUTPUT"].parent
catalog = build / "block-5/bilingual"
baseline = []
for name, expected in (("hellforge_editor.dll", pilot["DLL_SHA"]),
                       ("editor-catalog.json", pilot["INDEX_SHA"])):
    if digest(source / name) != expected:
        raise ValueError(name)
    baseline.append(dict(name=name, hash=expected))

shards = json.loads((source / "editor-catalog.json").read_bytes())["files"]
files = [dict(name=name, original=digest(source / name), localized=digest(catalog / name))
         for name in shards]
tsv = "translations/zh-cn.tsv"
files.append(dict(name=tsv, original="absent", localized=digest(catalog / tsv)))
terms = json.loads((here.parent / "terminology-pending.json").read_bytes())["entries"]
pending = [f"{x['source']} → {x['provisional']}（{x['context']}）"
           for x in terms if x["status"] == "pending_final_acceptance"]
notes = (here / "F8.md").read_text(encoding="utf-8") + "\n" + "\n\n".join(pending)
package = build / "HellForge-Editor-0.5.0-beta-zh-CN-F8-bilingual-r2.zip"
with ZipFile(package, "w", compression=ZIP_DEFLATED) as out:
    out.writestr("manifest.json", json.dumps(dict(baseline=baseline, files=files), indent=2))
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
    for item in files:
        out.write(catalog / item["name"], "payload/" + item["name"])
print(package.name, digest(package), len(pending))
