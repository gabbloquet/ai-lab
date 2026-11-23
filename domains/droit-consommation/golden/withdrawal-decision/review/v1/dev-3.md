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

## Cas W0100

**Texte**

Le 20 juillet 2026, Margot commande une lampe de bureau sur le site internet d'un magasin de luminaires. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 22 juillet 2026. Le 5 août 2026, Margot écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 20 juillet 2026.
- Le consommateur a reçu la livraison le 22 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0101

**Texte**

Le 22 avril 2026, Lucien commande des pièces d'or sur le site internet d'un négociant en métaux précieux. Leur prix suit le cours de la bourse, un marché financier que le négociant ne contrôle pas. Avant de valider, Lucien reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les pièces lui sont livrées le 29 avril 2026. Le 8 mai 2026, il écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des pièces d'or au cours de la bourse.
- Comment le contrat a été conclu : commande en ligne, le 22 avril 2026.
- Le consommateur a reçu la livraison le 29 avril 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0102

**Texte**

Le 23 mai 2026, Mathis commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 31 mai 2026. Le 3 juin 2026, Mathis écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 23 mai 2026.
- Le consommateur a reçu la livraison le 31 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0103

**Texte**

Le 20 juin 2026, un démonstrateur d'une marque d'outillage vient chez René et lui vend, à son domicile, une perceuse. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 26 juin 2026. Le 11 juillet 2026, René écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 20 juin 2026.
- Le consommateur a reçu la livraison le 26 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0104

**Texte**

Le 8 octobre 2026, une vendeuse d'une entreprise de produits d'hygiène vient chez Nicole et lui vend, à son domicile, une brosse à dents électrique. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La brosse à dents est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Nicole la reçoit le 12 octobre 2026 et la laisse dans sa boîte : l'emballage scellé n'a pas été ouvert. Le 15 octobre 2026, elle écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée, restée fermée.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 8 octobre 2026.
- Le consommateur a reçu la livraison le 12 octobre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0105

**Texte**

Le 13 mars 2026, Léonie marche dans une rue commerçante quand une vendeuse d'un magasin d'articles de cuisine l'aborde et lui présente une poêle. Juste après, Léonie la suit dans le magasin et y signe l'achat. La vendeuse ne lui donne aucune information sur la possibilité de renoncer au contrat. La poêle lui est livrée le 23 mars 2026. Léonie ne reçoit ces informations que plus tard, le 25 avril 2026, par un courrier du magasin. Le 4 juin 2026, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 13 mars 2026.
- Le consommateur a reçu la livraison le 23 mars 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 25 avril 2026.
- Le consommateur écrit au professionnel le 4 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0106

**Texte**

Le 6 avril 2026, Albert reçoit l'appel d'un vendeur d'un magasin d'électroménager, qui l'invite à venir voir un grille-pain. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat. Le grille-pain lui est livré le 9 avril 2026. Albert ne reçoit ces informations que plus tard, le 2 août 2026, par un courriel du magasin. Le 1er septembre 2026, il écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 6 avril 2026.
- Le consommateur a reçu la livraison le 9 avril 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 2 août 2026.
- Le consommateur écrit au professionnel le 1er septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0107

**Texte**

Le 10 avril 2026, Inès marche dans une rue commerçante quand un vendeur d'une jardinerie l'aborde et lui présente une chaise de jardin. Juste après, elle le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise doit lui être livrée plus tard. Le 11 avril 2026, alors que rien ne lui a encore été livré, Inès écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 10 avril 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0108

**Texte**

Le 24 mars 2026, Joël entre de lui-même dans un magasin d'électroménager, sans avoir été abordé ni appelé par personne, et y achète un grille-pain. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 31 mars 2026. Le 10 avril 2026, Joël écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 24 mars 2026.
- Le consommateur a reçu la livraison le 31 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0109

**Texte**

Le 19 janvier 2026, Stéphane reçoit l'appel d'un vendeur d'un magasin de bricolage, qui l'invite à venir voir une perceuse. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 24 janvier 2026. Le 9 février 2026, Stéphane écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 19 janvier 2026.
- Le consommateur a reçu la livraison le 24 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0110

**Texte**

Le 9 octobre 2026, Lise commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 11 octobre 2026. Le 28 octobre 2026, Lise écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 9 octobre 2026.
- Le consommateur a reçu la livraison le 11 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0111

**Texte**

Le 20 juin 2026, Erwan commande une lampe de bureau sur le site internet d'un magasin de décoration. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 23 juin 2026. Le 10 juillet 2026, Erwan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 20 juin 2026.
- Le consommateur a reçu la livraison le 23 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0112

**Texte**

Le 1er novembre 2026, Corinne souscrit en ligne, sur le site d'une entreprise d'espaces verts, un contrat d'entretien de son jardin. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 14 janvier 2027, Corinne écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : commande en ligne, le 1er novembre 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 janvier 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0113

**Texte**

Le 12 avril 2026, Thierry souscrit en ligne, sur le site d'une entreprise de ménage, un contrat de ménage à domicile. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 26 juin 2026, Thierry écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de ménage à domicile.
- Comment le contrat a été conclu : commande en ligne, le 12 avril 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0114

**Texte**

Le 2 avril 2026, Sylvie commande un grille-pain sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 6 avril 2026. Le 10 avril 2026, Sylvie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 2 avril 2026.
- Le consommateur a reçu la livraison le 6 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0115

**Texte**

Le 27 mars 2026, Sabine commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 5 avril 2026. Le 21 avril 2026, Sabine écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 27 mars 2026.
- Le consommateur a reçu la livraison le 5 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0116

**Texte**

Le 9 juillet 2026, Fanny commande un tapis de salon sur le site internet d'une boutique de décoration. Lors de la commande, la boutique ne lui donne aucune information sur la possibilité de renoncer au contrat. Le tapis lui est livré le 13 juillet 2026. Fanny ne reçoit ces informations que plus tard, le 26 novembre 2026, par un courriel de la boutique. Le 1er décembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 9 juillet 2026.
- Le consommateur a reçu la livraison le 13 juillet 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 26 novembre 2026.
- Le consommateur écrit au professionnel le 1er décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0117

**Texte**

Le 23 avril 2026, Jordan commande un casque audio sur le site internet d'un magasin de matériel audio. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 27 avril 2026. Le 29 avril 2026, Jordan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : commande en ligne, le 23 avril 2026.
- Le consommateur a reçu la livraison le 27 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0118

**Texte**

Le 19 novembre 2026, Bastien marche dans une rue commerçante quand un vendeur d'une boutique de produits d'hygiène l'aborde et lui présente une brosse à dents électrique. Juste après, il le suit dans la boutique et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La brosse à dents est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Bastien la reçoit le 22 novembre 2026 et, après la livraison, ouvre l'emballage scellé. Le 19 décembre 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 19 novembre 2026.
- Le consommateur a reçu la livraison le 22 novembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0119

**Texte**

Le 12 août 2026, Delphine commande sur le site internet d'un magasin d'électroménager un lave-linge, avec sa livraison et son installation par un technicien. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le lave-linge est livré et installé le 13 août 2026. Le 6 octobre 2026, Delphine écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un lave-linge livré et installé.
- Comment le contrat a été conclu : commande en ligne, le 12 août 2026.
- Le consommateur a reçu la livraison le 13 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 6 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0120

**Texte**

Le 25 novembre 2026, un vendeur d'un magasin d'électroménager vient chez Huguette et lui vend, à son domicile, un grille-pain. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat, et elle n'en recevra jamais par la suite. Le grille-pain lui est livré le 30 novembre 2026. Le 21 décembre 2027, Huguette écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 25 novembre 2026.
- Le consommateur a reçu la livraison le 30 novembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 21 décembre 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0121

**Texte**

Le 24 mai 2026, Loïc commande une chaise de jardin sur le site internet d'une jardinerie. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 30 mai 2026. Le 17 juin 2026, Loïc écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 24 mai 2026.
- Le consommateur a reçu la livraison le 30 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0122

**Texte**

Le 19 mars 2026, Kenza commande sur le site internet d'un atelier d'impression un t-shirt imprimé avec une photo qu'elle envoie elle-même. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le t-shirt lui est livré le 28 mars 2026. Le 1er avril 2026, Kenza écrit à l'atelier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un t-shirt imprimé avec la photo du client.
- Comment le contrat a été conclu : commande en ligne, le 19 mars 2026.
- Le consommateur a reçu la livraison le 28 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0123

**Texte**

Le 12 novembre 2026, Félix commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 22 novembre 2026. Le 4 décembre 2026, Félix écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 12 novembre 2026.
- Le consommateur a reçu la livraison le 22 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0124

**Texte**

Le 15 mai 2026, Marion commande un panier de fruits frais sur le site internet d'un primeur. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le panier lui est livré le 17 mai 2026. Le 25 mai 2026, Marion écrit au primeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un panier de fruits frais.
- Comment le contrat a été conclu : commande en ligne, le 15 mai 2026.
- Le consommateur a reçu la livraison le 17 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0125

**Texte**

Le 1er octobre 2026, Hervé commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 10 octobre 2026. Le 24 octobre 2026, Hervé écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 1er octobre 2026.
- Le consommateur a reçu la livraison le 10 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0126

**Texte**

Le 15 février 2026, Océane commande un casque audio sur le site internet d'un magasin de matériel audio. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 25 février 2026. Le 8 mars 2026, Océane écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : commande en ligne, le 15 février 2026.
- Le consommateur a reçu la livraison le 25 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0127

**Texte**

Le 24 août 2026, Jade commande un maillot de bain sur le site internet d'une boutique de vêtements de plage. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le maillot est livré sous un emballage scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé. Jade le reçoit le 3 septembre 2026 et, après la livraison, ouvre l'emballage scellé. Le 5 septembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un maillot de bain sous emballage scellé.
- Comment le contrat a été conclu : commande en ligne, le 24 août 2026.
- Le consommateur a reçu la livraison le 3 septembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0128

**Texte**

Le 26 octobre 2026, Rémi visite un salon du bricolage, où le vendeur d'un magasin d'outillage l'aborde à son stand et lui présente une perceuse. Juste après, le même jour, Rémi commande la perceuse en ligne, sur le site du magasin. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 3 novembre 2026. Le 19 novembre 2026, Rémi écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 26 octobre 2026.
- Le consommateur a reçu la livraison le 3 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0129

**Texte**

Le 27 février 2026, Dylan achète un film en téléchargement sur le site d'une plateforme de vidéo. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Dylan n'a encore ni téléchargé ni regardé le film. Le 12 avril 2026, il écrit à la plateforme pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un film en téléchargement.
- Comment le contrat a été conclu : commande en ligne, le 27 février 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0130

**Texte**

Le 15 mai 2026, Gauthier commande du vin sur le site internet d'un caviste, avec une livraison sous huit jours. Le prix de ce vin suit les cours du marché du vin, que le caviste ne contrôle pas. Avant de valider, Gauthier reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les bouteilles lui sont livrées le 16 mai 2026. Le 17 mai 2026, il écrit au caviste pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin livré sous huit jours, au prix lié au marché du vin.
- Comment le contrat a été conclu : commande en ligne, le 15 mai 2026.
- Le consommateur a reçu la livraison le 16 mai 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0131

**Texte**

Le 25 juin 2026, Pascale marche dans une rue commerçante quand un vendeur d'un magasin d'électroménager l'aborde et lui présente un grille-pain. Juste après, elle le suit dans le magasin et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 28 juin 2026. Le 3 juillet 2026, Pascale écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 25 juin 2026.
- Le consommateur a reçu la livraison le 28 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0132

**Texte**

Le 1er septembre 2026, Christian commande du fioul domestique sur le site internet d'un fournisseur de combustibles. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 5 septembre 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 12 septembre 2026, Christian écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : commande en ligne, le 1er septembre 2026.
- Le consommateur a reçu la livraison le 5 septembre 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0133

**Texte**

Le 25 septembre 2026, Mireille entre de sa propre initiative dans un magasin de luminaires, sans avoir été abordée ni appelée par personne, et y achète une lampe de bureau. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 1er octobre 2026. Le 8 octobre 2026, Mireille écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 25 septembre 2026.
- Le consommateur a reçu la livraison le 1er octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0134

**Texte**

Le 11 avril 2026, Axel commande sur le site internet d'un magasin d'informatique un ordinateur et son écran, livrés en deux colis. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier colis lui est livré le 12 avril 2026, puis le second, dernière livraison de la commande, le 22 avril 2026. Le 17 juin 2026, Axel écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un ordinateur et son écran, livrés en deux colis.
- Comment le contrat a été conclu : commande en ligne, le 11 avril 2026.
- Le consommateur a reçu la livraison le 12 avril 2026, puis le 22 avril 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0135

**Texte**

Le 13 janvier 2026, Ophélie commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 21 janvier 2026. Le 4 février 2026, Ophélie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 13 janvier 2026.
- Le consommateur a reçu la livraison le 21 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0136

**Texte**

Le 22 janvier 2026, Gérald entre de lui-même dans une jardinerie, sans avoir été abordé ni appelé par personne, et y achète une chaise de jardin. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 31 janvier 2026. Le 8 février 2026, Gérald écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 22 janvier 2026.
- Le consommateur a reçu la livraison le 31 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0137

**Texte**

Le 14 juin 2026, Lou commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 19 juin 2026. Le 26 juin 2026, Lou écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 14 juin 2026.
- Le consommateur a reçu la livraison le 19 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0138

**Texte**

Le 31 mars 2026, Tristan commande sur le site internet d'un magasin d'informatique un ordinateur et son écran, livrés en deux colis. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier colis lui est livré le 5 avril 2026, puis le second, dernière livraison de la commande, le 9 avril 2026. Le 19 avril 2026, Tristan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un ordinateur et son écran, livrés en deux colis.
- Comment le contrat a été conclu : commande en ligne, le 31 mars 2026.
- Le consommateur a reçu la livraison le 5 avril 2026, puis le 9 avril 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0139

**Texte**

Le 1er novembre 2026, Bernadette visite un salon des vins, où le représentant d'une maison de négoce l'aborde à son stand et lui présente une vente de vin en primeur. Juste après, le même jour, elle commande ce vin en ligne, sur le site de la maison. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché du vin, que la maison ne contrôle pas. Avant de valider, Bernadette reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 3 novembre 2026, elle écrit à la maison de négoce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin acheté en primeur.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 1er novembre 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0140

**Texte**

Le 2 mars 2026, Yann commande un coffret de films sur le site internet d'une boutique de vidéo. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le coffret est livré sous scellé, dans un film plastique, le 4 mars 2026 et, après la livraison, Yann ouvre l'emballage scellé. Le 11 mars 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un coffret de films sous film plastique.
- Comment le contrat a été conclu : commande en ligne, le 2 mars 2026.
- Le consommateur a reçu la livraison le 4 mars 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0141

**Texte**

Le 10 mai 2026, Malik reçoit l'appel d'un vendeur d'une boutique de jeux, qui lui propose un jeu vidéo vendu sous blister ; il l'achète au téléphone, pendant cet appel. Avant qu'il ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le jeu est livré sous scellé le 14 mai 2026. Malik ne l'ouvre pas : l'emballage scellé n'a pas été ouvert. Le 15 mai 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo sous blister, resté fermé.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 10 mai 2026.
- Le consommateur a reçu la livraison le 14 mai 2026.
- Le bien est livré sous scellé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0142

**Texte**

Le 1er avril 2026, Josiane marche dans une rue commerçante quand un vendeur d'une maison de presse l'aborde et lui présente un quotidien régional. Juste après, elle le suit dans la boutique et y signe l'achat d'un numéro de ce quotidien, sans abonnement, à se faire livrer. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le journal lui est livré le 10 avril 2026. Le 15 avril 2026, Josiane écrit à la maison de presse pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un quotidien acheté au numéro.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 1er avril 2026.
- Le consommateur a reçu la livraison le 10 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0143

**Texte**

Le 31 mars 2026, Amandine souscrit en ligne, sur le site d'un éditeur de presse, un abonnement d'un an à un magazine de jardinage. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit le premier numéro le 1er avril 2026, et les numéros suivants doivent arriver chaque mois. Le 5 avril 2026, Amandine écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement d'un an à un magazine.
- Comment le contrat a été conclu : commande en ligne, le 31 mars 2026.
- Le consommateur a reçu la livraison le 1er avril 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0144

**Texte**

Le 13 octobre 2026, Grégory reçoit l'appel d'un vendeur d'un magasin d'électroménager, qui l'invite à venir voir un grille-pain. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 14 octobre 2026. Le 29 octobre 2026, Grégory écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 13 octobre 2026.
- Le consommateur a reçu la livraison le 14 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0145

**Texte**

Le 25 septembre 2026, Coralie entre de sa propre initiative dans un magasin d'électroménager, sans avoir été abordée ni appelée par personne, et y achète un grille-pain. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 26 septembre 2026. Le 30 septembre 2026, Coralie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 25 septembre 2026.
- Le consommateur a reçu la livraison le 26 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0146

**Texte**

Le 20 février 2026, Didier commande du café en grains sur le site internet d'un torréfacteur. Le prix de ce café suit les cours du marché du café, que le torréfacteur ne contrôle pas. Avant de valider, Didier reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le café lui est livré le 23 février 2026. Le 25 février 2026, il écrit au torréfacteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du café en grains au prix lié au marché du café.
- Comment le contrat a été conclu : commande en ligne, le 20 février 2026.
- Le consommateur a reçu la livraison le 23 février 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0147

**Texte**

Le 19 avril 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Colette y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Colette reçoit le tableau le 20 avril 2026. Le 25 avril 2026, elle écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 19 avril 2026.
- Le consommateur a reçu la livraison le 20 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0148

**Texte**

Le 17 mai 2026, Gaston participe à une excursion en car organisée par un vendeur d'outillage pour présenter ses produits. Pendant la sortie, il lui achète une perceuse. Avant qu'il ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse doit lui être livrée plus tard. Le 18 mai 2026, alors que rien ne lui a encore été livré, Gaston écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 17 mai 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0149

**Texte**

Le 26 novembre 2026, Noé commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 5 décembre 2026. Le 24 décembre 2026, Noé écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 26 novembre 2026.
- Le consommateur a reçu la livraison le 5 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
