# Relecture des cas de rétractation

Chaque cas ci-dessous est un texte rédigé à partir d'une liste de faits. Ta tâche : dire, pour
chaque cas, si le texte permet à un lecteur attentif de retrouver **chacun** des faits listés,
**sans ambiguïté**, et sans fait en plus qui changerait la situation.

Réponds `rewrite` si au moins une de ces conditions est remplie, `ok` sinon :
- un fait de la liste manque, est flou, ou peut se lire de deux façons ;
- le texte contredit un fait de la liste, ou ajoute un fait qui pourrait changer la situation
  (une autre date, une précision sur l'emballage, la fraîcheur, la personnalisation, le prix) ;
- le texte emploie une qualification juridique (« hors établissement », « démarchage »,
  « exclu », « délai expiré »…), cite un article de loi, ou laisse entendre si le consommateur
  peut renoncer au contrat.

Les « écarts signalés » viennent d'une extraction automatique : ils indiquent où regarder, mais
ne suffisent pas à conclure. Juge sur le texte.

Format de réponse : une ligne JSON par cas, dans l'ordre, et rien d'autre :

    {"case_id": "W0000", "verdict": "ok", "reason": ""}
    {"case_id": "W0001", "verdict": "rewrite", "reason": "La date de livraison manque."}

`reason` est vide pour `ok`, et dit en une phrase ce qui ne va pas pour `rewrite`.

## Cas W0150

**Texte**

Le 11 janvier 2026, une vendeuse d'un magasin de literie vient chez Colette et lui vend, à son domicile, une couette. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 18 janvier 2026. Le 25 janvier 2026, Colette écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 11 janvier 2026.
- Le consommateur a reçu la livraison le 18 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0151

**Texte**

Le 3 février 2026, Frédéric commande sur le site internet d'un fabricant de meubles un canapé fabriqué aux dimensions qu'il indique dans sa commande. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le canapé lui est livré le 6 février 2026. Le 8 février 2026, Frédéric écrit au fabricant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un canapé fabriqué aux dimensions demandées.
- Comment le contrat a été conclu : commande en ligne, le 3 février 2026.
- Le consommateur a reçu la livraison le 6 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0152

**Texte**

Le 4 avril 2026, Léonard se rend de lui-même à l'agence d'un fournisseur de fioul, sans avoir été abordé ni appelé par personne, et y commande du fioul domestique. Avant qu'il ne signe, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 10 avril 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 16 avril 2026, Léonard écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 4 avril 2026.
- Le consommateur a reçu la livraison le 10 avril 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0153

**Texte**

Le 16 mars 2026, Jacqueline participe à une excursion en car organisée par un vendeur de matériel informatique pour présenter ses produits. Pendant la sortie, elle lui achète un ordinateur et son écran, livrés en deux colis. Avant qu'elle ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit le premier colis le 17 mars 2026, puis le second, dernière livraison de la commande, le 25 mars 2026. Le 26 mars 2026, Jacqueline écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un ordinateur et son écran, livrés en deux colis.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 16 mars 2026.
- Le consommateur a reçu la livraison le 17 mars 2026, puis le 25 mars 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0154

**Texte**

Le 7 janvier 2026, Benoît commande une lampe de bureau sur le site internet d'un magasin de luminaires. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Benoît n'en recevra jamais par la suite. La lampe lui est livrée le 14 janvier 2026. Le 14 mars 2027, Benoît écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 7 janvier 2026.
- Le consommateur a reçu la livraison le 14 janvier 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 14 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0155

**Texte**

Le 11 août 2026, Romain participe à une excursion en car organisée par un vendeur de matériel audio pour présenter ses produits. Pendant la sortie, il lui achète un casque audio. Avant qu'il ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque doit lui être livré plus tard. Le 12 août 2026, alors que rien ne lui a encore été livré, Romain écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 11 août 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0156

**Texte**

Le 18 novembre 2026, un conseiller d'un éditeur de jeux vient chez Sacha et lui vend, à son domicile, un jeu vidéo dématérialisé. Le contrat est payant. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Sacha demande expressément à pouvoir jouer tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. L'éditeur ne lui envoie ensuite aucune confirmation de cet accord. Sacha commence à télécharger le jeu le 21 novembre 2026. Le 24 novembre 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 18 novembre 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 21 novembre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel ne lui a envoyé aucune confirmation de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0157

**Texte**

Le 9 juillet 2026, Clément commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 19 juillet 2026. Le 4 août 2026, Clément écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 9 juillet 2026.
- Le consommateur a reçu la livraison le 19 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0158

**Texte**

Le 8 août 2026, Renée participe à une excursion en car organisée par un vendeur d'électroménager pour présenter ses produits. Pendant la sortie, elle lui achète un aspirateur. Avant qu'elle ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur doit lui être livré plus tard. Le 12 août 2026, alors que rien ne lui a encore été livré, Renée écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 8 août 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0159

**Texte**

Le 15 septembre 2026, Hector commande un grille-pain sur le site internet d'un magasin d'électroménager. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Hector n'en recevra jamais par la suite. Le grille-pain lui est livré le 23 septembre 2026. Le 26 octobre 2027, Hector écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 15 septembre 2026.
- Le consommateur a reçu la livraison le 23 septembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 26 octobre 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0160

**Texte**

Le 17 mai 2026, Elsa commande une lampe de bureau sur le site internet d'un magasin de luminaires. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 22 mai 2026. Le 26 mai 2026, Elsa écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 17 mai 2026.
- Le consommateur a reçu la livraison le 22 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0161

**Texte**

Le 26 avril 2026, Marius commande en ligne, sur le site d'un cabinet d'orientation, un bilan de compétences. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 30 avril 2026, Marius écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bilan de compétences.
- Comment le contrat a été conclu : commande en ligne, le 26 avril 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0162

**Texte**

Le 5 mars 2026, Lisa reçoit l'appel d'une pâtisserie, qui lui propose un gâteau d'anniversaire ; elle le commande au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, la pâtisserie lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le gâteau lui est livré le 11 mars 2026. Le 14 mars 2026, Lisa écrit à la pâtisserie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un gâteau d'anniversaire.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 5 mars 2026.
- Le consommateur a reçu la livraison le 11 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0163

**Texte**

Le 12 mars 2026, une vendeuse d'une entreprise de produits d'hygiène vient chez Denise et lui vend, à son domicile, une brosse à dents électrique. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Denise la reçoit le 19 mars 2026 et, après la livraison, ouvre l'emballage scellé. Le 29 mars 2026, elle écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 12 mars 2026.
- Le consommateur a reçu la livraison le 19 mars 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0164

**Texte**

Le 24 avril 2026, un vendeur d'une boutique de décoration vient chez Bernadette et lui vend, à son domicile, un tapis de salon. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis doit lui être livré plus tard. Le 27 avril 2026, alors que rien ne lui a encore été livré, Bernadette écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 24 avril 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0165

**Texte**

Le 5 août 2026, Lucas commande une lampe de bureau sur le site internet d'un magasin de luminaires. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 15 août 2026. Le 25 août 2026, Lucas écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 5 août 2026.
- Le consommateur a reçu la livraison le 15 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0166

**Texte**

Le 1er juin 2026, Diane réserve en ligne, sur le site d'un cabinet d'orientation, une séance de bilan de compétences. Le contrat est payant. La séance doit avoir lieu le 24 juin 2026, date fixée à la réservation. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 3 juin 2026, Diane écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une séance de bilan de compétences fixée à une date précise.
- Comment le contrat a été conclu : commande en ligne, le 1er juin 2026.
- Le service doit être fourni le 24 juin 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0167

**Texte**

Le 15 juillet 2026, Gabin marche dans une rue commerçante quand un vendeur d'un magasin de luminaires l'aborde et lui présente une lampe de bureau. Juste après, il le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 24 juillet 2026. Le 25 juillet 2026, Gabin écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 15 juillet 2026.
- Le consommateur a reçu la livraison le 24 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0168

**Texte**

Le 12 août 2026, Victoire visite un salon de la maison, où une vendeuse d'un magasin de literie l'aborde à son stand et lui présente une couette. Juste après, le même jour, elle commande la couette en ligne, sur le site du magasin. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Victoire n'en recevra jamais par la suite. La couette lui est livrée le 19 août 2026. Le 5 janvier 2027, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 12 août 2026.
- Le consommateur a reçu la livraison le 19 août 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 5 janvier 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0169

**Texte**

Le 11 février 2026, Kenza souscrit en ligne, sur le site d'une entreprise de soutien scolaire, à des cours particuliers de mathématiques. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 21 février 2026, Kenza écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des cours particuliers de mathématiques.
- Comment le contrat a été conclu : commande en ligne, le 11 février 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0170

**Texte**

Le 12 mars 2026, Jeanne commande une brosse à dents électrique sur le site internet d'une boutique de produits d'hygiène. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Jeanne la reçoit le 18 mars 2026 et la laisse dans sa boîte : l'emballage scellé n'a pas été ouvert. Le 27 mars 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée, restée fermée.
- Comment le contrat a été conclu : commande en ligne, le 12 mars 2026.
- Le consommateur a reçu la livraison le 18 mars 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0171

**Texte**

Le 12 septembre 2026, Hugues entre de lui-même dans un magasin d'électroménager, sans avoir été abordé ni appelé par personne, et y achète un aspirateur. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 16 septembre 2026. Le 17 septembre 2026, Hugues écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 12 septembre 2026.
- Le consommateur a reçu la livraison le 16 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0172

**Texte**

Le 10 novembre 2026, un démonstrateur d'une marque d'outillage vient chez Eugène et lui vend, à son domicile, une perceuse. Le démonstrateur ne lui donne aucune information sur la possibilité de renoncer au contrat. La perceuse lui est livrée le 11 novembre 2026. Eugène ne reçoit ces informations que plus tard, le 12 mars 2027, par un courrier du vendeur. Le 19 avril 2027, il écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 10 novembre 2026.
- Le consommateur a reçu la livraison le 11 novembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 12 mars 2027.
- Le consommateur écrit au professionnel le 19 avril 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0173

**Texte**

Le 29 novembre 2026, Margot commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 9 décembre 2026. Le 11 décembre 2026, Margot écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 29 novembre 2026.
- Le consommateur a reçu la livraison le 9 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0174

**Texte**

Le 17 octobre 2026, un vendeur d'une jardinerie vient chez Léopold et lui vend, à son domicile, une chaise de jardin. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 26 octobre 2026. Le 12 novembre 2026, Léopold écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 17 octobre 2026.
- Le consommateur a reçu la livraison le 26 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0175

**Texte**

Le 27 septembre 2026, Mickaël commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 7 octobre 2026. Le 12 novembre 2026, Mickaël écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 27 septembre 2026.
- Le consommateur a reçu la livraison le 7 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0176

**Texte**

Le 9 mars 2026, Joseph commande du fioul domestique sur le site internet d'un fournisseur de combustibles. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 19 mars 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 22 mars 2026, Joseph écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : commande en ligne, le 9 mars 2026.
- Le consommateur a reçu la livraison le 19 mars 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0177

**Texte**

Le 9 septembre 2026, Bastien commande du vin sur le site internet d'un caviste, avec une livraison sous huit jours. Le prix de ce vin suit les cours du marché du vin, que le caviste ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les bouteilles lui sont livrées le 18 septembre 2026. Le 23 septembre 2026, Bastien écrit au caviste pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin livré sous huit jours, au prix lié au marché du vin.
- Comment le contrat a été conclu : commande en ligne, le 9 septembre 2026.
- Le consommateur a reçu la livraison le 18 septembre 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0178

**Texte**

Le 27 juillet 2026, Yasmina commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 29 juillet 2026. Le 10 août 2026, Yasmina écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 27 juillet 2026.
- Le consommateur a reçu la livraison le 29 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0179

**Texte**

Le 16 novembre 2026, Régis reçoit l'appel d'un vendeur d'un magasin de luminaires, qui lui propose une lampe de bureau ; il l'achète au téléphone, pendant cet appel. Avant qu'il ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 26 novembre 2026. Le 10 décembre 2026, Régis écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 16 novembre 2026.
- Le consommateur a reçu la livraison le 26 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0180

**Texte**

Le 14 août 2026, Ariane entre de sa propre initiative dans un magasin de luminaires, sans avoir été abordée ni appelée par personne, et y achète une lampe de bureau. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 21 août 2026. Le 25 août 2026, Ariane écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 14 août 2026.
- Le consommateur a reçu la livraison le 21 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0181

**Texte**

Le 17 septembre 2026, Julien commande une lampe de bureau sur le site internet d'un magasin de luminaires. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 18 septembre 2026. Le 11 octobre 2026, Julien écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 17 septembre 2026.
- Le consommateur a reçu la livraison le 18 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0182

**Texte**

Le 9 juillet 2026, Ninon achète en ligne, sur le site d'un éditeur, un logiciel en téléchargement. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Ninon n'a encore ni téléchargé ni utilisé le logiciel. Le 10 juillet 2026, elle écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en téléchargement.
- Comment le contrat a été conclu : commande en ligne, le 9 juillet 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0183

**Texte**

Le 16 novembre 2026, Olivia reçoit l'appel d'une vendeuse d'une boutique de produits d'hygiène, qui l'invite à venir voir une brosse à dents électrique. À la suite de cet appel, elle se rend à la boutique et y signe l'achat le jour même. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Olivia la reçoit le 18 novembre 2026 et, après la livraison, ouvre l'emballage scellé. Le 28 janvier 2027, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 16 novembre 2026.
- Le consommateur a reçu la livraison le 18 novembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 janvier 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0184

**Texte**

Le 22 mars 2026, un représentant d'une maison de cognac vient chez Armand et lui vend, à son domicile, du cognac en vente anticipée. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché des eaux-de-vie, que la maison ne contrôle pas. Avant la signature, le représentant lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 26 mars 2026, Armand écrit à la maison pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du cognac acheté en vente anticipée.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 22 mars 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0185

**Texte**

Le 3 octobre 2026, Théa commande un coffret de films sur le site internet d'une boutique de vidéo. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le coffret est livré sous scellé, dans un film plastique, le 13 octobre 2026 et, après la livraison, Théa ouvre l'emballage scellé. Le 23 octobre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un coffret de films sous film plastique.
- Comment le contrat a été conclu : commande en ligne, le 3 octobre 2026.
- Le consommateur a reçu la livraison le 13 octobre 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0186

**Texte**

Le 19 octobre 2026, Florian commande deux meubles sur le site internet d'un magasin d'ameublement, dans une même commande livrée en plusieurs fois. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier meuble lui est livré le 24 octobre 2026 ; le second, dernière livraison de la commande, arrive le 30 octobre 2026. Le 5 novembre 2026, Florian écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux meubles d'une même commande, livrés séparément.
- Comment le contrat a été conclu : commande en ligne, le 19 octobre 2026.
- Le consommateur a reçu la livraison le 24 octobre 2026, puis le 30 octobre 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0187

**Texte**

Le 26 juillet 2026, Jordan entre de lui-même dans un magasin d'électroménager, sans avoir été abordé ni appelé par personne, et y achète un aspirateur. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 29 juillet 2026. Le 6 août 2026, Jordan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 26 juillet 2026.
- Le consommateur a reçu la livraison le 29 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 6 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0188

**Texte**

Le 8 août 2026, Évan commande un jeu vidéo vendu sous blister sur le site internet d'une boutique de jeux. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le jeu est livré sous scellé le 13 août 2026. Évan ne l'ouvre pas : l'emballage scellé n'a pas été ouvert. Le 22 août 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo sous blister, resté fermé.
- Comment le contrat a été conclu : commande en ligne, le 8 août 2026.
- Le consommateur a reçu la livraison le 13 août 2026.
- Le bien est livré sous scellé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0189

**Texte**

Le 22 mars 2026, Flora entre de sa propre initiative dans une boutique de randonnée, sans avoir été abordée ni appelée par personne, et y achète un sac à dos. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 31 mars 2026. Le 8 avril 2026, Flora écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 22 mars 2026.
- Le consommateur a reçu la livraison le 31 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0190

**Texte**

Le 3 juillet 2026, Paolo marche dans une rue commerçante quand un vendeur d'un magasin de luminaires l'aborde et lui présente une lampe de bureau. Juste après, il le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 9 juillet 2026. Le 10 septembre 2026, Paolo écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 3 juillet 2026.
- Le consommateur a reçu la livraison le 9 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0191

**Texte**

Le 3 juin 2026, Josiane reçoit l'appel d'un vendeur d'un magasin d'électroménager, qui lui propose un grille-pain ; elle l'achète au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 12 juin 2026. Le 23 juin 2026, Josiane écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 3 juin 2026.
- Le consommateur a reçu la livraison le 12 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0192

**Texte**

Le 13 avril 2026, Thibault entre de lui-même dans un magasin d'articles de cuisine, sans avoir été abordé ni appelé par personne, et y achète une poêle. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 15 avril 2026. Le 25 avril 2026, Thibault écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 13 avril 2026.
- Le consommateur a reçu la livraison le 15 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0193

**Texte**

Le 30 octobre 2026, Aurélien entre de lui-même dans un magasin de matériel audio, sans avoir été abordé ni appelé par personne, et y achète un casque audio. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 6 novembre 2026. Le 8 novembre 2026, Aurélien écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 30 octobre 2026.
- Le consommateur a reçu la livraison le 6 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0194

**Texte**

Le 15 octobre 2026, Lilou commande un sac à dos sur le site internet d'une boutique de randonnée. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 21 octobre 2026. Le 3 novembre 2026, Lilou écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commande en ligne, le 15 octobre 2026.
- Le consommateur a reçu la livraison le 21 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0195

**Texte**

Le 13 octobre 2026, Bernard achète en ligne, sur le site d'un éditeur de presse, un numéro d'un magazine de bricolage, sans prendre d'abonnement. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le magazine lui est livré le 21 octobre 2026. Le 29 octobre 2026, Bernard écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un numéro d'un magazine.
- Comment le contrat a été conclu : commande en ligne, le 13 octobre 2026.
- Le consommateur a reçu la livraison le 21 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0196

**Texte**

Le 16 août 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Hortense y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Hortense reçoit le tableau le 25 août 2026. Le 31 août 2026, elle écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 16 août 2026.
- Le consommateur a reçu la livraison le 25 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0197

**Texte**

Le 22 février 2026, Marcelle marche dans une rue commerçante quand un représentant d'un éditeur de presse l'aborde et lui présente un magazine de couture. Juste après, elle le suit dans la boutique et y souscrit un abonnement d'un an à ce magazine. Avant la signature, le représentant lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit le premier numéro le 26 février 2026, et les suivants doivent arriver chaque mois. Le 3 mars 2026, Marcelle écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement d'un an à un magazine.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 22 février 2026.
- Le consommateur a reçu la livraison le 26 février 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0198

**Texte**

Le 15 février 2026, Léon commande du café en grains sur le site internet d'un torréfacteur. Le prix de ce café suit les cours du marché du café, que le torréfacteur ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le café lui est livré le 20 février 2026. Le 25 février 2026, Léon écrit au torréfacteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du café en grains au prix lié au marché du café.
- Comment le contrat a été conclu : commande en ligne, le 15 février 2026.
- Le consommateur a reçu la livraison le 20 février 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0199

**Texte**

Le 15 février 2026, Clara commande un grille-pain sur le site internet d'un magasin d'électroménager. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat. Le grille-pain lui est livré le 17 février 2026. Clara ne reçoit ces informations que plus tard, le 29 juin 2026, par un courriel du magasin. Le 1er juillet 2026, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 15 février 2026.
- Le consommateur a reçu la livraison le 17 février 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 29 juin 2026.
- Le consommateur écrit au professionnel le 1er juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
