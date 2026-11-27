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

## Cas W0000

**Texte**

Le 3 novembre 2026, Agnès entre de sa propre initiative dans une boutique de produits d'hygiène, sans avoir été abordée ni appelée par personne, et y achète une brosse à dents électrique. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Agnès la reçoit chez elle le 5 novembre 2026 et, après la livraison, ouvre l'emballage scellé. Le 11 novembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 3 novembre 2026.
- Le consommateur a reçu la livraison le 5 novembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0001

**Texte**

Le 8 janvier 2026, Paul commande un grille-pain sur le site internet d'un magasin d'électroménager. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Paul n'en recevra jamais par la suite. Le grille-pain lui est livré le 16 janvier 2026. Le 24 mars 2027, Paul écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 8 janvier 2026.
- Le consommateur a reçu la livraison le 16 janvier 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 24 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0002

**Texte**

Le 10 mars 2026, Fernand commande des pièces d'or sur le site internet d'un négociant en métaux précieux. Leur prix suit le cours de la bourse, un marché financier que le négociant ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les pièces lui sont livrées le 18 mars 2026. Le 28 mars 2026, Fernand écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des pièces d'or au cours de la bourse.
- Comment le contrat a été conclu : commande en ligne, le 10 mars 2026.
- Le consommateur a reçu la livraison le 18 mars 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0003

**Texte**

Le 14 octobre 2026, Lucie commande sur le site internet d'un bijoutier une bague qu'elle fait graver à son prénom. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La bague gravée lui est livrée le 23 octobre 2026. Le 30 octobre 2026, Lucie écrit au bijoutier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une bague gravée à son prénom.
- Comment le contrat a été conclu : commande en ligne, le 14 octobre 2026.
- Le consommateur a reçu la livraison le 23 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0004

**Texte**

Le 30 août 2026, Romane reçoit l'appel d'une pâtisserie, qui lui propose un gâteau d'anniversaire ; elle le commande au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, la pâtisserie lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le gâteau lui est livré le 8 septembre 2026. Le 26 octobre 2026, Romane écrit à la pâtisserie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un gâteau d'anniversaire.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 30 août 2026.
- Le consommateur a reçu la livraison le 8 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0005

**Texte**

Le 9 décembre 2026, Nathalie marche dans une rue commerçante quand un vendeur d'une pâtisserie l'aborde et lui présente ses gâteaux d'anniversaire. Juste après, elle le suit dans la boutique et y commande un gâteau d'anniversaire. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le gâteau lui est livré le 18 décembre 2026. Le 31 décembre 2026, Nathalie écrit à la pâtisserie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un gâteau d'anniversaire.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 9 décembre 2026.
- Le consommateur a reçu la livraison le 18 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0006

**Texte**

Le 31 juillet 2026, Hugo commande un grille-pain sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 7 août 2026. Le 14 août 2026, Hugo écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 31 juillet 2026.
- Le consommateur a reçu la livraison le 7 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0007

**Texte**

Le 17 juillet 2026, Éloïse visite un salon de la santé, où le vendeur d'une boutique de produits d'hygiène l'aborde à son stand et lui présente une brosse à dents électrique. Juste après, le même jour, elle la commande en ligne, sur le site de la boutique. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Éloïse la reçoit le 23 juillet 2026 et, après la livraison, ouvre l'emballage scellé. Le 29 juillet 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 17 juillet 2026.
- Le consommateur a reçu la livraison le 23 juillet 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0008

**Texte**

Le 30 septembre 2026, Benjamin souscrit en ligne, sur le site du gestionnaire du réseau de chaleur de sa ville, un abonnement au chauffage urbain pour son logement. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 13 novembre 2026, Benjamin écrit au gestionnaire pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement au chauffage urbain.
- Comment le contrat a été conclu : commande en ligne, le 30 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0009

**Texte**

Le 29 juillet 2026, Léa commande un grille-pain sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 8 août 2026. Le 16 août 2026, Léa écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 29 juillet 2026.
- Le consommateur a reçu la livraison le 8 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0010

**Texte**

Le 11 novembre 2026, Jacques marche dans une rue commerçante quand un vendeur d'un magasin d'électroménager l'aborde et lui présente une cuisinière. Juste après, il le suit dans le magasin et y signe l'achat de la cuisinière, avec sa livraison et son raccordement par un technicien. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La cuisinière est livrée et raccordée le 16 novembre 2026. Le 5 décembre 2026, Jacques écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une cuisinière livrée et raccordée.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 11 novembre 2026.
- Le consommateur a reçu la livraison le 16 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0011

**Texte**

Le 5 novembre 2026, Sarah visite un salon de la maison, où le vendeur d'un magasin de luminaires l'aborde à son stand et lui montre une lampe de bureau. Juste après, le même jour, elle commande la lampe en ligne, sur le site du magasin. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 9 novembre 2026. Le 26 novembre 2026, Sarah écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 5 novembre 2026.
- Le consommateur a reçu la livraison le 9 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0012

**Texte**

Le 7 janvier 2026, Roger se rend de lui-même à l'agence d'un fournisseur de fioul, sans avoir été abordé ni appelé par personne, et y commande du fioul domestique. Avant qu'il ne signe, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 14 janvier 2026 et versé dans la cuve de Roger, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 24 janvier 2026, Roger écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 7 janvier 2026.
- Le consommateur a reçu la livraison le 14 janvier 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0013

**Texte**

Le 1er mars 2026, un vendeur d'une jardinerie vient chez Mélissa et lui vend, à son domicile, une chaise de jardin. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 6 mars 2026. Le 23 mars 2026, Mélissa écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 1er mars 2026.
- Le consommateur a reçu la livraison le 6 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0014

**Texte**

Le 23 mars 2026, Charles reçoit l'appel d'une boutique de produits d'hygiène, qui lui propose une brosse à dents électrique ; il l'achète au téléphone, pendant cet appel. Avant qu'il ne donne son accord, la boutique lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La brosse à dents est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Charles la reçoit le 28 mars 2026 et la laisse dans sa boîte : l'emballage scellé n'a pas été ouvert. Le 31 mars 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée, restée fermée.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 23 mars 2026.
- Le consommateur a reçu la livraison le 28 mars 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0015

**Texte**

Le 19 octobre 2026, Martin commande des granulés de bois pour son poêle sur le site internet d'un fournisseur de combustibles. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les granulés sont livrés le 21 octobre 2026 et versés dans son silo, où ils se mélangent au stock déjà présent, sans pouvoir en être séparés. Le 25 octobre 2026, Martin écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des granulés de bois versés dans le silo.
- Comment le contrat a été conclu : commande en ligne, le 19 octobre 2026.
- Le consommateur a reçu la livraison le 21 octobre 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0016

**Texte**

Le 13 janvier 2026, Aline commande un sac à dos sur le site internet d'une boutique de randonnée. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 20 janvier 2026. Le 5 mars 2026, Aline écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commande en ligne, le 13 janvier 2026.
- Le consommateur a reçu la livraison le 20 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0017

**Texte**

Le 27 septembre 2026, Justine commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 2 octobre 2026. Le 17 octobre 2026, Justine écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 27 septembre 2026.
- Le consommateur a reçu la livraison le 2 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0018

**Texte**

Le 8 décembre 2026, un démonstrateur d'une marque d'outillage vient chez Gilbert et lui vend, à son domicile, une perceuse. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 15 décembre 2026. Le 30 décembre 2026, Gilbert écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 8 décembre 2026.
- Le consommateur a reçu la livraison le 15 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0019

**Texte**

Le 8 juin 2026, Ludovic commande une chaise de jardin sur le site internet d'une jardinerie. Lors de la commande, la jardinerie ne lui donne aucune information sur la possibilité de renoncer au contrat. La chaise lui est livrée le 9 juin 2026. Ludovic ne reçoit ces informations que plus tard, le 23 décembre 2026, par un courriel de la jardinerie. Le 27 décembre 2026, il écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 8 juin 2026.
- Le consommateur a reçu la livraison le 9 juin 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 23 décembre 2026.
- Le consommateur écrit au professionnel le 27 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0020

**Texte**

Le 5 avril 2026, Noémie commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 8 avril 2026. Le 22 avril 2026, Noémie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 5 avril 2026.
- Le consommateur a reçu la livraison le 8 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0021

**Texte**

Le 31 octobre 2026, Félix commande une lampe de bureau sur le site internet d'un magasin de luminaires. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 6 novembre 2026. Le 20 novembre 2026, Félix écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 31 octobre 2026.
- Le consommateur a reçu la livraison le 6 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0022

**Texte**

Le 18 mars 2026, Laure souscrit en ligne, sur le site du gestionnaire du réseau de chaleur de sa ville, un abonnement au chauffage urbain pour son appartement. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 21 mai 2026, Laure écrit au gestionnaire pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement au chauffage urbain.
- Comment le contrat a été conclu : commande en ligne, le 18 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0023

**Texte**

Le 14 juillet 2026, Raymond reçoit l'appel d'une maison de négoce, qui lui propose du vin en primeur ; il l'achète au téléphone, pendant cet appel. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché du vin, que la maison ne contrôle pas. Avant qu'il ne donne son accord, la maison lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 16 juillet 2026, Raymond écrit à la maison de négoce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin acheté en primeur.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 14 juillet 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0024

**Texte**

Le 19 octobre 2026, Clémence commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 22 octobre 2026. Le 28 décembre 2026, Clémence écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 19 octobre 2026.
- Le consommateur a reçu la livraison le 22 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0025

**Texte**

Le 1er mai 2026, Antoine commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 7 mai 2026. Le 24 mai 2026, Antoine écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 1er mai 2026.
- Le consommateur a reçu la livraison le 7 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0026

**Texte**

Le 12 septembre 2026, un vendeur d'une boutique de vidéo vient chez Pascal et lui vend, à son domicile, un coffret de films. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le coffret est livré sous scellé, dans un film plastique, le 19 septembre 2026, et Pascal ouvre l'emballage scellé après la livraison. Le 20 septembre 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un coffret de films sous film plastique.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 12 septembre 2026.
- Le consommateur a reçu la livraison le 19 septembre 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0027

**Texte**

Le 5 septembre 2026, Inès commande un grille-pain sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 13 septembre 2026. Le 28 septembre 2026, Inès écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 5 septembre 2026.
- Le consommateur a reçu la livraison le 13 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0028

**Texte**

Le 4 novembre 2026, Bertrand entre de lui-même dans un magasin d'articles de cuisine, sans avoir été abordé ni appelé par personne, et y achète une poêle. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 9 novembre 2026. Le 15 novembre 2026, Bertrand écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 4 novembre 2026.
- Le consommateur a reçu la livraison le 9 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0029

**Texte**

Le 31 juillet 2026, Yanis visite un salon de la musique, où le vendeur d'un magasin de matériel audio l'aborde à son stand et lui présente un casque audio. Juste après, le même jour, il commande le casque en ligne, sur le site du magasin. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 10 août 2026. Le 13 août 2026, Yanis écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 31 juillet 2026.
- Le consommateur a reçu la livraison le 10 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0030

**Texte**

Le 16 novembre 2026, Emma commande un tapis de salon sur le site internet d'une boutique de décoration. Lors de la commande, la boutique ne lui donne aucune information sur la possibilité de renoncer au contrat, et Emma n'en recevra jamais par la suite. Le tapis lui est livré le 25 novembre 2026. Le 17 janvier 2028, Emma écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 16 novembre 2026.
- Le consommateur a reçu la livraison le 25 novembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 17 janvier 2028 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0031

**Texte**

Le 11 septembre 2026, Philippe marche dans une rue commerçante quand un vendeur d'une cave à vin l'aborde et lui présente un vin livré sous huit jours. Juste après, il le suit dans la boutique et y signe l'achat. Le prix de ce vin suit les cours du marché du vin, que la cave ne contrôle pas. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les bouteilles lui sont livrées le 18 septembre 2026. Le 22 septembre 2026, Philippe écrit à la cave pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin livré sous huit jours, au prix lié au marché du vin.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 11 septembre 2026.
- Le consommateur a reçu la livraison le 18 septembre 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0032

**Texte**

Le 20 février 2026, Adèle commande une couette sur le site internet d'un magasin de literie. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Adèle n'en recevra jamais par la suite. La couette lui est livrée le 22 février 2026. Le 27 mars 2027, Adèle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 20 février 2026.
- Le consommateur a reçu la livraison le 22 février 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 27 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0033

**Texte**

Le 24 septembre 2026, Corentin marche dans une rue commerçante quand une vendeuse d'un magasin de literie l'aborde et lui présente une couette. Juste après, il la suit dans le magasin et y signe l'achat. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 26 septembre 2026. Le 19 octobre 2026, Corentin écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 24 septembre 2026.
- Le consommateur a reçu la livraison le 26 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0034

**Texte**

Le 10 décembre 2026, Gisèle achète en ligne, sur le site d'un éditeur de presse, un numéro d'un magazine de voyage, sans prendre d'abonnement. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le magazine lui est livré le 16 décembre 2026. Le 18 décembre 2026, Gisèle écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un numéro d'un magazine.
- Comment le contrat a été conclu : commande en ligne, le 10 décembre 2026.
- Le consommateur a reçu la livraison le 16 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0035

**Texte**

Le 2 octobre 2026, Enzo commande un jeu vidéo vendu sous blister sur le site internet d'une boutique de jeux. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le jeu est livré sous scellé le 4 octobre 2026. Enzo ne l'ouvre pas : l'emballage scellé n'a pas été ouvert. Le 10 octobre 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo sous blister, resté fermé.
- Comment le contrat a été conclu : commande en ligne, le 2 octobre 2026.
- Le consommateur a reçu la livraison le 4 octobre 2026.
- Le bien est livré sous scellé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0036

**Texte**

Le 16 septembre 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Claudine y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Claudine reçoit le tableau le 22 septembre 2026. Le 26 septembre 2026, elle écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 16 septembre 2026.
- Le consommateur a reçu la livraison le 22 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0037

**Texte**

Le 23 mai 2026, un jardinier d'une entreprise d'espaces verts vient chez Dominique, qui signe à son domicile un contrat d'entretien de son jardin. Le contrat est payant. Avant la signature, le jardinier lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Dominique demande expressément que les travaux commencent tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. L'entretien est entièrement réalisé le 26 mai 2026. Le 3 juin 2026, Dominique écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 23 mai 2026.
- Le service a été entièrement exécuté le 26 mai 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0038

**Texte**

Le 9 juin 2026, Aurore achète un livre numérique sur le site d'une librairie en ligne. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, elle demande expressément à pouvoir lire le livre tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'elle perdra alors la possibilité de renoncer au contrat. La librairie lui envoie une confirmation écrite de cet accord. Aurore commence à télécharger le livre le 10 juin 2026. Le 20 juin 2026, elle écrit à la librairie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un livre numérique.
- Comment le contrat a été conclu : commande en ligne, le 9 juin 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 10 juin 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0039

**Texte**

Le 26 juin 2026, Bruno commande des granulés de bois sur le site internet d'un fournisseur de combustibles. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les granulés sont livrés le 30 juin 2026 et versés dans son silo, où ils se mélangent au stock déjà présent, sans pouvoir en être séparés. Le 22 août 2026, Bruno écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des granulés de bois versés dans le silo.
- Comment le contrat a été conclu : commande en ligne, le 26 juin 2026.
- Le consommateur a reçu la livraison le 30 juin 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0040

**Texte**

Le 7 juin 2026, Héloïse réserve en ligne, sur le site d'une entreprise de déménagement, le déménagement de son appartement. Le contrat est payant. Le déménagement doit avoir lieu le 9 juillet 2026, date fixée à la réservation. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 18 juin 2026, Héloïse écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un déménagement.
- Comment le contrat a été conclu : commande en ligne, le 7 juin 2026.
- Le service doit être fourni le 9 juillet 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0041

**Texte**

Le 2 mars 2026, Albert commande un lingot d'argent sur le site internet d'un négociant en métaux précieux. Son prix suit le cours du marché de l'argent métal, un marché financier que le négociant ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le lingot lui est livré le 5 mars 2026. Le 13 mars 2026, Albert écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un lingot d'argent au cours du marché.
- Comment le contrat a été conclu : commande en ligne, le 2 mars 2026.
- Le consommateur a reçu la livraison le 5 mars 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0042

**Texte**

Le 28 septembre 2026, Julie souscrit en ligne, sur le site du gestionnaire du réseau de chaleur de sa ville, un abonnement au chauffage urbain. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 7 décembre 2026, Julie écrit au gestionnaire pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement au chauffage urbain.
- Comment le contrat a été conclu : commande en ligne, le 28 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 7 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0043

**Texte**

Le 6 décembre 2026, Mathéo commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 14 décembre 2026. Le 29 décembre 2026, Mathéo écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 6 décembre 2026.
- Le consommateur a reçu la livraison le 14 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0044

**Texte**

Le 16 novembre 2026, Rachel commande un grille-pain sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 22 novembre 2026. Le 8 décembre 2026, Rachel écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 16 novembre 2026.
- Le consommateur a reçu la livraison le 22 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0045

**Texte**

Le 9 octobre 2026, un démonstrateur d'une marque d'outillage vient chez Bernard et lui vend, à son domicile, une perceuse. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 14 octobre 2026. Le 29 octobre 2026, Bernard écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 9 octobre 2026.
- Le consommateur a reçu la livraison le 14 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0046

**Texte**

Le 13 janvier 2026, Maëlle commande sur le site internet d'un atelier d'impression un t-shirt imprimé avec une photo qu'elle envoie elle-même. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le t-shirt lui est livré le 21 janvier 2026. Le 31 janvier 2026, Maëlle écrit à l'atelier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un t-shirt imprimé avec la photo du client.
- Comment le contrat a été conclu : commande en ligne, le 13 janvier 2026.
- Le consommateur a reçu la livraison le 21 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0047

**Texte**

Le 19 septembre 2026, Victor reçoit l'appel d'un vendeur d'un magasin de bricolage, qui l'invite à venir voir une perceuse. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 20 septembre 2026. Le 16 octobre 2026, Victor écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 19 septembre 2026.
- Le consommateur a reçu la livraison le 20 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0048

**Texte**

Le 23 novembre 2026, Gaston se rend de lui-même à l'agence d'un fournisseur de fioul, sans avoir été abordé ni appelé par personne, et y commande du fioul domestique. Avant qu'il ne signe, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 25 novembre 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 26 novembre 2026, Gaston écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 23 novembre 2026.
- Le consommateur a reçu la livraison le 25 novembre 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0049

**Texte**

Le 23 novembre 2026, une vendeuse d'une maroquinerie vient chez Patricia et lui vend, à son domicile, un sac à dos. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 26 novembre 2026. Le 9 janvier 2027, Patricia écrit à la maroquinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 23 novembre 2026.
- Le consommateur a reçu la livraison le 26 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 janvier 2027 pour renoncer au contrat.

**Écarts signalés** : aucun
