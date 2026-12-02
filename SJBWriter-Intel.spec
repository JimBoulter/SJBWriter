
# PyInstaller build configuration for SJB Writer (macOS).

from pathlib import Path

from PyInstaller.utils.hooks import collect_all

ROOT = Path(SPECPATH)

# Collect package resources and hidden imports for runtime dependencies.
datas = []
binaries = []
hiddenimports = []

for package in ("flask", "waitress", "requests", "markdownify", "webview"):
    package_datas, package_binaries, package_hidden = collect_all(package)
    datas += package_datas
    binaries += package_binaries
    hiddenimports += package_hidden

# Flask application frontend.
datas += [
    (str(ROOT / "app" / "templates"), "app/templates"),
    (str(ROOT / "app" / "static"), "app/static"),
]

def starter_files(source, destination):
    """Collect starter content without hidden development artifacts."""
    source = Path(source)

    return [
        (
            str(file),
            str(Path(destination) / file.relative_to(source).parent),
        )
        for file in sorted(source.rglob("*"))
        if file.is_file()
        and not any(
            part.startswith(".")
            for part in file.relative_to(source).parts
        )
    ]

# Pristine starter content. These are installation sources only.
# User-editable copies are created in the Books folder on first launch.
datas += [
    (str(ROOT / "Global" / "state.json"), "Global"),
]

datas += starter_files(ROOT / "Global" / "prompts", "Global/prompts")
datas += starter_files(ROOT / "Global" / "system", "Global/system")
datas += starter_files(
    ROOT / "Projects" / "sample-project",
    "Projects/sample-project",
)

a = Analysis(
    [str(ROOT / "sjb_launcher.py")],
    pathex=[str(ROOT / "app")],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="SJB Writer",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch="x86_64",
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="SJB Writer",
)

app = BUNDLE(
    coll,
    name="SJB Writer.app",
    icon="SJBWriter.icns",
    bundle_identifier=None,
    version="1.0.2",
    info_plist={
        "CFBundleName": "SJB Writer",
        "CFBundleDisplayName": "SJB Writer",
        "CFBundleVersion": "1.0.2",
    },
)
