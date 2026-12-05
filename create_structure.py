from pathlib import Path

folders = [
    "configs", "data/raw", "data/processed", "data/kb", "models",
    "notebooks", "src/data", "src/nlp", "src/model", "src/kb",
    "src/chatbot", "app", "tests", "reports", "docs",
]
for f in folders:
    p = Path(f)
    p.mkdir(parents=True, exist_ok=True)
    (p / ".gitkeep").touch()

for pkg in ["src", "src/data", "src/nlp", "src/model", "src/kb", "src/chatbot"]:
    (Path(pkg) / "__init__.py").touch()

print("Structure created")