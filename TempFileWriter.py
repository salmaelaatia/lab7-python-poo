
from pathlib import Path
from contextlib import contextmanager, ExitStack


# 1. Gestion avec une classe (__enter__ et __exit__)
class TempFileWriter:

    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        self.filepath.unlink(missing_ok=True)


print("=== Méthode 1 : Classe TempFileWriter ===")

with TempFileWriter() as f:
    f.write("Contenu temporaire\n")

print("Fichier temporaire fermé et supprimé.")


# 2. Gestion avec @contextmanager
@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w")

    try:
        yield f
    finally:
        f.close()
        path.unlink(missing_ok=True)


print("\n=== Méthode 2 : contextmanager ===")

with temp_file() as f:
    f.write("Autre test\n")

print("Fichier temporaire fermé et supprimé.")


# 3. Gestion de plusieurs fichiers avec ExitStack
print("\n=== Méthode 3 : ExitStack ===")

paths = ["a.txt", "b.txt", "c.txt"]

with ExitStack() as stack:

    files = [
        stack.enter_context(open(p, "w", encoding="utf-8"))
        for p in paths
    ]

    for f in files:
        f.write("test\n")

print("Tous les fichiers sont fermés.")


print("\nFin du programme.")

