
import csv
from datetime import datetime


class BatchProcessor:

    def __init__(self, fichier_csv):
        self.fichier_csv = fichier_csv
        self.fichier_entree = None
        self.fichier_journal = None
        self.operations = None

    # Ouverture des deux fichiers
    def __enter__(self):
        try:
            self.fichier_entree = open(
                self.fichier_csv, "r", encoding="utf-8"
            )

            self.fichier_journal = open(
                "journal.log", "a", encoding="utf-8"
            )

            self.operations = csv.reader(self.fichier_entree)

            self.journaliser("Début du traitement.")

            return self

        except (OSError, csv.Error) as e:
            print(f"Erreur lors de l'ouverture des fichiers : {e}")
            self.fermer_fichiers()
            raise

    # Traitement des opérations
    def traiter(self):
        try:
            for ligne in self.operations:

                if not ligne:
                    continue

                operation = ligne[0].strip()

                if not operation:
                    continue

                print(f"Traitement de l'opération : {operation}")

                self.journaliser(
                    f"Opération traitée : {operation}"
                )

        except (OSError, csv.Error) as e:
            self.journaliser(f"Erreur de lecture : {e}")
            raise

    # Écriture dans le journal
    def journaliser(self, message):
        try:
            date = datetime.now()
            self.fichier_journal.write(
                f"[{date}] {message}\n"
            )
            self.fichier_journal.flush()

        except OSError as e:
            print(f"Erreur d'écriture du journal : {e}")
            raise

    # Fermeture des fichiers
    def fermer_fichiers(self):
        for fichier in (self.fichier_journal, self.fichier_entree):
            if fichier is not None and not fichier.closed:
                try:
                    fichier.close()
                except OSError as e:
                    print(f"Erreur de fermeture : {e}")

    # Fin du gestionnaire de contexte
    def __exit__(self, exc_type, exc_value, traceback):

        try:
            if exc_type:
                self.journaliser(
                    f"Erreur durant le traitement : {exc_value}"
                )
            else:
                self.journaliser("Fin du traitement.")

        finally:
            self.fermer_fichiers()

        return False


# Programme principal
if __name__ == "__main__":

    try:
        with BatchProcessor("operations.csv") as batch:
            batch.traiter()

        print("Traitement terminé avec succès.")

    except (OSError, csv.Error) as e:
        print(f"Le traitement a échoué : {e}")

    except Exception as e:
        print(f"Erreur inattendue : {e}")

