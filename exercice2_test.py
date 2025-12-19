import unittest
from film import Film

class TestFilm(unittest.TestCase):
    def setUp(self):
        self.f1 = Film(titre="Inception", realisateur="Nolan", annee=2010, note=8.8)
        self.f2 = Film(titre="Metropolis", realisateur="Fritz Lang", annee=1927, note=8.3)

    def test_immutability(self):
        """Vérifie que l'on ne peut pas modifier un champ (frozen=True)."""
        with self.assertRaises(Exception):
            self.f1.note = 10.0

    def test_est_classique(self):
        """Vérifie la logique métier temporelle."""
        self.assertTrue(self.f2.est_classique())
        self.assertFalse(self.f1.est_classique())

    def test_comparaison(self):
        """Vérifie que le tri s'effectue bien par note croissante."""
        self.assertTrue(self.f2 < self.f1) 

    def test_json_roundtrip(self):
        """Vérifie que la sérialisation/désérialisation conserve les données."""
        json_str = self.f1.to_json()
        f_reconstitue = Film.from_json(json_str)
        self.assertEqual(self.f1, f_reconstitue)

if __name__ == '__main__':
    unittest.main()