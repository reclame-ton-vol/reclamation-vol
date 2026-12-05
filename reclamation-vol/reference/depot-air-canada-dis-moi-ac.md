# Déposer une réclamation chez Air Canada : le robot « Dis-moi AC »

Observé en direct en novembre 2026, dans un navigateur, à partir d'un cas réel (cas 2 de `lecons-apprises.md`).
Complété le 5 déc. 2026 (suivi d'un dossier, ajout de passagers, voies hors
robot). À compléter à chaque dépôt réel.

**Comment s'en servir** : l'utilisateur ouvre le site et clique lui-même.
Claude lui annonce chaque écran à partir des étapes ci-dessous, lui dit quoi
répondre, et lui demande une capture d'écran dès qu'un écran ne correspond
plus (le robot est en version bêta, il bouge).

**À lire d'abord : pas de mode essai.** Le robot a déjà ouvert un vrai
dossier sans le clic final. Voir l'étape 14 et la section « Il n'y a pas de
mode simulation » avant d'entrer.

## Ce qui a changé

- Le formulaire Web « Faites-nous savoir » et l'outil d'admissibilité sont
  remplacés par un robot conversationnel, **Dis-moi AC** (version bêta).
- Le robot le dit lui-même : c'est maintenant la façon de créer un dossier et
  de vérifier son admissibilité après une perturbation.
- **La demande est évaluée et traitée par un système entièrement automatisé,
  sans intervention humaine.** L'avis de confidentialité de Dis-moi AC parle
  d'un droit à une révision : si la réponse est un refus, demander une
  révision par une personne avant tout recours.

## Chemin

1. aircanada.com/relationsclientele redirige vers la page Soutien au client
   (aircanada.com/ca/fr/aco/home/fly/customer-support.html), parfois en
   passant par accc-prod.microsoftcrmportals.com.
2. Section « Liens utiles », bloc « Retards et annulations de vol », lien
   « vérifier votre admissibilité et soumettre une demande » : ouvre
   Dis-moi AC en plein écran.
3. Avis de confidentialité de Dis-moi AC : « J'accepte » ou « Refuser et
   quitter ». C'est à l'utilisateur de cliquer. L'avis demande de ne pas
   transmettre de données sensibles non essentielles (ex. médicales).
4. Choix de la langue (English / Français). La langue choisie sert pour toutes
   les communications suivantes.
5. Question libre « Comment puis-je vous aider? ». Le robot ne répond pas aux
   questions générales sur les pièces ou les modalités : il renvoie à la page
   « Retards, annulations et perturbations de vol », qui ne les détaille pas
   non plus. Écrire directement : « Je veux vérifier mon admissibilité à une
   indemnité pour un vol annulé par Air Canada. »
6. « Cette réclamation concerne-t-elle votre propre voyage, ou la
   soumettez-vous pour quelqu'un d'autre (famille, agence)? » Boutons
   « Mon propre voyage » / « Le voyage de quelqu'un d'autre ».
7. Encadré de rappel : traitement entièrement automatisé ; il faudra le code
   de réservation, le nom associé à la réservation et **tout reçu dont on veut
   obtenir le remboursement** ; si admissible, adresse, coordonnées et
   l'endroit où recevoir les fonds. Question « Souhaitez-vous commencer? »
   Oui / Non.
8. Identification : formulaire dans la conversation avec Prénom (et seconds
   prénoms), Nom de famille, Référence de réservation (tous obligatoires),
   bouton « Soumettre ».
9. Après « Soumettre » : le robot retrouve la réservation, **même annulée en
   entier** (cas 2, annulée le jour même) et salue le passager par son
   prénom. Si on tarde à répondre, il affiche « êtes-vous toujours là? » ;
   la session reste ouverte.
10. Vérification d'identité : code à usage unique envoyé aux coordonnées du
    dossier, au choix courriel ou cellulaire (affichés masqués). On peut dire
    qu'on n'y a pas accès. Le code doit être choisi et saisi par
    l'utilisateur lui-même.
11. Identité vérifiée. Le robot demande de cocher **tous les passagers** visés
    (liste tirée de la réservation, le demandeur marqué « (vous) ») : une
    seule demande est censée couvrir toute la réservation, enfant compris.
    Dans le cas 2, le dossier ouvert ne nommait pourtant que le
    demandeur : vérifier les noms dans l'accusé de réception. Attention :
    sur le formulaire, un clic peut décocher une case déjà cochée quand la
    page bouge ; vérifier les 3 cases avant « Soumettre ».
12. Attestation : « Avez-vous la permission de représenter [autres passagers]
    dans cette réclamation? » Oui, j'ai la permission / Non. C'est une
    déclaration du demandeur : obtenir l'accord des autres adultes avant (et
    du parent pour un enfant qui n'est pas le sien).
13. Choix des trajets : le robot affiche les trajets de la réservation sous
    forme de cartes (Départ, Retour), avec « Détails du vol » (numéros de vol,
    appareils, escales, durée), un bouton « Sélectionner » par carte, puis
    « Soumettre » ou « Aucun de ces vols ». On peut en choisir plusieurs.
    **Le robot montre l'itinéraire tel qu'Air Canada l'a enregistré**, pas
    toujours celui que le passager a acheté : vérifier chaque carte et faire
    une capture. Dans le cas 2, la carte Départ affichait le replacement
    (arrivée le lendemain, plus de 24 h de trajet), et la carte Retour un vol
    jamais acheté par le passager.
14. **La demande peut partir avant le clic final.** Dans le cas 2, la
    session a été laissée à l'écran du choix des trajets, sans cliquer
    « Soumettre ». Une vingtaine de minutes plus tard, un courriel « Nous
    avons bien reçu votre réclamation CCD-… » est arrivé : numéro de
    dossier, segment (le vol annulé), passagers concernés, réponse promise
    dans les 30 jours, bouton « Faire le suivi de votre demande ». Il ne
    nommait que le demandeur, alors que tous les passagers avaient été
    cochés et l'attestation donnée. Le déclencheur exact reste inconnu : la
    sélection d'un trajet, la fin de session, ou une étape antérieure.
    La suite du parcours après cet écran n'a pas été observée : en mode
    guide, demander une capture d'écran.

## Il n'y a pas de mode simulation

Le robot peut créer un dossier réel sans clic final (étape 14). Donc :

- **Ne jamais ouvrir Dis-moi AC « pour voir ».** N'y entrer qu'avec la liste
  ci-dessous complète, la lettre finale et les reçus prêts, et le passager
  présent pour décider.
- **Après toute session, chercher le courriel de confirmation** (expéditeur
  communications@info.aircanada.com, objet « Nous avons bien reçu votre
  réclamation CCD-… ») : il fait foi de la date de dépôt et fait partir le
  délai de 30 jours. Noter le numéro CCD au dossier.
- **Cocher tous les passagers dès la première demande**, puis **vérifier les
  passagers nommés dans la confirmation.** S'il en manque : le suivi par le
  robot ne permet pas de les ajouter (vérifié le 5 déc. 2026). Les ajouter en
  répondant au courriel de l'agent qui révise le dossier ; une demande
  séparée par le robot peut bloquer quand un mineur est coché (voir « Suivre
  un dossier, ajouter des passagers »). Ne pas déposer de doublon sans citer
  le premier dossier.
- Si une session est interrompue, partir du principe qu'un dossier existe
  peut-être et vérifier la boîte courriel avant d'en rouvrir une.
- **Le bouton « Faire le suivi de votre demande » n'ouvre pas une page
  d'état.** Il redirige vers la page Soutien au client et rouvre Dis-moi AC,
  avec son avis de confidentialité à accepter. Suivre ou compléter un
  dossier CCD se fait donc dans le même robot, avec les mêmes précautions
  qu'un dépôt : tout prêt avant d'entrer, et le passager accepte l'avis
  lui-même.

## Suivre un dossier, ajouter des passagers

Observé le 5 déc. 2026, en trois sessions sur le cas 2, pour ajouter des
passagers absents du dossier CCD.

**Deux entrées sur la page Soutien au client** (elle s'ouvre en anglais,
même depuis l'adresse française ; écrire au robot en français fonctionne) :

- « Status of a submitted query » puis « Check the status of my case » :
  suivi d'un dossier CCD (numéro de dossier et nom de famille).
- « Flight delays and cancellations » puis « check your eligibility and
  submit a claim » : nouvelle demande (même parcours que les étapes 3 à 13).

L'avis de confidentialité revient à chaque session : l'utilisateur l'accepte.

**Ce que le suivi d'un dossier CCD peut faire** : donner le statut (« still
evaluating the details », décision dans les 30 jours, avis par courriel).
**Ce qu'il ne peut pas faire** : ajouter un passager, une lettre ou une
pièce. Réponse du robot : l'agent qui révise le dossier écrira par courriel,
et on transmet le reste en lui répondant.

**« Le voyage de quelqu'un d'autre »** n'offre que trois liens : société de
réclamations, agence de voyages, ou parent, tuteur, aidant, tuteur légal,
assureur, institution financière. Rien pour un conjoint ou un co-passager qui
a réservé et payé pour tous. Ne pas cocher un lien faux : passer par « Mon
propre voyage » si le déposant était passager de la réservation.

**Blocage avec un mineur** : deux demandes sur deux se sont arrêtées juste
après l'attestation de permission, avec un mineur coché. Le robot affiche
« brève interruption », puis « Un problème est survenu [...] veuillez ne pas
le soumettre de nouveau. Nous allons vérifier. » Aucun courriel de
confirmation n'a suivi. Ne pas insister une troisième fois : passer à une
autre voie.

**Autres comportements** :

- La réponse « No » à « anything else? » peut se cocher sans clic de
  l'utilisateur : capturer avant chaque clic.
- Fermer la fenêtre efface l'historique (« Vous perdrez tout l'historique du
  clavardage ») : capturer toute la conversation (haut, milieu, bas) et la
  transcrire avant de fermer.

## Hors du robot : courriel, télécopieur, poste, téléphone

En date du 5 décembre 2026 :

- **Air Canada n'a pas de courriel pour réclamer.** Le lien « courriel » de la
  page Nous joindre renvoie à la page Soutien au client, donc au robot.
- **La confirmation de réclamation est « ne pas répondre »**
  (communications@info.aircanada.com, boîte non surveillée). Ne rien y
  répondre.
- **La réponse de l'agent vient d'une vraie boîte.** Dans le cas 1 (juin
  2026), l'agent a écrit depuis une adresse des Relations clientèle
  (@aircanada.ca), en « RE: » sur le fil de la demande, avec un numéro de
  dossier CAS-…. C'est par là qu'on ajoute des passagers, une lettre ou des
  pièces. Quand le courriel arrive, vérifier l'expéditeur et l'adresse de
  réponse avant d'écrire.
- **Voies écrites de secours** : télécopieur des Relations clientèle,
  1 866 584-0380 ou 1 403 569-5333 ; poste à Air Canada, Relations
  clientèle, C.P. 64239, RPO Thorncliffe, Calgary (Alberta) T2K 6J7. Garder
  la preuve d'envoi. Revérifier ces coordonnées sur la page Nous joindre
  d'Air Canada avant d'envoyer.
- **Téléphone** : dans le cas 1, un appel aux agents a permis de se faire
  expliquer le paiement. Une personne de confiance peut appeler pour le
  passager si elle a accès au compte de fidélité.

## Durée et comportement

- Du clic sur le lien à l'écran de choix des trajets : environ 11 minutes
  au total, réponses du robot en 5 à 15 secondes.
- Chaque formulaire envoyé affiche « Soumis » et se fige : impossible de
  revenir corriger une réponse dans la même conversation.
- Si la page semble figée pendant l'attente d'une réponse, ne pas recharger
  tout de suite : la conversation reste à l'écran, revenir à l'onglet.

## Liste à préparer avant d'ouvrir le robot

1. Code de réservation et nom exact comme sur le billet (sans accents si le
   billet n'en a pas).
2. Téléphone ou boîte courriel du dossier, pour le code à usage unique.
3. Accord écrit des autres adultes de la réservation (et du parent pour un
   enfant).
4. Reçus numérotés, un fichier par dépense, avec une phrase par reçu qui dit
   en quoi l'annulation l'a causé.
5. La lettre de réclamation (pour un champ libre, puis pour la révision
   humaine et l'OTC).
6. Adresse postale et mode de versement souhaité (chèque, virement ; dans
   le cas 1, Air Canada a payé par virement Interac, un par passager).
7. Captures déjà faites : courriel d'annulation, replacement, suivi de vol de
   l'appareil.

## Conséquences pour le skill

- Préparer AVANT d'ouvrir le robot : code de réservation, nom exact comme sur
  le billet, reçus en PDF ou image (un fichier par dépense), adresse, mode de
  versement souhaité.
- La lettre rédigée reste utile : pour un champ libre s'il y en a un, pour la
  demande de révision humaine, et pour l'OTC ou les petites créances.
- Une réservation annulée en entier reste trouvable par le robot (vérifié
  dans le cas 2).
- Avoir sous la main le téléphone ou la boîte courriel du dossier : un code
  à usage unique est exigé avant d'aller plus loin.
- Les dépenses (repas, transport) se réclament dans le même parcours, avec
  reçus.
