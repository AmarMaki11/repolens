from pathlib import Path

CHECKS = [
    ("README.md", "README documentation"),
    ("LICENSE", "License file"),
    (".gitignore", "Git ignore rules"),
    ("tests", "Tests directory"),
    (".github/workflows", "GitHub Actions workflows"),
]

def inspect_repository(root):
    root = Path(root)
    if not root.is_dir():
        raise NotADirectoryError(root)
    return [
        {"item": label, "path": relative, "present": (root / relative).exists()}
        for relative, label in CHECKS
    ]
