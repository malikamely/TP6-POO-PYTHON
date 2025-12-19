from dataclasses import dataclass, asdict, replace
import json

@dataclass(frozen=True, slots=True, order=True)
class Livre:
    
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self) -> str:
        """Sérialise l'objet en chaîne JSON."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> 'Livre':
        """
        Retourne une nouvelle instance avec le prix modifié.
        Grâce à frozen=True, l'objet original reste intact.
        """
        return replace(self, prix=prix_reduit)

    @classmethod
    def from_json(cls, json_str: str) -> 'Livre':
        """Reconstitue une instance de Livre à partir d'un JSON."""
        data = json.loads(json_str)
        return cls(**data)


l1 = Livre("1984", "George Orwell", 1949, 9.90)
l2 = Livre("Le Meilleur des Mondes", "Aldous Huxley", 1932, 8.50)

l1_promo = l1.promo(7.50)

json_data = '{"titre": "Fahrenheit 451", "auteur": "Ray Bradbury", "annee": 1953, "prix": 10.0}'
l3 = Livre.from_json(json_data)

catalogue = [l1, l2, l3]
catalogue_trie = sorted(catalogue, key=lambda x: x.prix)

print(f"Livre original: {l1.prix}€ | Livre promo: {l1_promo.prix}€")
print(f"Premier prix du catalogue: {catalogue_trie[0].titre} ({catalogue_trie[0].prix}€)")