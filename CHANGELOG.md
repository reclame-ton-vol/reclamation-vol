# Historique des versions

## 1.1.0 (décembre 2026)

- Avertissement fixe au début de la première réponse de chaque
  conversation, recopié mot pour mot (français ou anglais) : outil non
  officiel, pas un avis juridique, aucune garantie, aucune responsabilité
  de l'auteur, à vos risques et périls, acceptation de l'avertissement et de
  la licence.
- Le skill vouvoie l'utilisateur dans toutes ses réponses ; le bloc de fin
  s'appelle maintenant « À vérifier par vous ».
- Nouveau cas de test `avertissement-depart-vouvoiement` (8 cas de test).

## 1.0.0 (décembre 2026)

Première version publique.

- Sous-commandes : `urgence`, `dossier`, `calcul`, `lettre`, `deposer`,
  `suivi`, `veille`, `help`.
- Vérification de ce qui a changé à chaque utilisation, à partir de
  `reference/faits-dates.md` (14 faits datés, dernière vérification complète
  le 5 décembre 2026).
- Calculateur avec contrôle de double récupération (`outils/calcul.py`).
- Fiches de référence : règles du RPPA, décisions de l'OTC, recours au
  Québec, démarches et dépôt chez Air Canada.
- Règle « pas de simulation dans un robot de réclamation », tirée d'un cas
  réel.
- Dépôt chez Air Canada à jour au 5 décembre 2026 : robot Dis-moi AC, pas
  de courriel pour réclamer, tous les passagers cochés dès la première
  demande, dossier complété par la réponse au courriel de l'agent, voies
  écrites de secours (télécopieur, poste).
- Modèles de lettres en français et en anglais.
- Chaque montant, délai et règle cité avec sa source et sa date de
  vérification ; bloc « À vérifier par toi » à la fin de chaque livrable,
  hors du texte à envoyer.
- Mode guide par défaut : aucun outil de navigateur ni d'accès aux
  courriels requis ; Claude annonce chaque écran à partir des parcours
  observés et l'utilisateur clique.
- 7 cas de test dans `reclamation-vol/evals/`.
