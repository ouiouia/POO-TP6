
import unittest
from dataclasses import FrozenInstanceError

from livre import Livre


class TestLivre(unittest.TestCase):

    def setUp(self):
        self.livre = Livre(
            "1984",
            "George Orwell",
            1949,
            9.90
        )

    def test_creation_livre(self):
        self.assertEqual(self.livre.titre, "1984")
        self.assertEqual(self.livre.auteur, "George Orwell")
        self.assertEqual(self.livre.annee, 1949)
        self.assertEqual(self.livre.prix, 9.90)

    def test_to_json(self):
        resultat = self.livre.to_json()

        self.assertIn('"titre": "1984"', resultat)
        self.assertIn('"prix": 9.9', resultat)

    def test_immutabilite(self):
        with self.assertRaises(FrozenInstanceError):
            self.livre.prix = 5.0

    def test_promo(self):
        nouveau_livre = self.livre.promo(7.90)

        self.assertEqual(nouveau_livre.prix, 7.90)
        self.assertEqual(self.livre.prix, 9.90)

    def test_promo_invalide(self):
        with self.assertRaises(ValueError):
            self.livre.promo(12)

    def test_from_json(self):
        chaine = self.livre.to_json()
        nouveau_livre = Livre.from_json(chaine)

        self.assertEqual(nouveau_livre, self.livre)


if __name__ == "__main__":
    unittest.main()
