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

Le 16 avril 2026, un représentant d'un négociant en métaux précieux se rend au domicile de Bernard. C'est chez lui, ce jour-là, que Bernard achète des pièces d'or vendues au cours de la bourse : leur prix suit le cours d'un marché financier, sur lequel le négociant n'a aucune prise. Avant que Bernard ne signe, le représentant lui remet les informations sur la possibilité de renoncer au contrat, avec les conditions, le délai, les modalités à suivre et un formulaire type. Bernard reçoit les pièces le 20 avril 2026. Le 22 avril 2026, il écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des pièces d'or au cours de la bourse.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 16 avril 2026.
- Le consommateur a reçu la livraison le 20 avril 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0001

**Texte**

Le 22 mai 2026, Julien marche dans une rue commerçante quand un vendeur d'une boutique de produits d'hygiène l'aborde et lui présente une brosse à dents électrique. Juste après, Julien le suit dans la boutique et y signe l'achat de la brosse à dents. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La brosse à dents est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Julien la reçoit le 28 mai 2026 et la laisse dans sa boîte : l'emballage scellé n'a pas été ouvert. Le 31 mai 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée, restée fermée.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 22 mai 2026.
- Le consommateur a reçu la livraison le 28 mai 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0002

**Texte**

Le 30 octobre 2026, Camille commande sur le site internet d'un bijoutier une bague qu'elle fait graver à son prénom. Avant qu'elle ne valide la commande, le site lui présente les informations sur la possibilité de renoncer au contrat : les conditions, le délai, les modalités et un formulaire type. Camille reçoit la bague gravée le 9 novembre 2026. Le 17 novembre 2026, elle écrit au bijoutier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une bague gravée à son prénom.
- Comment le contrat a été conclu : commande en ligne, le 30 octobre 2026.
- Le consommateur a reçu la livraison le 9 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0003

**Texte**

Le 11 octobre 2026, Mathilde se promène dans une rue commerçante lorsqu'un vendeur d'un magasin d'électroménager l'aborde sur le trottoir et lui vante un grille-pain. Elle le suit aussitôt dans le magasin et y signe l'achat du grille-pain le jour même. Avant qu'elle ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain doit lui être livré plus tard. Le 13 octobre 2026, alors que rien ne lui a encore été livré, Mathilde écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 11 octobre 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0004

**Texte**

Le 7 novembre 2026, un vendeur d'une entreprise de mobilier de jardin vient chez Mathieu, qui lui achète, à son domicile, une chaise de jardin. À ce moment-là, le vendeur ne lui remet aucune information sur la possibilité de renoncer au contrat, ni par écrit ni oralement. Mathieu reçoit la chaise le 16 novembre 2026. Il ne reçoit jamais d'information à ce sujet par la suite. Le 17 décembre 2027, il écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 7 novembre 2026.
- Le consommateur a reçu la livraison le 16 novembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 17 décembre 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0005

**Texte**

Le 1er novembre 2026, Julien visite un salon de la gastronomie, où le vendeur d'un commerce de fruits l'aborde à son stand et lui présente ses paniers de fruits frais. Juste après cet échange, le même jour, Julien commande en ligne, sur le site du commerce, un panier de fruits frais. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le panier lui est livré le 6 novembre 2026. Le 15 novembre 2026, Julien écrit au commerce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un panier de fruits frais.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 1er novembre 2026.
- Le consommateur a reçu la livraison le 6 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0006

**Texte**

Le 22 mars 2026, Camille commande une couette sur le site internet d'un magasin de literie. Avant de valider sa commande, elle reçoit les informations sur la possibilité de renoncer au contrat : les conditions, le délai, les modalités à suivre et un formulaire type. La couette lui est livrée le 31 mars 2026. Le 14 avril 2026, Camille écrit au magasin de literie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 22 mars 2026.
- Le consommateur a reçu la livraison le 31 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0007

**Texte**

Le 28 février 2026, Camille commande une lampe de bureau sur le site internet d'un magasin de luminaires. Avant la validation de la commande, le magasin lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 7 mars 2026. Le 21 mars 2026, Camille écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 28 février 2026.
- Le consommateur a reçu la livraison le 7 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0008

**Texte**

Le 1er décembre 2026, Mathilde participe à une excursion en car organisée par un vendeur d'appareils électroménagers pour présenter ses produits. Pendant la sortie, elle lui achète un grille-pain. À ce moment-là, le vendeur ne lui remet aucune information sur la possibilité de renoncer au contrat. Mathilde reçoit le grille-pain chez elle le 7 décembre 2026. Elle ne reçoit ces informations que plus tard, le 6 janvier 2027, par un courrier du vendeur. Le 11 janvier 2027, Mathilde écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 1er décembre 2026.
- Le consommateur a reçu la livraison le 7 décembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 6 janvier 2027.
- Le consommateur écrit au professionnel le 11 janvier 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0009

**Texte**

Le 9 juin 2026, Camille commande un tapis de salon sur le site internet d'une boutique de décoration. Lors de la commande, la boutique ne lui donne aucune information sur la possibilité de renoncer au contrat, et elle n'en recevra jamais par la suite. Le tapis lui est livré le 17 juin 2026. Le 6 août 2027, Camille écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 9 juin 2026.
- Le consommateur a reçu la livraison le 17 juin 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 6 août 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0010

**Texte**

Le 2 avril 2026, un vendeur d'une maroquinerie vient présenter ses articles au domicile de Léa, qui lui achète sur place un sac à dos. Le vendeur ne lui remet alors aucune information sur la possibilité de renoncer au contrat, et Léa n'en reçoit aucune par la suite. Le sac à dos lui est livré le 5 avril 2026. Le 12 mars 2027, Léa écrit à la maroquinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 2 avril 2026.
- Le consommateur a reçu la livraison le 5 avril 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 12 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0011

**Texte**

Le 4 mai 2026, Inès commande un maillot de bain sur le site internet d'une boutique de vêtements de sport. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le maillot est livré sous un emballage scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé. Inès le reçoit le 6 mai 2026, puis, après la livraison, elle ouvre l'emballage scellé pour l'essayer. Le 15 mai 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un maillot de bain sous emballage scellé.
- Comment le contrat a été conclu : commande en ligne, le 4 mai 2026.
- Le consommateur a reçu la livraison le 6 mai 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0012

**Texte**

Le 3 avril 2026, Hugo commande une perceuse sur le site internet d'un magasin de bricolage. Avant la validation, le site lui présente les informations sur la possibilité de renoncer au contrat : les conditions, le délai, les modalités et un formulaire type. Hugo reçoit la perceuse le 4 avril 2026. Le 15 avril 2026, il écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 3 avril 2026.
- Le consommateur a reçu la livraison le 4 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0013

**Texte**

Le 29 novembre 2026, Antoine reçoit un appel d'un vendeur d'un magasin de luminaires, qui l'invite à venir découvrir une lampe de bureau. À la suite de cet appel, Antoine se rend au magasin le jour même et y signe l'achat de la lampe. Avant qu'il ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Antoine reçoit la lampe le 3 décembre 2026. Le 21 janvier 2027, il écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 29 novembre 2026.
- Le consommateur a reçu la livraison le 3 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 janvier 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0014

**Texte**

Le 3 octobre 2026, Sophie commande une chaise de jardin sur le site internet d'une jardinerie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 7 octobre 2026. Le 24 octobre 2026, Sophie écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 3 octobre 2026.
- Le consommateur a reçu la livraison le 7 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0015

**Texte**

Le 10 avril 2026, Pierre commande des granulés de bois pour sa chaudière sur le site internet d'un fournisseur de combustibles. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les granulés sont livrés le 17 avril 2026 et versés directement dans le silo de Pierre, où ils se mélangent au stock déjà présent, sans qu'on puisse plus les en séparer. Le 22 avril 2026, Pierre écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des granulés de bois versés dans le silo.
- Comment le contrat a été conclu : commande en ligne, le 10 avril 2026.
- Le consommateur a reçu la livraison le 17 avril 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0016

**Texte**

Le 10 avril 2026, Nadia souscrit en ligne, sur le site d'une entreprise de soutien scolaire, à des cours particuliers de mathématiques pour son fils. Le contrat est payant. Avant qu'elle ne valide, le site lui présente les informations sur la possibilité de renoncer au contrat : les conditions, le délai, les modalités et un formulaire type. Le 21 mai 2026, Nadia écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des cours particuliers de mathématiques.
- Comment le contrat a été conclu : commande en ligne, le 10 avril 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0017

**Texte**

Le 16 septembre 2026, Olivier commande du vin sur le site internet d'un caviste, avec une livraison sous huit jours. Le prix de ce vin suit les cours du marché du vin, que le caviste ne contrôle pas. Avant de valider, Olivier reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Il reçoit les bouteilles le 23 septembre 2026. Le 28 septembre 2026, Olivier écrit au caviste pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin livré sous huit jours, au prix lié au marché du vin.
- Comment le contrat a été conclu : commande en ligne, le 16 septembre 2026.
- Le consommateur a reçu la livraison le 23 septembre 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0018

**Texte**

Le 20 août 2026, Karim commande une perceuse sur le site internet d'une enseigne de bricolage. Avant de valider la commande, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 22 août 2026. Le 31 août 2026, Karim écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 20 août 2026.
- Le consommateur a reçu la livraison le 22 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0019

**Texte**

Le 25 mai 2026, Élodie entre de sa propre initiative dans un magasin d'électroménager, sans que personne l'ait abordée ni appelée, et y achète un aspirateur. Avant qu'elle ne paie, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré à domicile le 27 mai 2026. Le 31 mai 2026, Élodie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 25 mai 2026.
- Le consommateur a reçu la livraison le 27 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0020

**Texte**

Le 25 août 2026, Thomas commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 31 août 2026. Le 15 octobre 2026, Thomas écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 25 août 2026.
- Le consommateur a reçu la livraison le 31 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0021

**Texte**

Le 14 décembre 2026, Gérard visite un salon des vins, où le représentant d'une maison de négoce l'aborde à son stand et lui présente une vente de vin en primeur. Juste après cet échange, le même jour, Gérard commande ce vin en ligne, sur le site de la maison. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché du vin, que la maison ne contrôle pas. Avant de valider, Gérard reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 17 décembre 2026, il écrit à la maison de négoce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin acheté en primeur.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 14 décembre 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0022

**Texte**

Le 4 juillet 2026, Vincent entre de lui-même dans un magasin de bricolage, sans avoir été abordé ni appelé par personne, et y achète une perceuse. Avant qu'il ne paie, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 7 juillet 2026. Le 13 juillet 2026, Vincent écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 4 juillet 2026.
- Le consommateur a reçu la livraison le 7 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0023

**Texte**

Le 18 novembre 2026, un vendeur d'un fabricant de meubles vient au domicile de Claire et lui vend, sur place, une bibliothèque livrée en plusieurs lots. Avant qu'elle ne signe, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Claire reçoit un premier lot le 24 novembre 2026, puis le dernier lot de la commande le 1er décembre 2026. Le 24 janvier 2027, elle écrit au fabricant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une bibliothèque livrée en plusieurs lots.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 18 novembre 2026.
- Le consommateur a reçu la livraison le 24 novembre 2026, puis le 1er décembre 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 janvier 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0024

**Texte**

Le 23 octobre 2026, Lucas se promène dans une rue commerçante quand un vendeur d'une boutique de vidéo l'aborde sur le trottoir et lui présente un coffret de films. Juste après, Lucas entre avec lui dans la boutique et y signe l'achat du coffret. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le coffret est livré sous scellé, dans un film plastique. Lucas le reçoit le 28 octobre 2026 et, après la livraison, il ouvre l'emballage scellé. Le 7 novembre 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un coffret de films sous film plastique.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 23 octobre 2026.
- Le consommateur a reçu la livraison le 28 octobre 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 7 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0025

**Texte**

Le 20 mai 2026, un vendeur d'une jardinerie se présente au domicile de Margaux et lui vend, chez elle, une chaise de jardin. Avant qu'elle ne signe, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Margaux reçoit la chaise le 22 mai 2026. Le 7 juillet 2026, elle écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 20 mai 2026.
- Le consommateur a reçu la livraison le 22 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 7 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0026

**Texte**

Le 4 février 2026, Paul achète en ligne, sur le site d'un éditeur de presse, un numéro d'un magazine de photographie, sans prendre d'abonnement. Avant de valider la commande, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le magazine lui est livré le 10 février 2026. Le 13 février 2026, Paul écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un numéro d'un magazine.
- Comment le contrat a été conclu : commande en ligne, le 4 février 2026.
- Le consommateur a reçu la livraison le 10 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0027

**Texte**

Le 14 juin 2026, Henri se rend de lui-même à l'agence d'un fournisseur de fioul, sans que personne l'ait sollicité ni appelé, et y commande du fioul domestique. Avant qu'il ne signe, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 19 juin 2026 et versé dans la cuve d'Henri, où il se mélange au fioul qui s'y trouvait déjà, sans pouvoir en être séparé. Le 29 juin 2026, Henri écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 14 juin 2026.
- Le consommateur a reçu la livraison le 19 juin 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0028

**Texte**

Le 18 mai 2026, Alice commande une lampe de bureau sur le site internet d'un magasin de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 23 mai 2026. Le 17 juin 2026, Alice écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 18 mai 2026.
- Le consommateur a reçu la livraison le 23 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0029

**Texte**

Le 3 août 2026, Romain entre de sa propre initiative dans un magasin de luminaires, sans avoir été abordé ni appelé par personne, et y achète une lampe de bureau. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée chez lui le 8 août 2026. Le 15 août 2026, Romain écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 3 août 2026.
- Le consommateur a reçu la livraison le 8 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0030

**Texte**

Le 3 février 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Agnès y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Agnès reçoit le tableau le 5 février 2026. Le 9 février 2026, elle écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 3 février 2026.
- Le consommateur a reçu la livraison le 5 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0031

**Texte**

Le 22 février 2026, Baptiste commande un grille-pain sur le site internet d'un magasin d'électroménager. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat. Baptiste reçoit le grille-pain le 3 mars 2026. Ce n'est que le 24 juin 2026 qu'il reçoit enfin ces informations, par un courriel du magasin. Le 27 juin 2026, Baptiste écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 22 février 2026.
- Le consommateur a reçu la livraison le 3 mars 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 24 juin 2026.
- Le consommateur écrit au professionnel le 27 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0032

**Texte**

Le 6 décembre 2026, un jardinier d'une entreprise d'entretien d'espaces verts se présente au domicile d'Yves, qui signe chez lui un contrat d'entretien de son jardin. Yves ne paie rien pour ce contrat, offert à titre d'essai. Avant la signature, le jardinier lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'entretien prévu est entièrement réalisé le 11 décembre 2026. Le 12 décembre 2026, Yves écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 6 décembre 2026.
- Le service a été entièrement exécuté le 11 décembre 2026.
- Le consommateur ne paie rien pour ce contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0033

**Texte**

Le 5 novembre 2026, une vendeuse d'une entreprise de matériel audio vient au domicile de Noémie et lui vend sur place un casque audio. Avant que Noémie ne signe, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque est livré le 13 novembre 2026. Le 28 novembre 2026, Noémie écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 5 novembre 2026.
- Le consommateur a reçu la livraison le 13 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0034

**Texte**

Le 18 septembre 2026, un vendeur d'une boutique de jeux vient présenter ses articles chez Maxime, qui lui achète, à son domicile, un jeu vidéo vendu sous blister. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le jeu est livré sous scellé le 23 septembre 2026. Maxime ne l'ouvre pas : l'emballage scellé n'a pas été ouvert. Le 30 septembre 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo sous blister, resté fermé.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 18 septembre 2026.
- Le consommateur a reçu la livraison le 23 septembre 2026.
- Le bien est livré sous scellé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0035

**Texte**

Le 6 juillet 2026, Clément reçoit l'appel d'un vendeur d'une boutique multimédia, qui lui propose un film en téléchargement. À la suite de cet appel, Clément se rend à la boutique et y signe l'achat le jour même. Le contrat est payant. Avant de signer, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la signature, il demande expressément que le téléchargement soit possible tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. La boutique lui envoie une confirmation écrite de cet accord. Clément commence à télécharger le film le 6 juillet 2026. Le 18 juillet 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un film en téléchargement.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 6 juillet 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 6 juillet 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0036

**Texte**

Le 8 mars 2026, Ethan achète un jeu vidéo dématérialisé sur le site d'un éditeur de jeux. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Ethan n'a encore ni téléchargé ni lancé le jeu. Le 16 avril 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : commande en ligne, le 8 mars 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0037

**Texte**

Le 15 janvier 2026, Laura commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 24 janvier 2026. Le 10 février 2026, Laura écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 15 janvier 2026.
- Le consommateur a reçu la livraison le 24 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0038

**Texte**

Le 19 octobre 2026, Nathan entre de lui-même dans une jardinerie, sans avoir été abordé ni appelé par personne, et y achète une chaise de jardin. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 20 octobre 2026. Le 22 octobre 2026, Nathan écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 19 octobre 2026.
- Le consommateur a reçu la livraison le 20 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0039

**Texte**

Le 6 mars 2026, un démonstrateur d'une marque d'outillage vient présenter ses produits au domicile de Jacques, qui lui achète sur place une perceuse. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Jacques reçoit la perceuse le 7 mars 2026. Le 22 mars 2026, il écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 6 mars 2026.
- Le consommateur a reçu la livraison le 7 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0040

**Texte**

Le 6 novembre 2026, Chloé visite un salon de la maison, où le vendeur d'un magasin de luminaires l'aborde à son stand et lui montre une lampe de bureau. Juste après, le même jour, Chloé commande la lampe en ligne, sur le site du magasin. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Rien ne lui est encore livré quand, le 9 novembre 2026, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 6 novembre 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0041

**Texte**

Le 28 octobre 2026, Simone participe à une excursion en car organisée par un vendeur de bagagerie pour présenter ses articles. Pendant la sortie, elle lui achète un sac à dos. Avant qu'elle ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac doit lui être livré plus tard. Le 30 octobre 2026, alors que rien ne lui a encore été livré, Simone écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 28 octobre 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0042

**Texte**

Le 17 juillet 2026, Jules commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 21 juillet 2026. Le 5 août 2026, Jules écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 17 juillet 2026.
- Le consommateur a reçu la livraison le 21 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0043

**Texte**

Le 8 avril 2026, Damien marche dans une rue commerçante quand un vendeur d'un magasin de bricolage l'aborde et lui présente une perceuse. Juste après, Damien le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 17 avril 2026. Le 1er mai 2026, Damien écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 8 avril 2026.
- Le consommateur a reçu la livraison le 17 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0044

**Texte**

Le 27 juillet 2026, un conseiller d'une entreprise de déménagement vient chez Sarah pour évaluer le volume de ses meubles, et elle signe chez elle un contrat de déménagement. Le contrat est payant. Le déménagement doit avoir lieu le 22 août 2026, date fixée à la réservation. Avant la signature, le conseiller lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 1er août 2026, Sarah écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un déménagement.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 27 juillet 2026.
- Le service doit être fourni le 22 août 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0045

**Texte**

Le 9 octobre 2026, Rose commande un panier de fruits frais sur le site internet d'un primeur. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le panier lui est livré le 17 octobre 2026. Le 3 décembre 2026, Rose écrit au primeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un panier de fruits frais.
- Comment le contrat a été conclu : commande en ligne, le 9 octobre 2026.
- Le consommateur a reçu la livraison le 17 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0046

**Texte**

Le 16 mars 2026, Martine reçoit l'appel d'un éditeur de presse, qui lui propose un abonnement d'un an à un magazine de cuisine. Elle l'accepte au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, l'éditeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit le premier numéro le 26 mars 2026, et les numéros suivants doivent arriver chaque mois. Le 28 mars 2026, Martine écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement d'un an à un magazine.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 16 mars 2026.
- Le consommateur a reçu la livraison le 26 mars 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0047

**Texte**

Le 15 octobre 2026, Florian entre de sa propre initiative dans un magasin d'articles de cuisine, sans avoir été abordé ni appelé par personne, et y achète une poêle. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 16 octobre 2026. Le 25 octobre 2026, Florian écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 15 octobre 2026.
- Le consommateur a reçu la livraison le 16 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0048

**Texte**

Le 16 juin 2026, Juliette commande deux meubles sur le site internet d'un magasin d'ameublement, dans une même commande livrée en plusieurs fois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier meuble lui est livré le 17 juin 2026 ; le second, dernière livraison de la commande, arrive le 20 juin 2026. Le 1er juillet 2026, Juliette écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux meubles d'une même commande, livrés séparément.
- Comment le contrat a été conclu : commande en ligne, le 16 juin 2026.
- Le consommateur a reçu la livraison le 17 juin 2026, puis le 20 juin 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0049

**Texte**

Le 22 septembre 2026, Adrien commande un sac à dos sur le site internet d'une boutique de randonnée. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 25 septembre 2026. Le 2 octobre 2026, Adrien écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commande en ligne, le 22 septembre 2026.
- Le consommateur a reçu la livraison le 25 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 2 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
