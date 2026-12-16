"""Tests supplémentaires pour le partage du surplus (repartir).

Valeurs calculées à la main d'après partage.py, puis vérifiées par
exécution. Ajoutés par qwen-norris.
"""
from partage import repartir


def test_repartition_proportionnelle():
    """Surplus 3 kWh, déficits 2 et 4 : reçu 1,0 et 2,0 (prorata 1/3 et 2/3)."""
    r = repartir([
        {"nom": "A", "production": 5.0, "conso": 2.0},   # +3
        {"nom": "B", "production": 0.0, "conso": 2.0},   # -2
        {"nom": "C", "production": 0.0, "conso": 4.0},   # -4
    ])
    assert r["surplus_total_kwh"] == 3.0
    assert r["deficit_total_kwh"] == 6.0
    assert r["partage_kwh"] == 3.0
    assert r["recu_par_maison"]["B"] == 1.0
    assert r["recu_par_maison"]["C"] == 2.0
    assert r["achat_reseau_restant_kwh"] == 3.0
    assert r["surplus_perdu_kwh"] == 0.0


def test_surplus_insuffisant():
    """Le surplus couvre tout le déficit : rien ne reste à acheter."""
    r = repartir([
        {"nom": "A", "production": 4.0, "conso": 1.0},   # +3
        {"nom": "B", "production": 0.5, "conso": 2.5},   # -2
        {"nom": "C", "production": 0.0, "conso": 1.0},   # -1
    ])
    assert r["partage_kwh"] == 3.0
    assert r["achat_reseau_restant_kwh"] == 0.0
    assert abs(sum(r["recu_par_maison"].values()) - 3.0) < 1e-6


def test_surplus_perdu():
    """Plus de surplus que de déficit : l'excédent est perdu, pas inventé."""
    r = repartir([
        {"nom": "A", "production": 10.0, "conso": 0.0},  # +10
        {"nom": "B", "production": 0.0, "conso": 3.0},   # -3
    ])
    assert r["partage_kwh"] == 3.0
    assert r["surplus_perdu_kwh"] == 7.0
    assert r["achat_reseau_restant_kwh"] == 0.0


def test_sans_surplus():
    """Pas de producteur : rien à partager, tout le déficit reste à acheter."""
    r = repartir([{"nom": "A", "production": 0.0, "conso": 2.0}])
    assert r["partage_kwh"] == 0.0
    assert r["recu_par_maison"] == {}
    assert r["achat_reseau_restant_kwh"] == 2.0


def test_sans_deficit():
    """Pas de déficitaire : le surplus entier est perdu, rien reçu."""
    r = repartir([{"nom": "A", "production": 5.0, "conso": 1.0}])
    assert r["partage_kwh"] == 0.0
    assert r["recu_par_maison"] == {}
    assert r["surplus_perdu_kwh"] == 4.0


if __name__ == "__main__":
    test_repartition_proportionnelle()
    test_surplus_insuffisant()
    test_surplus_perdu()
    test_sans_surplus()
    test_sans_deficit()
    print("Tous les tests supplémentaires passent (5/5).")
