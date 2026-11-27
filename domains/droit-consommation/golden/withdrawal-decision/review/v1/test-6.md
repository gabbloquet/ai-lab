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

## Cas W0250

**Texte**

Le 5 juin 2026, un vendeur d'une jardinerie vient chez Alfred et lui vend, à son domicile, une chaise de jardin. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 13 juin 2026. Le 16 juin 2026, Alfred écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 5 juin 2026.
- Le consommateur a reçu la livraison le 13 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0251

**Texte**

Le 26 juin 2026, un conseiller d'un éditeur de logiciels vient chez Odile et lui vend, à son domicile, un logiciel en téléchargement. Le contrat est payant. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Odile n'a encore ni téléchargé ni utilisé le logiciel. Le 30 juin 2026, elle écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en téléchargement.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 26 juin 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0252

**Texte**

Le 29 juillet 2026, Jean-Marc achète du vin en primeur sur le site internet d'une maison de négoce. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché du vin, que la maison ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 30 juillet 2026, Jean-Marc écrit à la maison de négoce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin acheté en primeur.
- Comment le contrat a été conclu : commande en ligne, le 29 juillet 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0253

**Texte**

Le 10 mai 2026, Benoît commande un logiciel en boîte sur le site internet d'une boutique informatique. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le logiciel est livré sous scellé le 15 mai 2026 et, après la livraison, Benoît ouvre l'emballage scellé. Le 25 mai 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en boîte scellée.
- Comment le contrat a été conclu : commande en ligne, le 10 mai 2026.
- Le consommateur a reçu la livraison le 15 mai 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0254

**Texte**

Le 19 juillet 2026, un représentant d'un éditeur de presse vient chez Yolande et lui vend, à son domicile, un numéro d'un magazine de jardinage, sans abonnement. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le magazine lui est livré le 20 juillet 2026. Le 22 juillet 2026, Yolande écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un numéro d'un magazine.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 19 juillet 2026.
- Le consommateur a reçu la livraison le 20 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0255

**Texte**

Le 10 juillet 2026, Alexandre commande une chaise de jardin sur le site internet d'une jardinerie. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 16 juillet 2026. Le 31 juillet 2026, Alexandre écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 10 juillet 2026.
- Le consommateur a reçu la livraison le 16 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0256

**Texte**

Le 11 avril 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Augustin y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Augustin reçoit le tableau le 16 avril 2026. Le 23 avril 2026, il écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 11 avril 2026.
- Le consommateur a reçu la livraison le 16 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0257

**Texte**

Le 6 juillet 2026, Clotilde souscrit en ligne, sur le site du gestionnaire du réseau de chaleur de sa ville, un abonnement au chauffage urbain. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 11 juillet 2026, Clotilde écrit au gestionnaire pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement au chauffage urbain.
- Comment le contrat a été conclu : commande en ligne, le 6 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0258

**Texte**

Le 12 mai 2026, Nolwenn commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 15 mai 2026. Le 26 mai 2026, Nolwenn écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 12 mai 2026.
- Le consommateur a reçu la livraison le 15 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0259

**Texte**

Le 30 mars 2026, Bertille commande deux meubles sur le site internet d'un magasin d'ameublement, dans une même commande livrée en plusieurs fois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier meuble lui est livré le 4 avril 2026 ; le second, dernière livraison de la commande, arrive le 7 avril 2026. Le 9 avril 2026, Bertille écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux meubles d'une même commande, livrés séparément.
- Comment le contrat a été conclu : commande en ligne, le 30 mars 2026.
- Le consommateur a reçu la livraison le 4 avril 2026, puis le 7 avril 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0260

**Texte**

Le 10 janvier 2026, Ruben reçoit l'appel d'une vendeuse d'une boutique de randonnée, qui lui propose un sac à dos ; il l'achète au téléphone, pendant cet appel. Avant qu'il ne donne son accord, la vendeuse lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 11 janvier 2026. Le 27 janvier 2026, Ruben écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 10 janvier 2026.
- Le consommateur a reçu la livraison le 11 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0261

**Texte**

Le 13 octobre 2026, Jacqueline souscrit en ligne, sur le site d'une entreprise d'espaces verts, un contrat d'entretien de son jardin. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, elle demande expressément que les travaux commencent tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'elle perdra alors la possibilité de renoncer au contrat. L'entretien est entièrement réalisé le 14 octobre 2026. Le 19 octobre 2026, Jacqueline écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : commande en ligne, le 13 octobre 2026.
- Le service a été entièrement exécuté le 14 octobre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0262

**Texte**

Le 23 juin 2026, un conseiller d'une librairie en ligne vient chez Maurice et lui vend, à son domicile, un livre numérique. Le contrat est payant. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Maurice demande expressément à pouvoir lire le livre tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. La librairie lui envoie une confirmation écrite de cet accord. Maurice commence à télécharger le livre le 27 juin 2026. Le 1er juillet 2026, il écrit à la librairie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un livre numérique.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 23 juin 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 27 juin 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0263

**Texte**

Le 22 octobre 2026, Gaëlle souscrit sur le site internet d'une animalerie un abonnement de croquettes pour chat livrées chaque mois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit une première livraison le 24 octobre 2026, puis une deuxième le 23 novembre 2026, et les livraisons continuent chaque mois. Le 30 décembre 2026, Gaëlle écrit à l'animalerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des croquettes pour chat livrées chaque mois.
- Comment le contrat a été conclu : commande en ligne, le 22 octobre 2026.
- Le consommateur a reçu la livraison le 24 octobre 2026, puis le 23 novembre 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0264

**Texte**

Le 6 novembre 2026, Cyprien commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 11 novembre 2026. Le 23 novembre 2026, Cyprien écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 6 novembre 2026.
- Le consommateur a reçu la livraison le 11 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0265

**Texte**

Le 31 mars 2026, Mia commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 2 avril 2026. Le 14 avril 2026, Mia écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 31 mars 2026.
- Le consommateur a reçu la livraison le 2 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0266

**Texte**

Le 31 mars 2026, Fernand reçoit l'appel d'un vendeur d'une jardinerie, qui l'invite à venir voir une chaise de jardin. À la suite de cet appel, il se rend à la jardinerie et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 5 avril 2026. Le 20 avril 2026, Fernand écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 31 mars 2026.
- Le consommateur a reçu la livraison le 5 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0267

**Texte**

Le 30 août 2026, Lucile visite un salon de l'auto, où le conseiller d'une agence de location de voitures l'aborde à son stand. Juste après, le même jour, elle réserve en ligne, sur le site de l'agence, une voiture pour un week-end. Le contrat est payant. La location doit commencer le 1er octobre 2026, date fixée à la réservation. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 10 septembre 2026, Lucile écrit à l'agence pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une location de voiture pour un week-end.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 30 août 2026.
- Le service doit être fourni le 1er octobre 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0268

**Texte**

Le 21 avril 2026, Gustave se rend de lui-même à l'agence d'un fournisseur de combustibles, sans avoir été abordé ni appelé par personne, et y commande des granulés de bois. Avant qu'il ne signe, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les granulés sont livrés le 24 avril 2026 et versés dans son silo, où ils se mélangent au stock déjà présent, sans pouvoir en être séparés. Le 26 avril 2026, Gustave écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des granulés de bois versés dans le silo.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 21 avril 2026.
- Le consommateur a reçu la livraison le 24 avril 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0269

**Texte**

Le 22 janvier 2026, Manon commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 27 janvier 2026. Le 13 février 2026, Manon écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 22 janvier 2026.
- Le consommateur a reçu la livraison le 27 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0270

**Texte**

Le 6 mars 2026, Elliot commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 12 mars 2026. Le 13 mars 2026, Elliot écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 6 mars 2026.
- Le consommateur a reçu la livraison le 12 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0271

**Texte**

Le 13 octobre 2026, Hippolyte commande un lingot d'argent sur le site internet d'un négociant en métaux précieux. Son prix suit le cours du marché de l'argent métal, un marché financier que le négociant ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le lingot lui est livré le 21 octobre 2026. Le 23 octobre 2026, Hippolyte écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un lingot d'argent au cours du marché.
- Comment le contrat a été conclu : commande en ligne, le 13 octobre 2026.
- Le consommateur a reçu la livraison le 21 octobre 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0272

**Texte**

Le 3 avril 2026, Gabrielle participe à une excursion en car organisée par un fabricant de meubles pour présenter ses produits. Pendant la sortie, elle lui achète deux meubles, dans une même commande livrée en plusieurs fois. Avant qu'elle ne signe, le fabricant lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier meuble lui est livré le 8 avril 2026 ; le second, dernière livraison de la commande, arrive le 13 avril 2026. Le 3 juin 2026, Gabrielle écrit au fabricant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux meubles d'une même commande, livrés séparément.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 3 avril 2026.
- Le consommateur a reçu la livraison le 8 avril 2026, puis le 13 avril 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0273

**Texte**

Le 6 décembre 2026, Nina commande sur le site internet d'un atelier d'impression un t-shirt imprimé avec une photo qu'elle envoie elle-même. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le t-shirt lui est livré le 15 décembre 2026. Le 17 décembre 2026, Nina écrit à l'atelier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un t-shirt imprimé avec la photo du client.
- Comment le contrat a été conclu : commande en ligne, le 6 décembre 2026.
- Le consommateur a reçu la livraison le 15 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0274

**Texte**

Le 25 février 2026, Jules commande un panier de fruits frais sur le site internet d'un primeur. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le panier lui est livré le 6 mars 2026. Le 13 mars 2026, Jules écrit au primeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un panier de fruits frais.
- Comment le contrat a été conclu : commande en ligne, le 25 février 2026.
- Le consommateur a reçu la livraison le 6 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0275

**Texte**

Le 18 février 2026, un vendeur d'un magasin d'informatique vient chez Lucienne et lui vend, à son domicile, un ordinateur et son écran, livrés en deux colis. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit le premier colis le 23 février 2026, puis le second, dernière livraison de la commande, le 27 février 2026. Le 13 avril 2026, Lucienne écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un ordinateur et son écran, livrés en deux colis.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 18 février 2026.
- Le consommateur a reçu la livraison le 23 février 2026, puis le 27 février 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0276

**Texte**

Le 29 novembre 2026, Valère commande une chaise de jardin sur le site internet d'une jardinerie. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 8 décembre 2026. Le 25 décembre 2026, Valère écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 29 novembre 2026.
- Le consommateur a reçu la livraison le 8 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0277

**Texte**

Le 21 avril 2026, Iris marche dans une rue commerçante quand une vendeuse d'une boutique de produits d'hygiène l'aborde et lui présente une brosse à dents électrique. Juste après, elle la suit dans la boutique et y signe l'achat. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Iris la reçoit le 30 avril 2026 et, après la livraison, ouvre l'emballage scellé. Le 5 mai 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 21 avril 2026.
- Le consommateur a reçu la livraison le 30 avril 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0278

**Texte**

Le 11 avril 2026, Mathias commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 16 avril 2026. Le 2 mai 2026, Mathias écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 11 avril 2026.
- Le consommateur a reçu la livraison le 16 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 2 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0279

**Texte**

Le 20 février 2026, Laurine entre de sa propre initiative dans une boutique de randonnée, sans avoir été abordée ni appelée par personne, et y achète un sac à dos. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 1er mars 2026. Le 4 mars 2026, Laurine écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 20 février 2026.
- Le consommateur a reçu la livraison le 1er mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0280

**Texte**

Le 1er mai 2026, Joris visite un salon du voyage, où le vendeur d'une boutique de randonnée l'aborde à son stand et lui présente un sac à dos. Juste après, le même jour, il commande le sac en ligne, sur le site de la boutique. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Rien ne lui est encore livré quand, le 2 mai 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 1er mai 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 2 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0281

**Texte**

Le 3 août 2026, une conseillère d'une entreprise de ménage vient chez Raphaëlle, qui signe à son domicile un contrat de ménage. Le contrat est payant. Avant la signature, la conseillère lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Raphaëlle demande expressément que le ménage commence tout de suite, sans attendre quatorze jours ; en revanche, elle ne reconnaît pas qu'elle perdrait alors la possibilité de renoncer au contrat. Le ménage prévu est entièrement réalisé le 5 août 2026. Le 9 août 2026, Raphaëlle écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de ménage à domicile.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 3 août 2026.
- Le service a été entièrement exécuté le 5 août 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il n'a pas reconnu qu'il perdrait la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0282

**Texte**

Le 8 août 2026, Bruno entre de lui-même dans un magasin d'électroménager, sans avoir été abordé ni appelé par personne, et y achète un aspirateur. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 14 août 2026. Le 17 août 2026, Bruno écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 8 août 2026.
- Le consommateur a reçu la livraison le 14 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0283

**Texte**

Le 14 octobre 2026, un vendeur d'un magasin d'articles de cuisine vient chez Paule et lui vend, à son domicile, une poêle. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle doit lui être livrée plus tard. Le 18 octobre 2026, alors que rien ne lui a encore été livré, Paule écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 14 octobre 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0284

**Texte**

Le 28 octobre 2026, un vendeur d'un magasin de luminaires vient chez Antonin et lui vend, à son domicile, une lampe de bureau. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat. La lampe lui est livrée le 7 novembre 2026. Antonin ne reçoit ces informations que plus tard, le 3 mai 2027, par un courrier du magasin. Le 9 mai 2027, il écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 28 octobre 2026.
- Le consommateur a reçu la livraison le 7 novembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 3 mai 2027.
- Le consommateur écrit au professionnel le 9 mai 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0285

**Texte**

Le 2 novembre 2026, Lina marche dans une rue commerçante quand un vendeur d'une boutique de randonnée l'aborde et lui présente un sac à dos. Juste après, elle le suit dans la boutique et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 3 novembre 2026. Le 17 novembre 2026, Lina écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 2 novembre 2026.
- Le consommateur a reçu la livraison le 3 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0286

**Texte**

Le 19 août 2026, René reçoit l'appel d'un fournisseur de fioul, qui l'invite à passer à son agence. À la suite de cet appel, il s'y rend et y commande le jour même du fioul domestique. Avant la signature, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 28 août 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 7 septembre 2026, René écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 19 août 2026.
- Le consommateur a reçu la livraison le 28 août 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 7 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0287

**Texte**

Le 9 janvier 2026, Margaux entre de sa propre initiative dans une boutique de randonnée, sans avoir été abordée ni appelée par personne, et y achète un sac à dos. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 12 janvier 2026. Le 13 janvier 2026, Margaux écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 9 janvier 2026.
- Le consommateur a reçu la livraison le 12 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0288

**Texte**

Le 22 octobre 2026, Esteban commande un sac à dos sur le site internet d'une boutique de randonnée. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 26 octobre 2026. Le 12 novembre 2026, Esteban écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commande en ligne, le 22 octobre 2026.
- Le consommateur a reçu la livraison le 26 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0289

**Texte**

Le 1er avril 2026, Paulin participe à une excursion en car organisée par un éditeur de jeux pour présenter ses nouveautés. Pendant la sortie, il lui achète un jeu vidéo dématérialisé. Le contrat est payant. Avant qu'il ne signe, l'éditeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Paulin n'a encore ni téléchargé ni lancé le jeu. Le 2 avril 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 1er avril 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 2 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0290

**Texte**

Le 4 novembre 2026, Eva marche dans une rue commerçante quand un vendeur d'un magasin d'électroménager l'aborde et lui présente un aspirateur. Juste après, elle le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 13 novembre 2026. Le 24 novembre 2026, Eva écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 4 novembre 2026.
- Le consommateur a reçu la livraison le 13 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0291

**Texte**

Le 9 novembre 2026, Charline commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 14 novembre 2026. Le 30 novembre 2026, Charline écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 9 novembre 2026.
- Le consommateur a reçu la livraison le 14 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0292

**Texte**

Le 9 juillet 2026, Henriette achète du vin en primeur sur le site internet d'une maison de négoce. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché du vin, que la maison ne contrôle pas. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 13 juillet 2026, Henriette écrit à la maison de négoce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin acheté en primeur.
- Comment le contrat a été conclu : commande en ligne, le 9 juillet 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0293

**Texte**

Le 15 juillet 2026, Alain participe à une excursion en car organisée par un vendeur de luminaires pour présenter ses produits. Pendant la sortie, il lui achète une lampe de bureau. Avant qu'il ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 23 juillet 2026. Le 4 août 2026, Alain écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 15 juillet 2026.
- Le consommateur a reçu la livraison le 23 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0294

**Texte**

Le 25 septembre 2026, Constance commande une brosse à dents électrique sur le site internet d'une boutique de produits d'hygiène. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Constance la reçoit le 28 septembre 2026 et, après la livraison, ouvre l'emballage scellé. Le 9 novembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : commande en ligne, le 25 septembre 2026.
- Le consommateur a reçu la livraison le 28 septembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0295

**Texte**

Le 15 octobre 2026, Noa visite un salon du voyage, où le vendeur d'une boutique de randonnée l'aborde à son stand et lui présente un sac à dos. Juste après, le même jour, il commande le sac en ligne, sur le site de la boutique. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 16 octobre 2026. Le 18 octobre 2026, Noa écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 15 octobre 2026.
- Le consommateur a reçu la livraison le 16 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0296

**Texte**

Le 1er mars 2026, Léonie commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 11 mars 2026. Le 26 mars 2026, Léonie écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 1er mars 2026.
- Le consommateur a reçu la livraison le 11 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0297

**Texte**

Le 28 juin 2026, Pascal reçoit l'appel d'un vendeur d'un magasin d'électroménager, qui l'invite à venir voir un aspirateur. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 3 juillet 2026. Le 17 juillet 2026, Pascal écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 28 juin 2026.
- Le consommateur a reçu la livraison le 3 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0298

**Texte**

Le 19 juillet 2026, Agnès marche dans une rue commerçante quand une vendeuse d'un magasin de literie l'aborde et lui présente une couette. Juste après, elle la suit dans le magasin et y signe l'achat. La vendeuse ne lui donne aucune information sur la possibilité de renoncer au contrat, et Agnès n'en recevra jamais par la suite. La couette lui est livrée le 20 juillet 2026. Le 21 septembre 2027, Agnès écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 19 juillet 2026.
- Le consommateur a reçu la livraison le 20 juillet 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 21 septembre 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0299

**Texte**

Le 11 juin 2026, Dylan commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 13 juin 2026. Le 30 juin 2026, Dylan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 11 juin 2026.
- Le consommateur a reçu la livraison le 13 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
