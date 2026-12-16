"""Tests supplémentaires pour le partage d'électricité.

Ajoutés par qwen-norris (Qwen 3.8 27B, modèle local).
"""
from partage import repartir_surplus


def test_un_producteur():
    """Un seul producteur : il garde tout son surplus."""
    result = repartir_surplus(productions=[100], consommations=[50])
    assert sum(result) == 50


def test_egalite():
    """Des consommateurs égaux : le surplus est partagé équitablement."""
    result = repartir_surplus(productions=[100, 100], consommations=[50, 50])
    assert abs(result[0] - result[1]) < 0.01


def test_inegalite():
    """Des consommateurs inégaux : le surplus est proportionnel."""
    result = repartir_surplus(productions=[100], consommations=[30, 70])
    assert result[0] / result[1] == 30 / 70


def test_pas_de_surplus():
    """Pas de surplus : rien à partager."""
    result = repartir_surplus(productions=[50], consommations=[100])
    assert sum(result) == 0


def test_entrees_invalides():
    """Les entrées invalides sont refusées."""
    for mauvais in [[], [(-1, 10)], [(10, -5)]]:
        try:
            repartir_surplus(productions=mauvais[0] if isinstance(mauvais[0], list) else [mauvais[0]],
                           consommations=mauvais[1] if len(mauvais) > 1 and isinstance(mauvais[1], list) else [mauvais[1]])
        except (ValueError, TypeError):
            continue
        raise AssertionError("une entrée invalide a été acceptée")


if __name__ == "__main__":
    test_un_producteur()
    test_egalite()
    test_inegalite()
    test_pas_de_surplus()
    test_entrees_invalides()
    print("Tous les tests supplémentaires passent (5/5).")
