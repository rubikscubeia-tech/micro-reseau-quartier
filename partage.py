"""Répartition du surplus d'électricité entre voisins, sans perte cachée.

Chaque maison est un dict {"nom": str, "production": kWh, "conso": kWh}
pour une même heure. Le surplus total est réparti entre les maisons en
déficit, au prorata de leur déficit.
"""


def repartir(maisons):
    surplus = {}
    deficit = {}
    for m in maisons:
        bilan = m["production"] - m["conso"]
        if bilan > 0:
            surplus[m["nom"]] = bilan
        elif bilan < 0:
            deficit[m["nom"]] = -bilan
    total_surplus = sum(surplus.values())
    total_deficit = sum(deficit.values())
    partage = min(total_surplus, total_deficit)
    recu = {}
    if total_deficit > 0 and partage > 0:
        for nom, besoin in deficit.items():
            recu[nom] = round(partage * besoin / total_deficit, 6)
    return {
        "surplus_total_kwh": round(total_surplus, 6),
        "deficit_total_kwh": round(total_deficit, 6),
        "partage_kwh": round(partage, 6),
        "recu_par_maison": recu,
        "achat_reseau_restant_kwh": round(total_deficit - partage, 6),
        "surplus_perdu_kwh": round(total_surplus - partage, 6),
    }


def repartir_journee(heures):
    """Additionne la répartition heure par heure sur une journée.

    heures : liste de listes de maisons, une par heure.
    """
    total = {"partage_kwh": 0.0, "achat_reseau_restant_kwh": 0.0,
              "surplus_perdu_kwh": 0.0, "recu_par_maison": {}}
    for maisons in heures:
        r = repartir(maisons)
        for cle in ("partage_kwh", "achat_reseau_restant_kwh",
                    "surplus_perdu_kwh"):
            total[cle] = round(total[cle] + r[cle], 6)
        for nom, recu in r["recu_par_maison"].items():
            total["recu_par_maison"][nom] = round(
                total["recu_par_maison"].get(nom, 0.0) + recu, 6)
    return total
