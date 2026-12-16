
from datetime import datetime
from contextlib import ExitStack


# Classe de gestion de connexion
class ConnectionManager:

    def __init__(self, service_name):
        self.service_name = service_name

    def __enter__(self):
        print(
            f"[{datetime.now()}] Connexion à {self.service_name} établie."
        )
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(
            f"[{datetime.now()}] Déconnexion de {self.service_name}."
        )

        if exc_type:
            print(
                f"Erreur détectée : {exc_type.__name__} — {exc_value}"
            )

        return False


# SCÉNARIO 1 : Exécution normale
print("=== SCÉNARIO 1 : Exécution normale ===")

with ExitStack() as stack:
    log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))

    conn = stack.enter_context(
        ConnectionManager("Serveur X")
    )

    log.write(
        f"[{datetime.now()}] Tâche effectuée sur {conn.service_name}\n"
    )

print("Tâche terminée avec succès.")


# SCÉNARIO 2 : Exécution avec erreur
print("\n=== SCÉNARIO 2 : Exécution avec erreur ===")

try:
    with ExitStack() as stack:

        log = stack.enter_context(
            open("log.txt", "a", encoding="utf-8")
        )

        conn = stack.enter_context(
            ConnectionManager("Base Y")
        )

        raise RuntimeError("Erreur de traitement")

except RuntimeError as e:
    print(f"Exception récupérée : {e}")


print("\nFin du programme.")

