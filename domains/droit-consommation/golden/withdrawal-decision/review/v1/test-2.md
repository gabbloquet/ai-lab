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

## Cas W0050

**Texte**

Le 23 novembre 2026, un représentant d'un éditeur de presse vient chez Odette et lui vend, à son domicile, un abonnement d'un an à un magazine de jardinage. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Odette reçoit le premier numéro le 24 novembre 2026, et les numéros suivants doivent arriver chaque mois. Le 28 novembre 2026, elle écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement d'un an à un magazine.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 23 novembre 2026.
- Le consommateur a reçu la livraison le 24 novembre 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0051

**Texte**

Le 23 septembre 2026, un vendeur d'un primeur passe chez Lucien et lui vend, à son domicile, un panier de fruits frais. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le panier lui est livré le 3 octobre 2026. Le 15 octobre 2026, Lucien écrit au primeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un panier de fruits frais.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 23 septembre 2026.
- Le consommateur a reçu la livraison le 3 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0052

**Texte**

Le 21 mai 2026, Thomas commande un casque audio sur le site internet d'un magasin de matériel audio. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 29 mai 2026. Le 13 juin 2026, Thomas écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : commande en ligne, le 21 mai 2026.
- Le consommateur a reçu la livraison le 29 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0053

**Texte**

Le 10 décembre 2026, Kylian commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 20 décembre 2026. Le 24 décembre 2026, Kylian écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 10 décembre 2026.
- Le consommateur a reçu la livraison le 20 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0054

**Texte**

Le 22 octobre 2026, Mireille participe à une excursion en car organisée par un vendeur de produits d'hygiène pour présenter ses articles. Pendant la sortie, elle lui achète une brosse à dents électrique. Avant qu'elle ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Mireille la reçoit le 29 octobre 2026 et, après la livraison, ouvre l'emballage scellé. Le 8 novembre 2026, elle écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 22 octobre 2026.
- Le consommateur a reçu la livraison le 29 octobre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0055

**Texte**

Le 22 octobre 2026, Grégoire achète en ligne, sur le site d'un éditeur, un logiciel en téléchargement. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Grégoire n'a encore ni téléchargé ni utilisé le logiciel. Le 1er décembre 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en téléchargement.
- Comment le contrat a été conclu : commande en ligne, le 22 octobre 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0056

**Texte**

Le 19 avril 2026, Carole entre de sa propre initiative dans un magasin de literie, sans avoir été abordée ni appelée par personne, et y achète une couette. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 21 avril 2026. Le 25 avril 2026, Carole écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 19 avril 2026.
- Le consommateur a reçu la livraison le 21 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0057

**Texte**

Le 23 août 2026, Marc commande du fioul domestique sur le site internet d'un fournisseur de combustibles. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 30 août 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 3 septembre 2026, Marc écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : commande en ligne, le 23 août 2026.
- Le consommateur a reçu la livraison le 30 août 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0058

**Texte**

Le 17 juillet 2026, Sofiane marche dans une rue commerçante quand un vendeur d'un magasin de matériel audio l'aborde et lui présente un casque audio. Juste après, il le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 22 juillet 2026. Le 25 juillet 2026, Sofiane écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 17 juillet 2026.
- Le consommateur a reçu la livraison le 22 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0059

**Texte**

Le 26 juillet 2026, Henri marche dans une rue commerçante quand le représentant d'une maison de négoce l'aborde et lui présente une vente de vin en primeur. Juste après, il le suit dans la boutique et y signe l'achat. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché du vin, que la maison ne contrôle pas. Avant la signature, le représentant lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 5 août 2026, Henri écrit à la maison de négoce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin acheté en primeur.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 26 juillet 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0060

**Texte**

Le 21 avril 2026, Lina reçoit l'appel d'une vendeuse d'une boutique de randonnée, qui l'invite à venir voir un sac à dos. À la suite de cet appel, elle se rend à la boutique et y signe l'achat le jour même. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 25 avril 2026. Le 14 mai 2026, Lina écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 21 avril 2026.
- Le consommateur a reçu la livraison le 25 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0061

**Texte**

Le 7 octobre 2026, Florence commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 17 octobre 2026. Le 19 octobre 2026, Florence écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 7 octobre 2026.
- Le consommateur a reçu la livraison le 17 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0062

**Texte**

Le 26 février 2026, Nolan commande un jeu vidéo vendu sous blister sur le site internet d'une boutique de jeux. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le jeu est livré sous scellé le 8 mars 2026 et, après la livraison, Nolan ouvre l'emballage scellé. Le 16 mars 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo sous blister.
- Comment le contrat a été conclu : commande en ligne, le 26 février 2026.
- Le consommateur a reçu la livraison le 8 mars 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0063

**Texte**

Le 10 juin 2026, Brigitte commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 17 juin 2026. Le 22 juin 2026, Brigitte écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 10 juin 2026.
- Le consommateur a reçu la livraison le 17 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0064

**Texte**

Le 28 septembre 2026, Morgane souscrit sur le site internet d'une animalerie un abonnement de croquettes pour chat livrées chaque mois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit la première livraison le 2 octobre 2026, et les suivantes doivent arriver chaque mois. Le 8 octobre 2026, Morgane écrit à l'animalerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des croquettes pour chat livrées chaque mois.
- Comment le contrat a été conclu : commande en ligne, le 28 septembre 2026.
- Le consommateur a reçu la livraison le 2 octobre 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0065

**Texte**

Le 24 mars 2026, Daniel reçoit l'appel d'un vendeur d'un magasin de bricolage, qui l'invite à venir voir une perceuse. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat, et Daniel n'en recevra jamais par la suite. La perceuse lui est livrée le 1er avril 2026. Le 30 mai 2027, Daniel écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 24 mars 2026.
- Le consommateur a reçu la livraison le 1er avril 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 30 mai 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0066

**Texte**

Le 13 février 2026, Amélie commande du café en grains sur le site internet d'un torréfacteur. Le prix de ce café suit les cours du marché du café, que le torréfacteur ne contrôle pas. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le café lui est livré le 15 février 2026. Le 22 février 2026, Amélie écrit au torréfacteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du café en grains au prix lié au marché du café.
- Comment le contrat a été conclu : commande en ligne, le 13 février 2026.
- Le consommateur a reçu la livraison le 15 février 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0067

**Texte**

Le 1er février 2026, Thierry souscrit en ligne, sur le site d'une entreprise d'espaces verts, un contrat d'entretien de son jardin. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, il demande expressément que les travaux commencent tout de suite, sans attendre quatorze jours ; en revanche, il ne reconnaît pas qu'il perdrait alors la possibilité de renoncer au contrat. L'entretien est entièrement réalisé le 6 février 2026. Le 11 février 2026, Thierry écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : commande en ligne, le 1er février 2026.
- Le service a été entièrement exécuté le 6 février 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il n'a pas reconnu qu'il perdrait la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0068

**Texte**

Le 23 mai 2026, Germaine marche dans une rue commerçante quand un vendeur d'une maison de presse l'aborde et lui présente un quotidien régional. Juste après, elle le suit dans la boutique et y signe l'achat d'un numéro de ce quotidien, sans abonnement, à se faire livrer. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le journal lui est livré le 1er juin 2026. Le 10 juin 2026, Germaine écrit à la maison de presse pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un quotidien acheté au numéro.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 23 mai 2026.
- Le consommateur a reçu la livraison le 1er juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0069

**Texte**

Le 22 mai 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Marcel y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Marcel reçoit le tableau le 30 mai 2026. Le 6 juin 2026, il écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 22 mai 2026.
- Le consommateur a reçu la livraison le 30 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 6 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0070

**Texte**

Le 6 janvier 2026, Pierre souscrit en ligne, sur le site d'une entreprise d'espaces verts, un contrat d'entretien de son jardin. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, il demande expressément que les travaux commencent tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. L'entretien est entièrement réalisé le 8 janvier 2026. Le 12 janvier 2026, Pierre écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : commande en ligne, le 6 janvier 2026.
- Le service a été entièrement exécuté le 8 janvier 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0071

**Texte**

Le 27 mars 2026, Ophélie commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 4 avril 2026. Le 21 avril 2026, Ophélie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 27 mars 2026.
- Le consommateur a reçu la livraison le 4 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0072

**Texte**

Le 2 mai 2026, un conseiller d'une librairie en ligne vient chez Simone et lui vend, à son domicile, un livre numérique. Le contrat est payant. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Simone demande expressément à pouvoir lire le livre tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'elle perdra alors la possibilité de renoncer au contrat. La librairie lui envoie une confirmation écrite de cet accord. Simone commence à télécharger le livre le 2 mai 2026. Le 8 mai 2026, elle écrit à la librairie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un livre numérique.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 2 mai 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 2 mai 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0073

**Texte**

Le 18 mars 2026, Arnaud commande une lampe de bureau sur le site internet d'un magasin de luminaires. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Arnaud n'en recevra jamais par la suite. La lampe lui est livrée le 22 mars 2026. Le 19 avril 2027, Arnaud écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 18 mars 2026.
- Le consommateur a reçu la livraison le 22 mars 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 19 avril 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0074

**Texte**

Le 5 octobre 2026, Élise marche dans une rue commerçante quand une vendeuse d'un magasin de literie l'aborde et lui présente une couette. Juste après, elle la suit dans le magasin et y signe l'achat. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette doit lui être livrée plus tard. Le 7 octobre 2026, alors que rien ne lui a encore été livré, Élise écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 5 octobre 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 7 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0075

**Texte**

Le 14 avril 2026, Damien entre de lui-même dans un magasin de luminaires, sans avoir été abordé ni appelé par personne, et y achète une lampe de bureau. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 22 avril 2026. Le 27 avril 2026, Damien écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 14 avril 2026.
- Le consommateur a reçu la livraison le 22 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0076

**Texte**

Le 10 juillet 2026, Annette participe à une excursion en car organisée par un fournisseur d'énergie pour présenter ses offres. Pendant la sortie, elle souscrit auprès de lui un contrat de fourniture de gaz naturel pour sa maison. Avant qu'elle ne signe, le fournisseur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 19 septembre 2026, Annette écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de gaz naturel.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 10 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0077

**Texte**

Le 19 mai 2026, Rémi entre de sa propre initiative dans une boutique de décoration, sans avoir été abordé ni appelé par personne, et y achète un tapis de salon. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 20 mai 2026. Le 27 mai 2026, Rémi écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 19 mai 2026.
- Le consommateur a reçu la livraison le 20 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0078

**Texte**

Le 3 août 2026, Laurent reçoit l'appel d'un vendeur d'un magasin de bricolage, qui l'invite à venir voir une perceuse. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 11 août 2026. Le 25 août 2026, Laurent écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 3 août 2026.
- Le consommateur a reçu la livraison le 11 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0079

**Texte**

Le 16 juillet 2026, Juliette entre de sa propre initiative dans une jardinerie, sans avoir été abordée ni appelée par personne, et y achète une chaise de jardin. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 22 juillet 2026. Le 30 juillet 2026, Juliette écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 16 juillet 2026.
- Le consommateur a reçu la livraison le 22 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0080

**Texte**

Le 22 août 2026, une vendeuse d'une maroquinerie vient chez Ginette et lui vend, à son domicile, un sac à dos. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 31 août 2026. Le 15 septembre 2026, Ginette écrit à la maroquinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 22 août 2026.
- Le consommateur a reçu la livraison le 31 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0081

**Texte**

Le 12 février 2026, Xavier entre de lui-même dans un magasin d'articles de cuisine, sans avoir été abordé ni appelé par personne, et y achète une poêle. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 18 février 2026. Le 25 février 2026, Xavier écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 12 février 2026.
- Le consommateur a reçu la livraison le 18 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0082

**Texte**

Le 24 février 2026, Kevin marche dans une rue commerçante quand un vendeur d'une boutique informatique l'aborde et lui présente un logiciel en téléchargement. Juste après, il le suit dans la boutique et y signe l'achat. Le contrat est payant. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Kevin demande expressément à pouvoir utiliser le logiciel tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. La boutique ne lui envoie ensuite aucune confirmation de cet accord. Kevin commence à télécharger le logiciel le 24 février 2026. Le 9 mars 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en téléchargement.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 24 février 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 24 février 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel ne lui a envoyé aucune confirmation de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0083

**Texte**

Le 31 mai 2026, Mélanie commande deux meubles sur le site internet d'un magasin d'ameublement, dans une même commande livrée en plusieurs fois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier meuble lui est livré le 2 juin 2026 ; le second, dernière livraison de la commande, arrive le 9 juin 2026. Le 18 juin 2026, Mélanie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux meubles d'une même commande, livrés séparément.
- Comment le contrat a été conclu : commande en ligne, le 31 mai 2026.
- Le consommateur a reçu la livraison le 2 juin 2026, puis le 9 juin 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0084

**Texte**

Le 25 septembre 2026, Bastien commande une lampe de bureau sur le site internet d'un magasin de luminaires. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 27 septembre 2026. Le 30 septembre 2026, Bastien écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 25 septembre 2026.
- Le consommateur a reçu la livraison le 27 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0085

**Texte**

Le 15 septembre 2026, Coralie souscrit en ligne, sur le site d'un fournisseur d'énergie, un contrat d'électricité pour son appartement. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 18 septembre 2026, Coralie écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'électricité.
- Comment le contrat a été conclu : commande en ligne, le 15 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0086

**Texte**

Le 7 janvier 2026, Gérard souscrit en ligne, sur le site d'une entreprise d'espaces verts, un contrat d'entretien de son jardin. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 5 mars 2026, Gérard écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : commande en ligne, le 7 janvier 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0087

**Texte**

Le 15 décembre 2026, une professeure de yoga vient chez Laetitia et lui vend, à son domicile, un carnet de dix cours de yoga, sans date fixée. Le contrat est payant. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 25 décembre 2026, Laetitia écrit à la professeure pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un carnet de dix cours de yoga, sans date fixée.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 15 décembre 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0088

**Texte**

Le 16 août 2026, Ilan marche dans une rue commerçante quand un vendeur d'une boutique de randonnée l'aborde et lui présente un sac à dos. Juste après, il le suit dans la boutique et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 24 août 2026. Le 7 septembre 2026, Ilan écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 16 août 2026.
- Le consommateur a reçu la livraison le 24 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 7 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0089

**Texte**

Le 19 janvier 2026, Fabienne commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 25 janvier 2026. Le 15 mars 2026, Fabienne écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 19 janvier 2026.
- Le consommateur a reçu la livraison le 25 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0090

**Texte**

Le 24 avril 2026, Loïc commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 25 avril 2026. Le 8 mai 2026, Loïc écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 24 avril 2026.
- Le consommateur a reçu la livraison le 25 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0091

**Texte**

Le 29 mai 2026, Valentin commande en ligne, sur le site d'un traiteur, un repas pour une réception. Le contrat est payant. Le repas doit être servi le 25 juin 2026, date fixée à la réservation. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 4 juin 2026, Valentin écrit au traiteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un repas traiteur pour une réception.
- Comment le contrat a été conclu : commande en ligne, le 29 mai 2026.
- Le service doit être fourni le 25 juin 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0092

**Texte**

Le 18 septembre 2026, Hélène commande une brosse à dents électrique sur le site internet d'une boutique de produits d'hygiène. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Hélène la reçoit le 25 septembre 2026 et la laisse dans sa boîte : l'emballage scellé n'a pas été ouvert. Le 27 septembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée, restée fermée.
- Comment le contrat a été conclu : commande en ligne, le 18 septembre 2026.
- Le consommateur a reçu la livraison le 25 septembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0093

**Texte**

Le 7 avril 2026, Jean commande du fioul domestique sur le site internet d'un fournisseur de combustibles. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 13 avril 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 22 juin 2026, Jean écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : commande en ligne, le 7 avril 2026.
- Le consommateur a reçu la livraison le 13 avril 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0094

**Texte**

Le 31 juillet 2026, Cyril commande une chaise de jardin sur le site internet d'une jardinerie. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 10 août 2026. Le 23 août 2026, Cyril écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 31 juillet 2026.
- Le consommateur a reçu la livraison le 10 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0095

**Texte**

Le 6 août 2026, Capucine entre de sa propre initiative dans une boutique de produits d'hygiène, sans avoir été abordée ni appelée par personne, et y achète une brosse à dents électrique. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Capucine la reçoit le 11 août 2026 et, après la livraison, ouvre l'emballage scellé. Le 17 août 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 6 août 2026.
- Le consommateur a reçu la livraison le 11 août 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0096

**Texte**

Le 23 juillet 2026, Antoine souscrit sur le site internet d'un torréfacteur un abonnement de capsules de café livrées chaque mois. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Il reçoit la première livraison le 25 juillet 2026, et les suivantes doivent arriver chaque mois. Le 4 août 2026, Antoine écrit au torréfacteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des capsules de café livrées chaque mois.
- Comment le contrat a été conclu : commande en ligne, le 23 juillet 2026.
- Le consommateur a reçu la livraison le 25 juillet 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0097

**Texte**

Le 6 août 2026, Édouard marche dans une rue commerçante quand le représentant d'un négociant en métaux précieux l'aborde et lui présente des pièces d'or. Juste après, il le suit dans l'agence et y signe l'achat. Le prix de ces pièces suit le cours de la bourse, un marché financier que le négociant ne contrôle pas. Avant la signature, le représentant lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les pièces lui sont livrées le 10 août 2026. Le 14 août 2026, Édouard écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des pièces d'or au cours de la bourse.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 6 août 2026.
- Le consommateur a reçu la livraison le 10 août 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0098

**Texte**

Le 9 février 2026, Madeleine reçoit l'appel d'un vendeur d'une boutique de décoration, qui l'invite à venir voir un tapis de salon. À la suite de cet appel, elle se rend à la boutique et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 13 février 2026. Le 25 février 2026, Madeleine écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 9 février 2026.
- Le consommateur a reçu la livraison le 13 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0099

**Texte**

Le 4 septembre 2026, Margaux souscrit sur le site internet d'un torréfacteur un abonnement de capsules de café livrées chaque mois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit la première livraison le 6 septembre 2026, et les suivantes doivent arriver chaque mois. Le 26 septembre 2026, Margaux écrit au torréfacteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des capsules de café livrées chaque mois.
- Comment le contrat a été conclu : commande en ligne, le 4 septembre 2026.
- Le consommateur a reçu la livraison le 6 septembre 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
