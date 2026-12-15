
from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True)
class Livre:

    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(
            asdict(self),
            ensure_ascii=False
        )

    def promo(self, prix_reduit):
        if prix_reduit <= 0 or prix_reduit >= self.prix:
            raise ValueError("Prix promotionnel invalide.")

        return Livre(
            self.titre,
            self.auteur,
            self.annee,
            prix_reduit
        )
    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        return cls(**donnees)

if __name__ == "__main__":

    livre = Livre("1984", "George Orwell", 1949, 9.90)

    print(livre.to_json())

    livre_promo = livre.promo(7.90)

    print(livre_promo.to_json())
    print(livre.to_json())
