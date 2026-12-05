#!/usr/bin/env python3
"""Calculateur de réclamation de vol perturbé (RPPA, Canada).

Ce script ne remplace pas un avis juridique. Il applique les montants du
Règlement sur la protection des passagers aériens (DORS/2019-150) tel qu'en
vigueur au 28 nov. 2026 (dernière modification : 8 sept. 2022). Revérifier
le texte avant chaque usage : un nouveau règlement est attendu.

Usage :
    python3 calcul.py cas.json          # calcule un cas décrit en JSON
    python3 calcul.py --exemple         # affiche un JSON d'exemple à copier

Chaque montant sort avec une étiquette de solidité :
    ACQUIS        le règlement l'exige sans discussion possible
    PROBABLE      dû si la cause est bien « dans le contrôle, hors sécurité »
    À FAIRE VALOIR argument défendable, la compagnie va résister
"""

import json
import sys

# Art. 19(1) et 19(2) : indemnité retard ou annulation, selon le retard à l'arrivée
INDEMNITE = {
    "grande": [(9, 1000), (6, 700), (3, 400)],
    "petite": [(9, 500), (6, 250), (3, 125)],
}
INDEMNITE_REMBOURSEMENT = {"grande": 400, "petite": 125}  # art. 19(2)

# Art. 20 : refus d'embarquement (même montant grande ou petite compagnie)
REFUS_EMBARQUEMENT = [(9, 2400), (6, 1800), (0, 900)]

CAUSES = {
    "controle": "dans le contrôle de la compagnie, hors sécurité (art. 12)",
    "securite": "dans le contrôle, mais requise pour la sécurité (art. 11)",
    "hors_controle": "hors du contrôle de la compagnie (art. 10)",
    "inconnue": "cause non établie : la compagnie doit la prouver",
}

EXEMPLE = {
    "dossier": "Exemple : annulation pour maintenance, 3 passagers, dossier entier remboursé",
    "compagnie_taille": "grande",
    "cause_invoquee": "securite",
    "cause_contestable": True,
    "avis_jours_avant_depart": 0,
    "evenement": "annulation",
    "passagers": 3,
    "retard_arrivee_si_replacement_h": 21.1,
    "option_prise": "remboursement",
    "retard_arrivee_reel_h": 7.2,
    "prix_billets_total": 3400.00,
    "valeur_partie_non_utilisee": 3400.00,
    "rembourse_deja": 0.0,
    "depenses": [
        {"poste": "Billets d'une autre compagnie (replacement fait soi-même)", "montant": 1350.00,
         "solidite": "À FAIRE VALOIR", "remplace_transport": True},
        {"poste": "Retour racheté (la compagnie a annulé tout le dossier)", "montant": 1750.00,
         "solidite": "À FAIRE VALOIR", "remplace_transport": True},
    ],
}


def palier(heures, table):
    for seuil, montant in table:
        if heures >= seuil:
            return montant
    return 0


def indemnite_par_passager(cas, scenario):
    """Indemnité RPPA par passager pour un scénario donné."""
    taille = cas["compagnie_taille"]
    if cas["evenement"] == "refus_embarquement":
        return palier(cas.get("retard_arrivee_reel_h", 0), REFUS_EMBARQUEMENT)
    if cas.get("avis_jours_avant_depart", 0) > 14:
        return 0  # art. 12(2)(d) et 12(3)(d) : avisé plus de 14 jours avant
    if scenario == "remboursement":
        return INDEMNITE_REMBOURSEMENT[taille]
    return palier(cas.get("retard_arrivee_si_replacement_h", 0), INDEMNITE[taille])


def solidite_indemnite(cas):
    cause = cas["cause_invoquee"]
    if cause == "controle":
        return "PROBABLE"
    if cause == "inconnue":
        return "À FAIRE VALOIR"
    if cas.get("cause_contestable"):
        return "À FAIRE VALOIR"
    return "NON DÛ (sauf preuve contraire)"


def calculer(cas):
    n = cas["passagers"]
    taille = cas["compagnie_taille"]
    lignes = []
    out = {"dossier": cas.get("dossier", ""), "cause": CAUSES[cas["cause_invoquee"]]}

    for scenario in ("replacement", "remboursement"):
        par_pax = indemnite_par_passager(cas, scenario)
        out[scenario] = {
            "indemnite_par_passager": par_pax,
            "indemnite_totale": par_pax * n,
            "solidite": solidite_indemnite(cas),
        }

    # Remboursement de la partie non utilisée (art. 17(2)) : acquis dès que la
    # compagnie annule et que le replacement ne convient pas, peu importe la cause.
    if cas["evenement"] in ("annulation", "retard") and cas["option_prise"] == "remboursement":
        du = cas.get("valeur_partie_non_utilisee", 0) - cas.get("rembourse_deja", 0)
        lignes.append(("Remboursement de la partie non utilisée (art. 17(2), 30 jours)",
                       round(max(du, 0), 2), "ACQUIS"))

    choisi = cas["option_prise"] if cas["option_prise"] in ("replacement", "remboursement") else "remboursement"
    ind = out[choisi]
    lignes.append((f"Indemnité RPPA ({ind['indemnite_par_passager']} $ x {n})",
                   ind["indemnite_totale"], ind["solidite"]))

    for d in cas.get("depenses", []):
        lignes.append((d["poste"], d["montant"], d.get("solidite", "À FAIRE VALOIR")))

    # Test anti double récupération : le remboursement plus les billets de
    # remplacement ne doivent pas payer le voyage deux fois. La vraie perte de
    # transport est ce que le voyage effectué a coûté de plus que le prix d'origine.
    prix = cas.get("prix_billets_total")
    if prix is not None and cas["option_prise"] == "remboursement":
        remplacement = sum(d["montant"] for d in cas.get("depenses", []) if d.get("remplace_transport"))
        rembourse = cas.get("valeur_partie_non_utilisee", 0)
        cout_reel = round(prix - rembourse + remplacement, 2)
        out["controle_double"] = {
            "prix_origine": prix,
            "cout_reel_du_voyage": cout_reel,
            "vraie_perte_transport": round(max(cout_reel - prix, 0), 2),
            "remplacement_reclame": round(remplacement, 2),
        }

    out["lignes"] = lignes
    out["total_acquis"] = round(sum(m for _, m, s in lignes if s == "ACQUIS"), 2)
    out["total_probable"] = round(sum(m for _, m, s in lignes if s in ("ACQUIS", "PROBABLE")), 2)
    out["total_maximum"] = round(sum(m for _, m, s in lignes if not s.startswith("NON")), 2)
    if "controle_double" in out:
        c = out["controle_double"]
        # Plafonne les billets de remplacement à la vraie perte de transport.
        out["total_maximum"] = round(out["total_maximum"] - c["remplacement_reclame"]
                                     + min(c["remplacement_reclame"], c["vraie_perte_transport"]), 2)
    out["taille"] = taille
    return out


def fmt(montant):
    """Format québécois : espace pour les milliers, virgule décimale."""
    return f"{montant:,.2f}".replace(",", " ").replace(".", ",")


def afficher(r):
    print(f"Dossier : {r['dossier']}")
    print(f"Cause invoquée : {r['cause']}")
    print()
    print("Comparaison des options (indemnité seulement) :")
    for sc in ("replacement", "remboursement"):
        s = r[sc]
        print(f"  {sc:<14} {s['indemnite_par_passager']:>6} $ / passager"
              f"  = {s['indemnite_totale']:>7} $   [{s['solidite']}]")
    print()
    print("Réclamation détaillée (option prise) :")
    for poste, montant, sol in r["lignes"]:
        print(f"  {fmt(montant):>10} $  [{sol:<15}] {poste}")
    print()
    print(f"  Acquis             : {fmt(r['total_acquis']):>10} $")
    print(f"  Acquis + probable  : {fmt(r['total_probable']):>10} $")
    print(f"  Maximum défendable : {fmt(r['total_maximum']):>10} $  (billets de remplacement plafonnés à la vraie perte)")
    c = r.get("controle_double")
    if c:
        print()
        print("Contrôle de double récupération (billets de remplacement) :")
        print(f"  Prix d'origine du voyage       : {fmt(c['prix_origine']):>10} $")
        print(f"  Coût réel du voyage effectué   : {fmt(c['cout_reel_du_voyage']):>10} $")
        print(f"  Vraie perte de transport       : {fmt(c['vraie_perte_transport']):>10} $")
        if c["remplacement_reclame"] > c["vraie_perte_transport"]:
            print("  ATTENTION : réclamer tous les billets de remplacement EN PLUS du")
            print("  remboursement ferait payer le voyage deux fois. La compagnie et l'OTC")
            print("  le verront. Présenter ces billets comme argument subsidiaire, ou ne")
            print("  réclamer que la vraie perte ci-dessus.")
    print()
    print("Rappel : l'indemnité se paie en argent, sauf bon accepté par écrit (art. 21).")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    if sys.argv[1] == "--exemple":
        print(json.dumps(EXEMPLE, ensure_ascii=False, indent=2))
        return
    with open(sys.argv[1], encoding="utf-8") as f:
        cas = json.load(f)
    afficher(calculer(cas))


if __name__ == "__main__":
    main()
