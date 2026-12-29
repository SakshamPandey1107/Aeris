# ... existing code ...
RULES = (" If you are not sure, say so. Do not guess facts. "
         "Reply in plain text without Markdown. Keep answers short unless asked."
         " The users are mostly computer science students, so read short forms"
         " in that sense (DSA means Data Structures and Algorithms) unless told otherwise.")
if sys.platform == "darwin":
    DATA = Path.home() / "Library" / "Application Support" / "MyChatbot"
else:
    DATA = Path(os.getenv("LOCALAPPDATA", str(Path.home()))) / "MyChatbot"
BASE = Path(sys.executable if getattr(sys, "frozen", False) else __file__).parent
_ENGINE_BIN = "llama-server.exe" if sys.platform == "win32" else "llama-server"
ENGINE = next((BASE / "engine").rglob(_ENGINE_BIN), BASE / "engine" / _ENGINE_BIN)


OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
# ... existing code ...
