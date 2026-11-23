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

Le 4 mai 2026, Lina reçoit l'appel d'un vendeur d'une boutique de randonnée, qui lui propose un sac à dos. Elle l'achète au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 13 mai 2026. Le 27 mai 2026, Lina écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 4 mai 2026.
- Le consommateur a reçu la livraison le 13 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0051

**Texte**

Le 15 juillet 2026, Monique participe à une excursion en car organisée par un torréfacteur pour présenter ses produits. Pendant la sortie, elle lui achète du café en grains. Le prix de ce café suit les cours du marché du café, que le torréfacteur ne contrôle pas. Avant qu'elle ne signe, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Monique reçoit le café le 21 juillet 2026. Le 29 juillet 2026, elle écrit au torréfacteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du café en grains au prix lié au marché du café.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 15 juillet 2026.
- Le consommateur a reçu la livraison le 21 juillet 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0052

**Texte**

Le 4 septembre 2026, Gilles se rend de lui-même à l'agence d'un fournisseur de fioul, sans avoir été sollicité ni appelé par personne, et y commande du fioul domestique. Avant qu'il ne signe, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 14 septembre 2026 et versé dans la cuve de Gilles, où il se mélange au reste du fioul, sans pouvoir en être séparé. Le 19 septembre 2026, Gilles écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 4 septembre 2026.
- Le consommateur a reçu la livraison le 14 septembre 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0053

**Texte**

Le 24 mars 2026, un vendeur d'un primeur passe chez Odile et lui vend, à son domicile, un panier de fruits frais. Avant qu'elle ne signe, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le panier lui est livré le 1er avril 2026. Le 20 avril 2026, Odile écrit au primeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un panier de fruits frais.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 24 mars 2026.
- Le consommateur a reçu la livraison le 1er avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0054

**Texte**

Le 29 septembre 2026, Francis visite un salon de la numismatique, où le représentant d'un négociant en métaux précieux l'aborde à son stand et lui présente des pièces d'or. Juste après, le même jour, Francis commande ces pièces en ligne, sur le site du négociant. Leur prix suit le cours de la bourse, un marché financier que le négociant ne contrôle pas. Avant de valider, Francis reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les pièces lui sont livrées le 6 octobre 2026. Le 7 octobre 2026, il écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des pièces d'or au cours de la bourse.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 29 septembre 2026.
- Le consommateur a reçu la livraison le 6 octobre 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 7 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0055

**Texte**

Le 14 juillet 2026, Valérie commande sur le site internet d'un fabricant de meubles un canapé fabriqué aux dimensions qu'elle indique dans sa commande. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le canapé lui est livré le 23 juillet 2026. Le 28 juillet 2026, Valérie écrit au fabricant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un canapé fabriqué aux dimensions demandées.
- Comment le contrat a été conclu : commande en ligne, le 14 juillet 2026.
- Le consommateur a reçu la livraison le 23 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0056

**Texte**

Le 25 février 2026, Kevin marche dans une rue commerçante quand un vendeur d'un magasin d'électroménager l'aborde sur le trottoir et lui présente un aspirateur. Juste après, Kevin le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 26 février 2026. Le 15 mars 2026, Kevin écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 25 février 2026.
- Le consommateur a reçu la livraison le 26 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0057

**Texte**

Le 30 octobre 2026, Denise participe à une excursion en car organisée par un fleuriste pour présenter ses compositions. Pendant la sortie, elle lui achète un bouquet de fleurs coupées. Avant qu'elle ne signe, le fleuriste lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le bouquet lui est livré le 4 novembre 2026. Le 14 novembre 2026, Denise écrit au fleuriste pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bouquet de fleurs coupées.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 30 octobre 2026.
- Le consommateur a reçu la livraison le 4 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0058

**Texte**

Le 18 juillet 2026, Patrick reçoit l'appel d'un vendeur d'un magasin de bricolage, qui lui propose une perceuse ; il l'achète au téléphone, pendant cet appel. À ce moment-là, le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat. Patrick reçoit la perceuse le 27 juillet 2026. Ce n'est que le 31 janvier 2027 qu'il reçoit ces informations, par un courrier du magasin. Le 3 février 2027, Patrick écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 18 juillet 2026.
- Le consommateur a reçu la livraison le 27 juillet 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 31 janvier 2027.
- Le consommateur écrit au professionnel le 3 février 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0059

**Texte**

Le 27 février 2026, Aurélie entre de sa propre initiative dans un magasin de literie, sans avoir été abordée ni appelée par personne, et y achète une couette. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 1er mars 2026. Le 4 mars 2026, Aurélie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 27 février 2026.
- Le consommateur a reçu la livraison le 1er mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0060

**Texte**

Le 18 mai 2026, Sacha commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 23 mai 2026. Le 5 juin 2026, Sacha écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 18 mai 2026.
- Le consommateur a reçu la livraison le 23 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0061

**Texte**

Le 12 avril 2026, un jardinier d'une entreprise d'espaces verts vient chez Hélène, qui signe à son domicile un contrat d'entretien de son jardin. Le contrat est payant. Avant la signature, le jardinier lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Hélène demande expressément que les travaux commencent tout de suite, sans attendre quatorze jours ; en revanche, elle ne reconnaît pas qu'elle perdrait alors la possibilité de renoncer au contrat. L'entretien est entièrement réalisé le 14 avril 2026. Le 19 avril 2026, Hélène écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 12 avril 2026.
- Le service a été entièrement exécuté le 14 avril 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il n'a pas reconnu qu'il perdrait la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0062

**Texte**

Le 6 juillet 2026, Mélanie commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 9 juillet 2026. Le 24 juillet 2026, Mélanie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 6 juillet 2026.
- Le consommateur a reçu la livraison le 9 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0063

**Texte**

Le 23 novembre 2026, Zoé reçoit l'appel d'une vendeuse d'une boutique de maillots de bain, qui lui propose un nouveau modèle ; elle l'achète au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, la vendeuse lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le maillot est livré sous un emballage scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé. Zoé le reçoit le 24 novembre 2026 et, après la livraison, ouvre l'emballage scellé. Le 4 décembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un maillot de bain sous emballage scellé.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 23 novembre 2026.
- Le consommateur a reçu la livraison le 24 novembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0064

**Texte**

Le 6 juillet 2026, Bruno reçoit l'appel d'un vendeur d'un magasin de bricolage, qui l'invite à venir voir une perceuse. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Le vendeur ne lui donne alors aucune information sur la possibilité de renoncer au contrat. Bruno reçoit la perceuse le 15 juillet 2026. Il ne reçoit ces informations que plus tard, le 22 septembre 2026, par un courriel du magasin. Le 2 novembre 2026, Bruno écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 6 juillet 2026.
- Le consommateur a reçu la livraison le 15 juillet 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 22 septembre 2026.
- Le consommateur écrit au professionnel le 2 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0065

**Texte**

Le 19 janvier 2026, Michel commande du fioul domestique sur le site internet d'un fournisseur de combustibles. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 21 janvier 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 30 janvier 2026, Michel écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : commande en ligne, le 19 janvier 2026.
- Le consommateur a reçu la livraison le 21 janvier 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0066

**Texte**

Le 15 juillet 2026, Léon entre de lui-même dans un magasin d'articles de cuisine, sans avoir été abordé ni appelé par personne, et y achète une poêle. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 17 juillet 2026. Le 23 juillet 2026, Léon écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 15 juillet 2026.
- Le consommateur a reçu la livraison le 17 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0067

**Texte**

Le 24 mars 2026, Jeanne commande une chaise de jardin sur le site internet d'une jardinerie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 3 avril 2026. Le 17 avril 2026, Jeanne écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 24 mars 2026.
- Le consommateur a reçu la livraison le 3 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0068

**Texte**

Le 21 juin 2026, Alain achète du vin en primeur sur le site internet d'une maison de négoce. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché du vin, que la maison ne contrôle pas. Avant de valider, Alain reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 29 juin 2026, il écrit à la maison de négoce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin acheté en primeur.
- Comment le contrat a été conclu : commande en ligne, le 21 juin 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0069

**Texte**

Le 11 février 2026, Marcel participe à une excursion en car organisée par un vendeur de matériel informatique pour présenter ses produits. Pendant la sortie, il lui achète un logiciel en boîte. Avant qu'il ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le logiciel est livré sous scellé le 18 février 2026 et, après la livraison, Marcel ouvre l'emballage scellé. Le 23 février 2026, il écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en boîte scellée.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 11 février 2026.
- Le consommateur a reçu la livraison le 18 février 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0070

**Texte**

Le 17 septembre 2026, Samia souscrit en ligne, sur le site d'une entreprise de soutien scolaire, à des cours particuliers de mathématiques. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 13 octobre 2026, Samia écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des cours particuliers de mathématiques.
- Comment le contrat a été conclu : commande en ligne, le 17 septembre 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0071

**Texte**

Le 26 août 2026, Cédric visite un salon du livre, où le représentant d'un éditeur de presse l'aborde à son stand et lui présente un magazine d'histoire. Juste après, le même jour, Cédric commande en ligne un numéro de ce magazine, sans abonnement. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le magazine lui est livré le 5 septembre 2026. Le 11 septembre 2026, Cédric écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un numéro d'un magazine.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 26 août 2026.
- Le consommateur a reçu la livraison le 5 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0072

**Texte**

Le 15 septembre 2026, Agathe commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 20 septembre 2026. Le 25 septembre 2026, Agathe écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 15 septembre 2026.
- Le consommateur a reçu la livraison le 20 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0073

**Texte**

Le 23 juin 2026, Benoît commande sur le site internet d'un magasin d'électroménager une cuisinière, avec sa livraison et son raccordement par un technicien. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La cuisinière est livrée et raccordée le 26 juin 2026. Le 4 juillet 2026, Benoît écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une cuisinière livrée et raccordée.
- Comment le contrat a été conclu : commande en ligne, le 23 juin 2026.
- Le consommateur a reçu la livraison le 26 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0074

**Texte**

Le 30 août 2026, Élise commande un sac à dos sur le site internet d'une boutique de voyage. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 3 septembre 2026. Le 16 novembre 2026, Élise écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commande en ligne, le 30 août 2026.
- Le consommateur a reçu la livraison le 3 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0075

**Texte**

Le 3 juillet 2026, Yasmine entre de sa propre initiative dans un magasin de literie, sans avoir été abordée ni appelée par personne, et y achète une couette. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 10 juillet 2026. Le 20 juillet 2026, Yasmine écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 3 juillet 2026.
- Le consommateur a reçu la livraison le 10 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0076

**Texte**

Le 19 août 2026, Théo achète un jeu vidéo dématérialisé sur le site d'un éditeur de jeux. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, il demande expressément à pouvoir jouer tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. L'éditeur ne lui envoie ensuite aucune confirmation de cet accord. Théo commence à télécharger le jeu le 24 août 2026. Le 27 août 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : commande en ligne, le 19 août 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 24 août 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel ne lui a envoyé aucune confirmation de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0077

**Texte**

Le 22 mai 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Roger y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Roger reçoit le tableau le 28 mai 2026. Le 30 mai 2026, il écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 22 mai 2026.
- Le consommateur a reçu la livraison le 28 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0078

**Texte**

Le 20 août 2026, Anaïs commande en ligne, sur le site d'une entreprise d'espaces verts, un contrat d'entretien de son jardin. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, elle demande expressément que les travaux commencent tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'elle perdra alors la possibilité de renoncer au contrat. L'entretien est entièrement réalisé le 23 août 2026. Le 26 août 2026, Anaïs écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : commande en ligne, le 20 août 2026.
- Le service a été entièrement exécuté le 23 août 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0079

**Texte**

Le 9 mars 2026, Cyril souscrit en ligne, sur le site d'un fournisseur d'énergie, un contrat de fourniture de gaz naturel pour son logement. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 14 mars 2026, Cyril écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de gaz naturel.
- Comment le contrat a été conclu : commande en ligne, le 9 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0080

**Texte**

Le 25 novembre 2026, un conseiller d'un éditeur de logiciels vient chez Éric et lui vend, à son domicile, un logiciel de comptabilité en téléchargement. Le contrat est payant. Avant la signature, le conseiller lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Éric demande expressément à pouvoir utiliser le logiciel tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. L'éditeur lui envoie une confirmation écrite de cet accord. Éric commence à télécharger le logiciel le 28 novembre 2026. Le 5 décembre 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en téléchargement.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 25 novembre 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 28 novembre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0081

**Texte**

Le 26 juin 2026, une consultante d'un cabinet d'orientation professionnelle vient chez Pauline, qui signe à son domicile un contrat pour une séance de bilan de compétences. Le contrat est payant. La séance doit avoir lieu le 19 juillet 2026, date fixée à la réservation. Avant la signature, la consultante lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 28 juin 2026, Pauline écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une séance de bilan de compétences fixée à une date précise.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 26 juin 2026.
- Le service doit être fourni le 19 juillet 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0082

**Texte**

Le 12 décembre 2026, Céline reçoit l'appel d'une vendeuse d'une maison de thé, qui l'invite à venir découvrir une box de thé livrée chaque mois. À la suite de cet appel, Céline se rend à la boutique et y souscrit le jour même. Avant qu'elle ne signe, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Céline reçoit la première box le 17 décembre 2026, et les suivantes doivent arriver chaque mois. Le 26 décembre 2026, elle écrit à la maison de thé pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une box de thé livrée chaque mois.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 12 décembre 2026.
- Le consommateur a reçu la livraison le 17 décembre 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0083

**Texte**

Le 4 juillet 2026, Clara entre de sa propre initiative dans une boutique de maillots de bain, sans avoir été abordée ni appelée par personne, et y achète un maillot. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le maillot est livré sous un emballage scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé. Clara le reçoit le 10 juillet 2026 et, après la livraison, ouvre l'emballage scellé. Le 11 juillet 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un maillot de bain sous emballage scellé.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 4 juillet 2026.
- Le consommateur a reçu la livraison le 10 juillet 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0084

**Texte**

Le 10 janvier 2026, Arthur marche dans une rue commerçante quand un vendeur d'un magasin d'articles de cuisine l'aborde et lui présente une poêle. Juste après, Arthur le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 15 janvier 2026. Le 1er février 2026, Arthur écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 10 janvier 2026.
- Le consommateur a reçu la livraison le 15 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0085

**Texte**

Le 5 août 2026, Manon commande deux meubles sur le site internet d'un magasin d'ameublement, dans une même commande livrée en plusieurs fois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier meuble lui est livré le 9 août 2026 ; le second, dernière livraison de la commande, arrive le 19 août 2026. Le 25 août 2026, Manon écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux meubles d'une même commande, livrés séparément.
- Comment le contrat a été conclu : commande en ligne, le 5 août 2026.
- Le consommateur a reçu la livraison le 9 août 2026, puis le 19 août 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0086

**Texte**

Le 27 avril 2026, Louis commande un sac à dos sur le site internet d'une boutique de sport. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 29 avril 2026. Le 13 mai 2026, Louis écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commande en ligne, le 27 avril 2026.
- Le consommateur a reçu la livraison le 29 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0087

**Texte**

Le 25 septembre 2026, Isabelle souscrit en ligne, sur le site du gestionnaire du réseau de chaleur de sa ville, un abonnement au chauffage urbain pour son appartement. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 30 septembre 2026, Isabelle écrit au gestionnaire pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement au chauffage urbain.
- Comment le contrat a été conclu : commande en ligne, le 25 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0088

**Texte**

Le 11 avril 2026, une conseillère d'une entreprise de ménage vient chez Raymond, qui signe à son domicile un contrat de ménage. Le contrat est payant. Avant la signature, la conseillère lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 20 avril 2026, Raymond écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de ménage à domicile.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 11 avril 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0089

**Texte**

Le 27 avril 2026, Fabien reçoit l'appel d'un conseiller d'un fournisseur d'énergie, qui lui propose un contrat d'électricité ; Fabien l'accepte au téléphone, pendant cet appel. Avant qu'il ne donne son accord, le conseiller lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 14 juin 2026, Fabien écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'électricité.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 27 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0090

**Texte**

Le 2 avril 2026, un vendeur d'une boutique de décoration vient chez Ginette et lui vend, à son domicile, un tapis de salon. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat, et elle n'en recevra jamais par la suite. Le tapis lui est livré le 7 avril 2026. Le 31 mai 2027, Ginette écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 2 avril 2026.
- Le consommateur a reçu la livraison le 7 avril 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 31 mai 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0091

**Texte**

Le 23 mai 2026, un vendeur d'une jardinerie vient chez Serge et lui vend, à son domicile, une chaise de jardin. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 30 mai 2026. Le 22 juin 2026, Serge écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 23 mai 2026.
- Le consommateur a reçu la livraison le 30 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0092

**Texte**

Le 3 septembre 2026, un vendeur d'un magasin d'informatique vient chez Jérôme et lui vend, à son domicile, un ordinateur et son écran, livrés en deux colis. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Jérôme reçoit le premier colis le 9 septembre 2026, puis le second, dernière livraison de la commande, le 17 septembre 2026. Le 23 septembre 2026, il écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un ordinateur et son écran, livrés en deux colis.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 3 septembre 2026.
- Le consommateur a reçu la livraison le 9 septembre 2026, puis le 17 septembre 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0093

**Texte**

Le 21 juin 2026, Mehdi commande sur le site internet d'un magasin d'électroménager un téléviseur, avec sa livraison et sa fixation au mur par un technicien. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le téléviseur est livré et fixé au mur le 24 juin 2026. Le 15 juillet 2026, Mehdi écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un téléviseur livré et fixé au mur.
- Comment le contrat a été conclu : commande en ligne, le 21 juin 2026.
- Le consommateur a reçu la livraison le 24 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0094

**Texte**

Le 11 juillet 2026, Estelle commande en ligne, sur le site d'un cabinet d'orientation, un bilan de compétences. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 16 juillet 2026, Estelle écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bilan de compétences.
- Comment le contrat a été conclu : commande en ligne, le 11 juillet 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0095

**Texte**

Le 25 mai 2026, Gaëlle commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 3 juin 2026. Le 18 juin 2026, Gaëlle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 25 mai 2026.
- Le consommateur a reçu la livraison le 3 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0096

**Texte**

Le 1er février 2026, Victor réserve en ligne, sur le site d'un hôtel, deux nuits pour un séjour. Le contrat est payant. Le séjour doit commencer le 1er mars 2026, date fixée à la réservation. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 8 février 2026, Victor écrit à l'hôtel pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux nuits d'hôtel.
- Comment le contrat a été conclu : commande en ligne, le 1er février 2026.
- Le service doit être fourni le 1er mars 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0097

**Texte**

Le 16 novembre 2026, Dominique reçoit l'appel d'un vendeur d'un magasin de bricolage, qui lui propose une perceuse ; il l'achète au téléphone, pendant cet appel. Avant qu'il ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 18 novembre 2026. Le 5 décembre 2026, Dominique écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 16 novembre 2026.
- Le consommateur a reçu la livraison le 18 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0098

**Texte**

Le 12 septembre 2026, une vendeuse d'une maroquinerie vient chez Annie et lui vend, à son domicile, un sac à dos. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 18 septembre 2026. Le 3 octobre 2026, Annie écrit à la maroquinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 12 septembre 2026.
- Le consommateur a reçu la livraison le 18 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0099

**Texte**

Le 19 octobre 2026, Quentin commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 22 octobre 2026. Le 5 novembre 2026, Quentin écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 19 octobre 2026.
- Le consommateur a reçu la livraison le 22 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
