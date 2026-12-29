# ... existing code ...
FILES = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
ENGINE = core.ENGINE
if not ENGINE.exists():   # running from source or macOS .app bundle
    _bin = "llama-server.exe" if sys.platform == "win32" else "llama-server"
    ENGINE = next(core.BASE.glob(f"dist/*/engine/**/{_bin}"), ENGINE)


class Stopped(Exception):
# ... existing code ...
