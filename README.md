# reclamation-vol : réclamer après un vol annulé ou retardé (Canada, Québec)

> [!CAUTION]
> ## À utiliser à vos risques et périls
> ### Ceci n'est pas un avis juridique. Aucune garantie. Aucune responsabilité de l'auteur.
>
> Ce n'est pas non plus un conseil professionnel de quelque nature que ce
> soit. C'est un outil non officiel d'information générale, qui fait
> travailler une intelligence artificielle, et une IA peut se tromper ou ne
> pas être à jour. Vérifiez chaque montant, délai et règle à la source
> officielle avant d'agir. **Vous restez seul responsable** de votre
> réclamation, de ce que vous envoyez et de vos délais.
>
> ### En utilisant ce skill ou les informations de ce dépôt, vous acceptez l'ensemble des conditions d'utilisation et le dégagement de responsabilité ([avertissement](AVERTISSEMENT.md) et [licence](LICENSE)).
>
> ### [Lire l'avertissement complet](AVERTISSEMENT.md) avant d'utiliser.

**[English version](README.en.md)**

**Version 1.1.0** · Règles vérifiées le 5 décembre 2026 · Licence MIT

Un skill pour Claude qui aide un passager à obtenir ce qui lui est dû quand un
vol tourne mal : replacement, remboursement, indemnité, dépenses. Il couvre le
moment où ça arrive, debout au comptoir à 5 h du matin, et l'après : dossier
de preuves, calcul, lettre, dépôt, recours.

Il est né d'une vraie annulation, et de toutes les erreurs qu'on peut faire
quand on est fatigué, pressé et seul devant une appli.

## Ce qu'il fait

| Commande | Quand l'utiliser |
|---|---|
| `/reclamation-vol urgence` | Le vol vient d'être annulé : quoi exiger, quoi ne **pas** cliquer, phrases à dire au comptoir |
| `/reclamation-vol dossier` | Monter le dossier de preuves : pièces, journal des appels, vérification de l'avion |
| `/reclamation-vol calcul` | Combien réclamer : ce qui est acquis, probable, à faire valoir, sans se faire payer deux fois |
| `/reclamation-vol lettre` | Rédiger sa réclamation écrite (français ou anglais) |
| `/reclamation-vol deposer` | Déposer pas à pas, avec la liste à préparer avant |
| `/reclamation-vol suivi` | Après la réponse ou 30 jours sans réponse : OTC, petites créances, rétrofacturation, assurance |
| `/reclamation-vol veille` | Revérifier les règles avant d'agir |
| `/reclamation-vol help` | La liste des commandes |

Sans commande, il demande simplement où vous en êtes.

## À chaque utilisation, il vérifie ce qui a changé

Les règles des passagers aériens bougent : un projet de loi fédéral (C-31)
est à l'étude, et le règlement (RPPA) fait l'objet d'un projet de
modification. Le skill garde la liste de chaque fait qui peut changer, avec
la date de sa dernière vérification
([`reference/faits-dates.md`](reclamation-vol/reference/faits-dates.md)). Au
début de chaque utilisation, il revérifie ceux qui touchent votre cas et vous
dit **en premier** si quelque chose a changé.

## Installation

**1. Télécharger le skill** (un seul fichier, pas besoin de compte GitHub) :
[**reclamation-vol.zip**](../../releases/latest/download/reclamation-vol.zip).
Ne le décompressez pas. En le téléchargeant, vous acceptez de l'utiliser à
vos risques et périls (voir l'[avertissement](AVERTISSEMENT.md)).

**2. L'ajouter dans Claude** (forfaits Free, Pro, Max, Team et Enterprise ;
l'exécution de code doit être activée) :

1. Ouvrez Claude, puis **Customize > Skills**.
2. Cliquez sur **+**, puis **Create skill**, puis **Upload a skill**.
3. Choisissez le fichier `reclamation-vol.zip`.
4. Vérifiez que le skill est activé dans la liste.

Ensuite, écrivez simplement à Claude : « Mon vol est annulé, aide-moi » ou
`/reclamation-vol help`.

Sur un forfait Team ou Enterprise, l'administrateur doit avoir activé les
skills. Les menus peuvent changer : en cas de doute, voir la page d'aide
officielle « Use skills in Claude » (support.claude.com).

**Claude Code** : copiez le dossier `reclamation-vol/` dans `~/.claude/skills/`.

Avant d'installer un skill trouvé en ligne, quel qu'il soit, lisez son
`SKILL.md` : c'est un texte lisible, et vous devez savoir ce qu'il demande à
Claude de faire. Ne téléchargez ce skill que depuis cette page.

## Pas besoin d'outil spécial

Aucune extension de navigateur ni accès à vos courriels n'est nécessaire.
Vous faites les clics, et Claude vous dit où aller et quoi répondre, écran
par écran, à partir de parcours observés sur de vrais dossiers. Si un écran a
changé, envoyez-lui une capture.

## Il cite ses sources, et vous vérifiez

Chaque montant, délai ou règle vient avec sa source (article du règlement,
décision de l'OTC, jugement, page officielle) et sa date de vérification.
Chaque calcul, lettre ou plan finit par un bloc « À vérifier par vous ». La
première réponse de chaque conversation commence par l'avertissement : pas
un avis juridique, aucune garantie, aucune responsabilité de l'auteur, à vos
risques et périls. L'IA peut se tromper ou ne pas être à jour : vérifiez à la
source avant d'agir. Vous restez responsable de votre réclamation.

## Exemples de demandes

- « Mon vol de 7 h est annulé pour maintenance, ils me replacent ce soir via
  Toronto, il y a un vol Porter à 10 h avec de la place. Je fais quoi ? Je
  suis au comptoir. »
- « On a pris le remboursement et racheté nos billets ailleurs. Combien je
  peux réclamer, sans me faire refuser pour double paiement ? »
- « La compagnie refuse mon indemnité pour "raisons de sécurité", mais
  l'avion a volé deux heures plus tard. OTC ou petites créances ? »

## Ce qu'il ne fait pas

- Il ne dépose, n'envoie, ne paie et n'annule **jamais** rien à votre place :
  il prépare, vous cliquez.
- Il ne remplace pas un avocat. Au-delà des petites créances, ou en cas de
  blessure, consultez-en un.
- **Portée** : vols au départ, à destination ou à l'intérieur du Canada ;
  recours québécois. Le dépôt pas à pas n'a été observé que chez Air Canada.
  Hors Québec, les petites créances relèvent de votre province. Les règles
  européennes (CE 261) et américaines ne sont pas couvertes.

## Vos données

- Votre dossier (billets, reçus, courriels) reste chez vous : le skill ne
  publie rien.
- **Ne publiez jamais votre code de réservation avec votre nom de famille**
  (forum, réseau social, capture d'écran partagée) : ensemble, ils donnent
  accès à votre réservation.
- **Un robot de réclamation peut déposer sans le clic final.** C'est arrivé
  pendant la création de ce skill. N'ouvrez le formulaire d'une compagnie que
  pour déposer pour vrai, une fois tout prêt, puis vérifiez vos courriels.
- **Cochez tous les passagers dès la première demande.** Chez Air Canada, on
  ne peut plus les ajouter par le robot ensuite : il faut attendre le
  courriel de l'agent et lui répondre.

## Une règle a changé ? Une erreur ?

Ouvrez une [issue](../../issues/new/choose) : « Une règle a changé » ou
« Problème ». Chaque signalement sert à tous les autres passagers.

## Aucune affiliation

Ce projet n'a aucun lien avec Air Canada, une autre compagnie aérienne,
l'Office des transports du Canada, Transports Canada, les tribunaux du Québec
ou une institution financière. Les noms sont cités pour décrire les règles et
les démarches, sans approbation de leur part.

## Licence

[MIT](LICENSE). Fourni « tel quel », sans garantie. Voir aussi
l'[avertissement](AVERTISSEMENT.md).
