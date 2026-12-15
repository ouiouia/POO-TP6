from dataclasses import dataclass, asdict, field
import json


@dataclass(frozen=True, slots=True)
class Film:

    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):

        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Titre invalide.")

        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Realisateur invalide.")

        if type(self.annee) is not int or self.annee <= 0:
            raise ValueError("Annee invalide.")

        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)):
            raise ValueError("La note doit etre numerique.")

        if not 0 <= self.note <= 10:
            raise ValueError("La note doit etre entre 0 et 10.")
    def to_json(self):
        return json.dumps(
            asdict(self),
            ensure_ascii=False
        )
    def est_classique(self):
        return self.annee < 2000
    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        return cls(**donnees)

if __name__ == "__main__":

    film = Film(
        "Titanic",
        "James Cameron",
        1997,
        8.0
    )

    print(film.to_json())
    print("Film classique :", film.est_classique())
