import unittest
from dataclasses import FrozenInstanceError

from film import Film


class TestFilm(unittest.TestCase):

    def setUp(self):
        self.film = Film(
            "Titanic",
            "James Cameron",
            1997,
            8.0
        )

    def test_creation(self):
        self.assertEqual(self.film.titre, "Titanic")
        self.assertEqual(self.film.annee, 1997)
        self.assertEqual(self.film.note, 8.0)

    def test_est_classique(self):
        self.assertTrue(self.film.est_classique())

    def test_film_recent(self):
        film = Film("Dune", "Denis Villeneuve", 2021, 8.5)
        self.assertFalse(film.est_classique())

    def test_to_json(self):
        resultat = self.film.to_json()
        self.assertIn('"titre": "Titanic"', resultat)

    def test_from_json(self):
        chaine = self.film.to_json()
        nouveau_film = Film.from_json(chaine)

        self.assertEqual(nouveau_film, self.film)

    def test_immutabilite(self):
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 9.0

    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            Film("Film", "Realisateur", 2020, 12)

    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            Film("", "Realisateur", 2020, 8.0)

    def test_annee_invalide(self):
        with self.assertRaises(ValueError):
            Film("Film", "Realisateur", -2020, 8.0)


if __name__ == "__main__":
    unittest.main()
