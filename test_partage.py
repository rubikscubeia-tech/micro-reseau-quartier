from partage import repartir

QUARTIER = [
    {"nom": "maison A", "production": 4.0, "conso": 1.0},
    {"nom": "maison B", "production": 0.5, "conso": 2.5},
    {"nom": "maison C", "production": 0.0, "conso": 1.0},
]


def test_partage_reduit_l_achat():
    r = repartir(QUARTIER)
    assert r["surplus_total_kwh"] == 3.0
    assert r["deficit_total_kwh"] == 3.0
    assert r["partage_kwh"] == 3.0
    assert r["achat_reseau_restant_kwh"] == 0.0
    print("Quartier de test : 3 kWh partagés, achat au réseau évité en entier.")


def test_conservation_de_l_energie():
    r = repartir(QUARTIER)
    assert abs(sum(r["recu_par_maison"].values()) - r["partage_kwh"]) < 1e-6
    assert r["partage_kwh"] + r["surplus_perdu_kwh"] == r["surplus_total_kwh"]


def test_sans_surplus_rien_n_est_invente():
    r = repartir([{"nom": "A", "production": 0.0, "conso": 2.0}])
    assert r["partage_kwh"] == 0.0
    assert r["achat_reseau_restant_kwh"] == 2.0


if __name__ == "__main__":
    test_partage_reduit_l_achat()
    test_conservation_de_l_energie()
    test_sans_surplus_rien_n_est_invente()
    print("Tous les tests passent (3/3).")
