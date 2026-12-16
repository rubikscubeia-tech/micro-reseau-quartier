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
