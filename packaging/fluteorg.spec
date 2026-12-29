# PyInstaller spec for fluteorg.  Build with:  invoke desktop-build
# (a one-folder bundle; installers wrap this folder per OS).
import sys
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

ROOT = os.path.abspath(os.path.join(SPECPATH, ".."))

datas = collect_data_files("lute", include_py_files=False)
# Lute builds paths like "<pkg>/setup/../schema/x.sql".  Those only resolve
# if every package folder physically exists, so add a marker file to each.
KEEP = os.path.join(ROOT, "packaging", "keep", ".keep")
for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "lute")):
    dirnames[:] = [d for d in dirnames if d not in ("__pycache__", "language_defs")]
    if "__init__.py" in filenames:
        rel = os.path.relpath(dirpath, ROOT).replace(os.sep, "/")
        datas.append((KEEP, rel))
datas += [(os.path.join(ROOT, "desktop", "ui", "static"), "desktop/ui/static")]
datas += [(os.path.join(ROOT, "desktop", "ui", "templates"), "desktop/ui/templates")]
datas += [(os.path.join(ROOT, "packaging", "icons", "fluteorg.png"), "icons")]
datas += [(os.path.join(ROOT, "packaging", "icons", "fluteorg.ico"), "icons")]

hidden = collect_submodules("lute") + collect_submodules("webview")
hidden += ["waitress", "yaml", "jaconv"]

icon = {
    "win32": "fluteorg.ico",
    "darwin": "fluteorg.icns",
}.get(sys.platform, "fluteorg.png")

a = Analysis(
    [os.path.join(ROOT, "packaging", "launcher.py")],
    pathex=[ROOT],
    datas=datas,
    hiddenimports=hidden,
    excludes=["pytest", "playwright", "pylint", "black"],
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="fluteorg",
    console=False,  # no terminal window for end users
    icon=os.path.join(ROOT, "packaging", "icons", icon),
)
coll = COLLECT(exe, a.binaries, a.datas, name="fluteorg")
if sys.platform == "darwin":
    app = BUNDLE(
        coll,
        name="fluteorg.app",
        icon=os.path.join(ROOT, "packaging", "icons", "fluteorg.icns"),
        bundle_identifier="org.fluteorg.app",
    )
