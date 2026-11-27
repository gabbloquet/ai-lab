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

## Cas W0350

**Texte**

Le 28 février 2026, Bertrand entre de lui-même dans un magasin de luminaires, sans avoir été abordé ni appelé par personne, et y achète une lampe de bureau. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 10 mars 2026. Le 12 mars 2026, Bertrand écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 28 février 2026.
- Le consommateur a reçu la livraison le 10 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0351

**Texte**

Le 16 novembre 2026, Marianne achète en ligne, sur le site d'un éditeur de presse, un numéro d'un magazine de décoration, sans prendre d'abonnement. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le magazine lui est livré le 23 novembre 2026. Le 26 novembre 2026, Marianne écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un numéro d'un magazine.
- Comment le contrat a été conclu : commande en ligne, le 16 novembre 2026.
- Le consommateur a reçu la livraison le 23 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0352

**Texte**

Le 18 octobre 2026, Loris commande un casque audio sur le site internet d'un magasin de matériel audio. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 22 octobre 2026. Le 5 novembre 2026, Loris écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : commande en ligne, le 18 octobre 2026.
- Le consommateur a reçu la livraison le 22 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0353

**Texte**

Le 6 février 2026, Pauline commande une couette sur le site internet d'un magasin de literie. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Pauline n'en recevra jamais par la suite. La couette lui est livrée le 16 février 2026. Le 29 septembre 2026, Pauline écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 6 février 2026.
- Le consommateur a reçu la livraison le 16 février 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 29 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0354

**Texte**

Le 4 mars 2026, Axel achète un jeu vidéo dématérialisé sur le site d'un éditeur de jeux. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Axel n'a encore ni téléchargé ni lancé le jeu. Le 6 mars 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : commande en ligne, le 4 mars 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 6 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0355

**Texte**

Le 26 juin 2026, Sarah commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 30 juin 2026. Le 3 juillet 2026, Sarah écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 26 juin 2026.
- Le consommateur a reçu la livraison le 30 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0356

**Texte**

Le 21 juillet 2026, une vendeuse d'une entreprise de matériel audio vient chez Bastien et lui vend, à son domicile, un casque audio. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 25 juillet 2026. Le 11 août 2026, Bastien écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 21 juillet 2026.
- Le consommateur a reçu la livraison le 25 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0357

**Texte**

Le 2 octobre 2026, Fanny entre de sa propre initiative dans un magasin d'articles de cuisine, sans avoir été abordée ni appelée par personne, et y achète une poêle. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 9 octobre 2026. Le 18 octobre 2026, Fanny écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 2 octobre 2026.
- Le consommateur a reçu la livraison le 9 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0358

**Texte**

Le 29 novembre 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Philibert y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Philibert reçoit le tableau le 6 décembre 2026. Le 17 décembre 2026, il écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 29 novembre 2026.
- Le consommateur a reçu la livraison le 6 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0359

**Texte**

Le 12 septembre 2026, un conseiller du gestionnaire du réseau de chaleur de sa ville vient chez Ginette, qui souscrit à son domicile un abonnement au chauffage urbain. Avant la signature, le conseiller lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 21 septembre 2026, Ginette écrit au gestionnaire pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement au chauffage urbain.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 12 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0360

**Texte**

Le 1er mars 2026, Florent souscrit en ligne, sur le site d'un fournisseur d'énergie, un contrat d'électricité pour son appartement. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 16 avril 2026, Florent écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'électricité.
- Comment le contrat a été conclu : commande en ligne, le 1er mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0361

**Texte**

Le 18 octobre 2026, Manuel commande un aspirateur sur le site internet d'un magasin d'électroménager. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Manuel n'en recevra jamais par la suite. L'aspirateur lui est livré le 20 octobre 2026. Le 11 novembre 2027, Manuel écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 18 octobre 2026.
- Le consommateur a reçu la livraison le 20 octobre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 11 novembre 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0362

**Texte**

Le 22 juin 2026, Agathe visite un salon du jardin, où le vendeur d'une jardinerie l'aborde à son stand et lui présente une chaise de jardin. Juste après, le même jour, elle commande la chaise en ligne, sur le site de la jardinerie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 26 juin 2026. Le 9 juillet 2026, Agathe écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 22 juin 2026.
- Le consommateur a reçu la livraison le 26 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0363

**Texte**

Le 23 mai 2026, Lucas souscrit sur le site internet d'une maison de thé une box de thé livrée chaque mois. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Il reçoit la première box le 26 mai 2026, et les suivantes doivent arriver chaque mois. Le 4 juin 2026, Lucas écrit à la maison de thé pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une box de thé livrée chaque mois.
- Comment le contrat a été conclu : commande en ligne, le 23 mai 2026.
- Le consommateur a reçu la livraison le 26 mai 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0364

**Texte**

Le 28 mai 2026, Irène commande une poêle sur le site internet d'un magasin d'articles de cuisine. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Irène n'en recevra jamais par la suite. La poêle lui est livrée le 1er juin 2026. Le 14 mars 2027, Irène écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 28 mai 2026.
- Le consommateur a reçu la livraison le 1er juin 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 14 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0365

**Texte**

Le 1er juin 2026, Mattéo achète un film en téléchargement sur le site d'une plateforme de vidéo. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Mattéo n'a encore ni téléchargé ni regardé le film. Le 21 juillet 2026, il écrit à la plateforme pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un film en téléchargement.
- Comment le contrat a été conclu : commande en ligne, le 1er juin 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0366

**Texte**

Le 28 janvier 2026, un vendeur d'un magasin d'électroménager vient chez Simone et lui vend, à son domicile, un grille-pain. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 3 février 2026. Le 15 février 2026, Simone écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 28 janvier 2026.
- Le consommateur a reçu la livraison le 3 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0367

**Texte**

Le 9 octobre 2026, Arnaud commande sur le site internet d'un magasin d'électroménager un lave-linge, avec sa livraison et son installation par un technicien. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le lave-linge est livré et installé le 12 octobre 2026. Le 9 décembre 2026, Arnaud écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un lave-linge livré et installé.
- Comment le contrat a été conclu : commande en ligne, le 9 octobre 2026.
- Le consommateur a reçu la livraison le 12 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0368

**Texte**

Le 1er novembre 2026, un vendeur d'un fabricant de meubles vient chez Evelyne et lui vend, à son domicile, deux meubles, dans une même commande livrée en plusieurs fois. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier meuble lui est livré le 6 novembre 2026 ; le second, dernière livraison de la commande, arrive le 14 novembre 2026. Le 17 novembre 2026, Evelyne écrit au fabricant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux meubles d'une même commande, livrés séparément.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 1er novembre 2026.
- Le consommateur a reçu la livraison le 6 novembre 2026, puis le 14 novembre 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0369

**Texte**

Le 29 mars 2026, Bérangère commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 7 avril 2026. Le 21 avril 2026, Bérangère écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 29 mars 2026.
- Le consommateur a reçu la livraison le 7 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0370

**Texte**

Le 15 juillet 2026, Sonia visite un salon de la maison, où une vendeuse d'un magasin de literie l'aborde à son stand et lui présente une couette. Juste après, le même jour, elle commande la couette en ligne, sur le site du magasin. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 24 juillet 2026. Le 8 août 2026, Sonia écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 15 juillet 2026.
- Le consommateur a reçu la livraison le 24 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0371

**Texte**

Le 11 juillet 2026, Edgar commande une poêle sur le site internet d'un magasin d'articles de cuisine. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat. La poêle lui est livrée le 15 juillet 2026. Edgar ne reçoit ces informations que plus tard, le 14 octobre 2026, par un courriel du magasin. Le 9 novembre 2026, il écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 11 juillet 2026.
- Le consommateur a reçu la livraison le 15 juillet 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 14 octobre 2026.
- Le consommateur écrit au professionnel le 9 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0372

**Texte**

Le 3 mai 2026, Blanche marche dans une rue commerçante quand un vendeur d'une jardinerie l'aborde et lui présente une chaise de jardin. Juste après, elle le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise doit lui être livrée plus tard. Le 4 mai 2026, alors que rien ne lui a encore été livré, Blanche écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 3 mai 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0373

**Texte**

Le 17 juillet 2026, Baptiste commande un jeu vidéo vendu sous blister sur le site internet d'une boutique de jeux. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le jeu est livré sous scellé le 18 juillet 2026. Baptiste ne l'ouvre pas : l'emballage scellé n'a pas été ouvert. Le 23 juillet 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo sous blister, resté fermé.
- Comment le contrat a été conclu : commande en ligne, le 17 juillet 2026.
- Le consommateur a reçu la livraison le 18 juillet 2026.
- Le bien est livré sous scellé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0374

**Texte**

Le 11 mars 2026, Noémie commande en ligne, sur le site d'un cabinet d'orientation, un bilan de compétences. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, elle demande expressément que le bilan commence tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'elle perdra alors la possibilité de renoncer au contrat. Le bilan est entièrement réalisé le 15 mars 2026. Le 16 mars 2026, Noémie écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bilan de compétences.
- Comment le contrat a été conclu : commande en ligne, le 11 mars 2026.
- Le service a été entièrement exécuté le 15 mars 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0375

**Texte**

Le 16 mai 2026, Lazare marche dans une rue commerçante quand un vendeur d'un magasin d'articles de cuisine l'aborde et lui présente une poêle. Juste après, il le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 23 mai 2026. Le 8 juin 2026, Lazare écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 16 mai 2026.
- Le consommateur a reçu la livraison le 23 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0376

**Texte**

Le 11 octobre 2026, Inès visite un salon de la maison, où le vendeur d'un magasin de luminaires l'aborde à son stand et lui montre une lampe de bureau. Juste après, le même jour, elle commande la lampe en ligne, sur le site du magasin. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 18 octobre 2026. Le 26 novembre 2026, Inès écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 11 octobre 2026.
- Le consommateur a reçu la livraison le 18 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0377

**Texte**

Le 5 septembre 2026, Gauthier commande un grille-pain sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 9 septembre 2026. Le 26 septembre 2026, Gauthier écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 5 septembre 2026.
- Le consommateur a reçu la livraison le 9 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0378

**Texte**

Le 30 juin 2026, Héloïse commande sur le site internet d'un magasin d'électroménager un téléviseur, avec sa livraison et sa fixation au mur par un technicien. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le téléviseur est livré et fixé au mur le 4 juillet 2026. Le 3 septembre 2026, Héloïse écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un téléviseur livré et fixé au mur.
- Comment le contrat a été conclu : commande en ligne, le 30 juin 2026.
- Le consommateur a reçu la livraison le 4 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0379

**Texte**

Le 12 septembre 2026, Mael reçoit l'appel d'un vendeur d'une boutique de jeux, qui l'invite à venir découvrir un jeu vidéo dématérialisé. À la suite de cet appel, il se rend à la boutique et y signe l'achat le jour même. Le contrat est payant. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Mael demande expressément à pouvoir jouer tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. La boutique lui envoie une confirmation écrite de cet accord. Mael commence à télécharger le jeu le 14 septembre 2026. Le 17 septembre 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 12 septembre 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 14 septembre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0380

**Texte**

Le 22 septembre 2026, Raïssa commande en ligne, sur le site d'un traiteur, un repas pour une réception. Le contrat est payant. Le repas doit être servi le 16 octobre 2026, date fixée à la réservation. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 25 septembre 2026, Raïssa écrit au traiteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un repas traiteur pour une réception.
- Comment le contrat a été conclu : commande en ligne, le 22 septembre 2026.
- Le service doit être fourni le 16 octobre 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0381

**Texte**

Le 23 juin 2026, Thibaut commande une chaise de jardin sur le site internet d'une jardinerie. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 3 juillet 2026. Le 4 juillet 2026, Thibaut écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 23 juin 2026.
- Le consommateur a reçu la livraison le 3 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0382

**Texte**

Le 19 août 2026, Évariste reçoit l'appel d'un négociant en métaux précieux, qui l'invite à passer à son agence. À la suite de cet appel, il s'y rend et y achète le jour même des pièces d'or. Leur prix suit le cours de la bourse, un marché financier que le négociant ne contrôle pas. Avant la signature, le négociant lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les pièces lui sont livrées le 25 août 2026. Le 31 août 2026, Évariste écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des pièces d'or au cours de la bourse.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 19 août 2026.
- Le consommateur a reçu la livraison le 25 août 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0383

**Texte**

Le 18 mai 2026, Thérèse reçoit l'appel d'un éditeur de presse, qui lui propose un abonnement d'un an à un magazine de jardinage ; elle l'accepte au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, l'éditeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit le premier numéro le 27 mai 2026, et les suivants doivent arriver chaque mois. Le 6 juin 2026, Thérèse écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement d'un an à un magazine.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 18 mai 2026.
- Le consommateur a reçu la livraison le 27 mai 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 6 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0384

**Texte**

Le 4 février 2026, Elouan marche dans une rue commerçante quand un vendeur d'une boutique de randonnée l'aborde et lui présente un sac à dos. Juste après, il le suit dans la boutique et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 5 février 2026. Le 19 février 2026, Elouan écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 4 février 2026.
- Le consommateur a reçu la livraison le 5 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0385

**Texte**

Le 3 juin 2026, Aya marche dans une rue commerçante quand un vendeur d'un magasin de matériel audio l'aborde et lui présente un casque audio. Juste après, elle le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 9 juin 2026. Le 23 juin 2026, Aya écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 3 juin 2026.
- Le consommateur a reçu la livraison le 9 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0386

**Texte**

Le 26 février 2026, Côme marche dans une rue commerçante quand une vendeuse d'une boutique de randonnée l'aborde et lui présente un sac à dos. Juste après, il la suit dans la boutique et y signe l'achat. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 8 mars 2026. Le 26 mars 2026, Côme écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 26 février 2026.
- Le consommateur a reçu la livraison le 8 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0387

**Texte**

Le 27 août 2026, Romy commande sur le site internet d'un bijoutier une bague qu'elle fait graver à son prénom. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La bague gravée lui est livrée le 28 août 2026. Le 30 août 2026, Romy écrit au bijoutier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une bague gravée à son prénom.
- Comment le contrat a été conclu : commande en ligne, le 27 août 2026.
- Le consommateur a reçu la livraison le 28 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0388

**Texte**

Le 1er septembre 2026, Benoît souscrit en ligne, sur le site d'une entreprise de ménage, un contrat de ménage à domicile. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 10 septembre 2026, Benoît écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de ménage à domicile.
- Comment le contrat a été conclu : commande en ligne, le 1er septembre 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0389

**Texte**

Le 5 octobre 2026, Alix commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 9 octobre 2026. Le 22 octobre 2026, Alix écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 5 octobre 2026.
- Le consommateur a reçu la livraison le 9 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0390

**Texte**

Le 22 octobre 2026, Jean-Paul souscrit en ligne, sur le site d'un fournisseur d'énergie, un contrat de fourniture de gaz naturel pour sa maison. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 14 décembre 2026, Jean-Paul écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de gaz naturel.
- Comment le contrat a été conclu : commande en ligne, le 22 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0391

**Texte**

Le 31 janvier 2026, un vendeur d'une entreprise de matériel audio vient chez Solange et lui vend, à son domicile, un casque audio. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 3 février 2026. Le 14 février 2026, Solange écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 31 janvier 2026.
- Le consommateur a reçu la livraison le 3 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0392

**Texte**

Le 23 avril 2026, Lucie visite un salon de la gastronomie, où la vendeuse d'une pâtisserie l'aborde à son stand et lui présente ses gâteaux d'anniversaire. Juste après, le même jour, elle commande un gâteau d'anniversaire en ligne, sur le site de la pâtisserie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le gâteau lui est livré le 28 avril 2026. Le 4 mai 2026, Lucie écrit à la pâtisserie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un gâteau d'anniversaire.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 23 avril 2026.
- Le consommateur a reçu la livraison le 28 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0393

**Texte**

Le 2 février 2026, Gaston commande en ligne, sur le site d'un cabinet d'orientation, un bilan de compétences. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 9 février 2026, Gaston écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bilan de compétences.
- Comment le contrat a été conclu : commande en ligne, le 2 février 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0394

**Texte**

Le 2 décembre 2026, Evan reçoit l'appel d'un éditeur de jeux, qui lui propose un jeu vidéo dématérialisé ; il l'achète au téléphone, pendant cet appel. Le contrat est payant. Avant qu'il ne donne son accord, l'éditeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Evan n'a encore ni téléchargé ni lancé le jeu. Le 3 décembre 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 2 décembre 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0395

**Texte**

Le 5 mars 2026, une vendeuse d'une entreprise de produits d'hygiène vient chez Marthe et lui vend, à son domicile, une brosse à dents électrique. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Marthe la reçoit le 8 mars 2026 et, après la livraison, ouvre l'emballage scellé. Le 9 mars 2026, elle écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 5 mars 2026.
- Le consommateur a reçu la livraison le 8 mars 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0396

**Texte**

Le 27 juin 2026, un vendeur d'un magasin d'électroménager vient chez Gisèle et lui vend, à son domicile, un aspirateur. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 3 juillet 2026. Le 24 août 2026, Gisèle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 27 juin 2026.
- Le consommateur a reçu la livraison le 3 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0397

**Texte**

Le 9 septembre 2026, Félicien entre de lui-même dans un magasin d'électroménager, sans avoir été abordé ni appelé par personne, et y achète un aspirateur. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 10 septembre 2026. Le 14 septembre 2026, Félicien écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 9 septembre 2026.
- Le consommateur a reçu la livraison le 10 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0398

**Texte**

Le 7 janvier 2026, Ophélia reçoit l'appel d'un vendeur d'un magasin de matériel audio, qui lui propose un casque audio ; elle l'achète au téléphone, pendant cet appel. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat. Le casque lui est livré le 9 janvier 2026. Ophélia ne reçoit ces informations que plus tard, le 15 mars 2026, par un courriel du magasin. Le 8 mai 2026, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 7 janvier 2026.
- Le consommateur a reçu la livraison le 9 janvier 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 15 mars 2026.
- Le consommateur écrit au professionnel le 8 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0399

**Texte**

Le 10 juin 2026, Charlotte entre de sa propre initiative dans un magasin de literie, sans avoir été abordée ni appelée par personne, et y achète une couette. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 15 juin 2026. Le 20 juin 2026, Charlotte écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 10 juin 2026.
- Le consommateur a reçu la livraison le 15 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
