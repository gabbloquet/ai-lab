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

## Cas W0200

**Texte**

Le 4 août 2026, Simon commande en ligne, sur le site d'un cabinet d'orientation, un bilan de compétences. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, il demande expressément que le bilan commence tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. Le bilan est entièrement réalisé le 5 août 2026. Le 10 août 2026, Simon écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bilan de compétences.
- Comment le contrat a été conclu : commande en ligne, le 4 août 2026.
- Le service a été entièrement exécuté le 5 août 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0201

**Texte**

Le 28 mai 2026, un conseiller d'un éditeur de logiciels vient chez Roland et lui vend, à son domicile, un logiciel de retouche photo en téléchargement. Le contrat est payant. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Roland demande expressément à pouvoir utiliser le logiciel tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. L'éditeur lui envoie une confirmation écrite de cet accord. Roland commence à télécharger le logiciel le 28 mai 2026. Le 10 juin 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en téléchargement.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 28 mai 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 28 mai 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0202

**Texte**

Le 2 juin 2026, Christophe reçoit l'appel d'un vendeur d'un magasin d'électroménager, qui lui propose un téléviseur avec sa livraison et sa fixation au mur par un technicien ; il l'achète au téléphone, pendant cet appel. Avant qu'il ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le téléviseur est livré et fixé au mur le 8 juin 2026. Le 13 juin 2026, Christophe écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un téléviseur livré et fixé au mur.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 2 juin 2026.
- Le consommateur a reçu la livraison le 8 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0203

**Texte**

Le 24 janvier 2026, une professeure d'une entreprise de soutien scolaire vient chez Rosalie, qui signe à son domicile un contrat de cours particuliers de mathématiques pour sa fille. Le contrat est payant. Avant la signature, la professeure lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Rosalie demande expressément que les cours commencent tout de suite, sans attendre quatorze jours ; en revanche, elle ne reconnaît pas qu'elle perdrait alors la possibilité de renoncer au contrat. Les cours prévus sont entièrement donnés le 28 janvier 2026. Le 31 janvier 2026, Rosalie écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des cours particuliers de mathématiques.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 24 janvier 2026.
- Le service a été entièrement exécuté le 28 janvier 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il n'a pas reconnu qu'il perdrait la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0204

**Texte**

Le 14 septembre 2026, Gaëtan commande sur le site internet d'un magasin d'électroménager une cuisinière, avec sa livraison et son raccordement par un technicien. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La cuisinière est livrée et raccordée le 19 septembre 2026. Le 23 octobre 2026, Gaëtan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une cuisinière livrée et raccordée.
- Comment le contrat a été conclu : commande en ligne, le 14 septembre 2026.
- Le consommateur a reçu la livraison le 19 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0205

**Texte**

Le 31 octobre 2026, Inaya commande un casque audio sur le site internet d'un magasin de matériel audio. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 10 novembre 2026. Le 25 novembre 2026, Inaya écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : commande en ligne, le 31 octobre 2026.
- Le consommateur a reçu la livraison le 10 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0206

**Texte**

Le 21 octobre 2026, Yvette reçoit l'appel d'une conseillère d'une agence de location de vacances, qui l'invite à passer à l'agence. À la suite de cet appel, elle s'y rend et y réserve le jour même une semaine dans un gîte. Le contrat est payant. Le séjour doit commencer le 12 novembre 2026, date fixée à la réservation. Avant la signature, la conseillère lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 22 octobre 2026, Yvette écrit à l'agence pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une semaine dans un gîte.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 21 octobre 2026.
- Le service doit être fourni le 12 novembre 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0207

**Texte**

Le 24 mars 2026, Sébastien marche dans une rue commerçante quand une vendeuse d'une boutique de décoration l'aborde et lui présente un tapis de salon. Juste après, il la suit dans la boutique et y signe l'achat. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 29 mars 2026. Le 12 avril 2026, Sébastien écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 24 mars 2026.
- Le consommateur a reçu la livraison le 29 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0208

**Texte**

Le 19 janvier 2026, un démonstrateur d'une marque d'outillage vient chez Firmin et lui vend, à son domicile, une perceuse. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse doit lui être livrée plus tard. Le 24 janvier 2026, alors que rien ne lui a encore été livré, Firmin écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 19 janvier 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0209

**Texte**

Le 13 novembre 2026, Aude entre de sa propre initiative dans une boutique de décoration, sans avoir été abordée ni appelée par personne, et y achète un tapis de salon. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 16 novembre 2026. Le 23 novembre 2026, Aude écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 13 novembre 2026.
- Le consommateur a reçu la livraison le 16 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0210

**Texte**

Le 15 septembre 2026, Rémy reçoit l'appel d'un vendeur d'un magasin d'électroménager, qui l'invite à venir voir un grille-pain. À la suite de cet appel, il se rend au magasin et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 16 septembre 2026. Le 30 septembre 2026, Rémy écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 15 septembre 2026.
- Le consommateur a reçu la livraison le 16 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0211

**Texte**

Le 2 juillet 2026, Fernande participe à une excursion en car organisée par un vendeur d'outillage pour présenter ses produits. Pendant la sortie, elle lui achète une perceuse. Avant qu'elle ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse doit lui être livrée plus tard. Le 5 juillet 2026, alors que rien ne lui a encore été livré, Fernande écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 2 juillet 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0212

**Texte**

Le 3 décembre 2026, Octave commande des pièces d'or sur le site internet d'un négociant en métaux précieux. Leur prix suit le cours de la bourse, un marché financier que le négociant ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les pièces lui sont livrées le 9 décembre 2026. Le 19 décembre 2026, Octave écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des pièces d'or au cours de la bourse.
- Comment le contrat a été conclu : commande en ligne, le 3 décembre 2026.
- Le consommateur a reçu la livraison le 9 décembre 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0213

**Texte**

Le 15 août 2026, Ludivine marche dans une rue commerçante quand un vendeur d'un magasin de bricolage l'aborde et lui présente une perceuse. Juste après, elle le suit dans le magasin et y signe l'achat. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat. La perceuse lui est livrée le 16 août 2026. Ludivine ne reçoit ces informations que plus tard, le 26 septembre 2026, par un courrier du magasin. Le 30 septembre 2026, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 15 août 2026.
- Le consommateur a reçu la livraison le 16 août 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 26 septembre 2026.
- Le consommateur écrit au professionnel le 30 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0214

**Texte**

Le 6 juin 2026, Adrien achète un livre numérique sur le site d'une librairie en ligne. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, il demande expressément à pouvoir lire le livre tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. La librairie ne lui envoie ensuite aucune confirmation de cet accord. Adrien commence à télécharger le livre le 6 juin 2026. Le 17 juin 2026, il écrit à la librairie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un livre numérique.
- Comment le contrat a été conclu : commande en ligne, le 6 juin 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 6 juin 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel ne lui a envoyé aucune confirmation de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0215

**Texte**

Le 15 avril 2026, Ghislaine réserve en ligne, sur le site d'un cabinet d'orientation, une séance de bilan de compétences. Le contrat est payant. La séance doit avoir lieu le 16 mai 2026, date fixée à la réservation. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 25 avril 2026, Ghislaine écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une séance de bilan de compétences fixée à une date précise.
- Comment le contrat a été conclu : commande en ligne, le 15 avril 2026.
- Le service doit être fourni le 16 mai 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0216

**Texte**

Le 4 février 2026, Corinne commande un grille-pain sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 12 février 2026. Le 27 février 2026, Corinne écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 4 février 2026.
- Le consommateur a reçu la livraison le 12 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0217

**Texte**

Le 12 avril 2026, Tanguy visite un salon de l'habitat, où le vendeur d'un magasin d'électroménager l'aborde à son stand et lui présente un aspirateur. Juste après, le même jour, il commande l'aspirateur en ligne, sur le site du magasin. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 21 avril 2026. Le 8 mai 2026, Tanguy écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 12 avril 2026.
- Le consommateur a reçu la livraison le 21 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0218

**Texte**

Le 20 novembre 2026, Maëlys commande une brosse à dents électrique sur le site internet d'une boutique de produits d'hygiène. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Maëlys la reçoit le 30 novembre 2026 et la laisse dans sa boîte : l'emballage scellé n'a pas été ouvert. Le 7 décembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée, restée fermée.
- Comment le contrat a été conclu : commande en ligne, le 20 novembre 2026.
- Le consommateur a reçu la livraison le 30 novembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 7 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0219

**Texte**

Le 24 janvier 2026, Georges commande du vin sur le site internet d'un caviste, avec une livraison sous huit jours. Le prix de ce vin suit les cours du marché du vin, que le caviste ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les bouteilles lui sont livrées le 26 janvier 2026. Le 27 janvier 2026, Georges écrit au caviste pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin livré sous huit jours, au prix lié au marché du vin.
- Comment le contrat a été conclu : commande en ligne, le 24 janvier 2026.
- Le consommateur a reçu la livraison le 26 janvier 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0220

**Texte**

Le 14 juillet 2026, un vendeur d'un magasin d'électroménager vient chez Lucette et lui vend, à son domicile, un téléviseur avec sa livraison et sa fixation au mur par un technicien. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le téléviseur est livré et fixé au mur le 16 juillet 2026. Le 14 septembre 2026, Lucette écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un téléviseur livré et fixé au mur.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 14 juillet 2026.
- Le consommateur a reçu la livraison le 16 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0221

**Texte**

Le 13 décembre 2026, Baptiste marche dans une rue commerçante quand un vendeur d'une boutique de randonnée l'aborde et lui présente un sac à dos. Juste après, il le suit dans la boutique et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 16 décembre 2026. Le 21 décembre 2026, Baptiste écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 13 décembre 2026.
- Le consommateur a reçu la livraison le 16 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0222

**Texte**

Le 29 août 2026, Fabien reçoit l'appel d'un vendeur d'une jardinerie, qui l'invite à venir voir une chaise de jardin. À la suite de cet appel, il se rend à la jardinerie et y signe l'achat le jour même. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat. La chaise lui est livrée le 3 septembre 2026. Fabien ne reçoit ces informations que plus tard, le 14 février 2027, par un courrier de la jardinerie. Le 31 mars 2027, il écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 29 août 2026.
- Le consommateur a reçu la livraison le 3 septembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 14 février 2027.
- Le consommateur écrit au professionnel le 31 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0223

**Texte**

Le 9 février 2026, Mathieu commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 11 février 2026. Le 25 février 2026, Mathieu écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 9 février 2026.
- Le consommateur a reçu la livraison le 11 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0224

**Texte**

Le 7 mai 2026, un vendeur d'un atelier d'impression vient chez Lou et lui vend, à son domicile, un t-shirt imprimé avec une photo qu'elle lui confie. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le t-shirt lui est livré le 12 mai 2026. Le 13 mai 2026, Lou écrit à l'atelier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un t-shirt imprimé avec la photo du client.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 7 mai 2026.
- Le consommateur a reçu la livraison le 12 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0225

**Texte**

Le 10 avril 2026, Héléna commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 17 avril 2026. Le 27 avril 2026, Héléna écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 10 avril 2026.
- Le consommateur a reçu la livraison le 17 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0226

**Texte**

Le 15 février 2026, Cédric commande sur le site internet d'un magasin d'électroménager un lave-linge, avec sa livraison et son installation par un technicien. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le lave-linge est livré et installé le 19 février 2026. Le 27 février 2026, Cédric écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un lave-linge livré et installé.
- Comment le contrat a été conclu : commande en ligne, le 15 février 2026.
- Le consommateur a reçu la livraison le 19 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0227

**Texte**

Le 31 janvier 2026, Nicolas marche dans une rue commerçante quand un vendeur d'une boutique de jeux l'aborde et lui présente un jeu vidéo vendu sous blister. Juste après, il le suit dans la boutique et y signe l'achat. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le jeu est livré sous scellé le 10 février 2026. Nicolas ne l'ouvre pas : l'emballage scellé n'a pas été ouvert. Le 18 février 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo sous blister, resté fermé.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 31 janvier 2026.
- Le consommateur a reçu la livraison le 10 février 2026.
- Le bien est livré sous scellé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0228

**Texte**

Le 5 décembre 2026, Micheline participe à une excursion en car organisée par un vendeur d'articles de cuisine pour présenter ses produits. Pendant la sortie, elle lui achète une poêle. Avant qu'elle ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 8 décembre 2026. Le 25 décembre 2026, Micheline écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 5 décembre 2026.
- Le consommateur a reçu la livraison le 8 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0229

**Texte**

Le 8 août 2026, Tom commande un casque audio sur le site internet d'un magasin de matériel audio. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 16 août 2026. Le 3 septembre 2026, Tom écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : commande en ligne, le 8 août 2026.
- Le consommateur a reçu la livraison le 16 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0230

**Texte**

Le 22 août 2026, Emmanuelle commande une couette sur le site internet d'un magasin de literie. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat. La couette lui est livrée le 26 août 2026. Emmanuelle ne reçoit ces informations que plus tard, le 12 mars 2027, par un courriel du magasin. Le 15 mars 2027, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 22 août 2026.
- Le consommateur a reçu la livraison le 26 août 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 12 mars 2027.
- Le consommateur écrit au professionnel le 15 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0231

**Texte**

Le 13 novembre 2026, Murielle marche dans une rue commerçante quand une vendeuse d'un magasin de literie l'aborde et lui présente une couette. Juste après, elle la suit dans le magasin et y signe l'achat. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette doit lui être livrée plus tard. Le 17 novembre 2026, alors que rien ne lui a encore été livré, Murielle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 13 novembre 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0232

**Texte**

Le 8 novembre 2026, Ambre commande un panier de fruits frais sur le site internet d'un primeur. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le panier lui est livré le 11 novembre 2026. Le 17 novembre 2026, Ambre écrit au primeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un panier de fruits frais.
- Comment le contrat a été conclu : commande en ligne, le 8 novembre 2026.
- Le consommateur a reçu la livraison le 11 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0233

**Texte**

Le 11 juillet 2026, Fanny commande un grille-pain sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le grille-pain lui est livré le 19 juillet 2026. Le 2 août 2026, Fanny écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 11 juillet 2026.
- Le consommateur a reçu la livraison le 19 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 2 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0234

**Texte**

Le 31 janvier 2026, Nathan entre de lui-même dans un magasin d'articles de cuisine, sans avoir été abordé ni appelé par personne, et y achète une poêle. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 6 février 2026. Le 13 février 2026, Nathan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 31 janvier 2026.
- Le consommateur a reçu la livraison le 6 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0235

**Texte**

Le 7 décembre 2026, Élodie commande un grille-pain sur le site internet d'un magasin d'électroménager. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat, et Élodie n'en recevra jamais par la suite. Le grille-pain lui est livré le 9 décembre 2026. Le 7 septembre 2027, Élodie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commande en ligne, le 7 décembre 2026.
- Le consommateur a reçu la livraison le 9 décembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 7 septembre 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0236

**Texte**

Le 24 mai 2026, Stanislas souscrit en ligne, sur le site d'un fournisseur d'énergie, un contrat de fourniture de gaz naturel pour sa maison. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 30 juin 2026, Stanislas écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de gaz naturel.
- Comment le contrat a été conclu : commande en ligne, le 24 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0237

**Texte**

Le 15 février 2026, Danielle reçoit l'appel d'un vendeur d'un magasin d'articles de cuisine, qui lui propose une poêle ; elle l'achète au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 16 février 2026. Le 1er mars 2026, Danielle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 15 février 2026.
- Le consommateur a reçu la livraison le 16 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0238

**Texte**

Le 15 février 2026, Apolline commande une brosse à dents électrique sur le site internet d'une boutique de produits d'hygiène. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Apolline la reçoit le 24 février 2026 et, après la livraison, ouvre l'emballage scellé. Le 28 février 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : commande en ligne, le 15 février 2026.
- Le consommateur a reçu la livraison le 24 février 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0239

**Texte**

Le 7 avril 2026, Kévin commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 11 avril 2026. Le 16 avril 2026, Kévin écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 7 avril 2026.
- Le consommateur a reçu la livraison le 11 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0240

**Texte**

Le 14 août 2026, Raymonde marche dans une rue commerçante quand un représentant d'un éditeur de presse l'aborde et lui présente un magazine de voyage. Juste après, elle le suit dans la boutique et y souscrit un abonnement d'un an à ce magazine. Avant la signature, le représentant lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit le premier numéro le 19 août 2026, et les suivants doivent arriver chaque mois. Le 28 août 2026, Raymonde écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement d'un an à un magazine.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 14 août 2026.
- Le consommateur a reçu la livraison le 19 août 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0241

**Texte**

Le 14 mars 2026, Joachim commande du café en grains sur le site internet d'un torréfacteur. Le prix de ce café suit les cours du marché du café, que le torréfacteur ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le café lui est livré le 22 mars 2026. Le 26 mars 2026, Joachim écrit au torréfacteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du café en grains au prix lié au marché du café.
- Comment le contrat a été conclu : commande en ligne, le 14 mars 2026.
- Le consommateur a reçu la livraison le 22 mars 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0242

**Texte**

Le 7 octobre 2026, Jérémy commande une perceuse sur le site internet d'un magasin de bricolage. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La perceuse lui est livrée le 17 octobre 2026. Le 27 octobre 2026, Jérémy écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une perceuse.
- Comment le contrat a été conclu : commande en ligne, le 7 octobre 2026.
- Le consommateur a reçu la livraison le 17 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0243

**Texte**

Le 8 juin 2026, Sylvain participe à une excursion en car organisée par un vendeur de matériel audio pour présenter ses produits. Pendant la sortie, il lui achète un casque audio. Avant qu'il ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le casque lui est livré le 9 juin 2026. Le 23 juin 2026, Sylvain écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 8 juin 2026.
- Le consommateur a reçu la livraison le 9 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0244

**Texte**

Le 23 août 2026, Capucine commande une lampe de bureau sur le site internet d'un magasin de luminaires. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 30 août 2026. Le 19 septembre 2026, Capucine écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : commande en ligne, le 23 août 2026.
- Le consommateur a reçu la livraison le 30 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0245

**Texte**

Le 14 octobre 2026, Mehdi commande un sac à dos sur le site internet d'une boutique de randonnée. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 20 octobre 2026. Le 27 novembre 2026, Mehdi écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commande en ligne, le 14 octobre 2026.
- Le consommateur a reçu la livraison le 20 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0246

**Texte**

Le 15 janvier 2026, Marcel reçoit l'appel d'un fournisseur de fioul, qui lui propose du fioul domestique ; il le commande au téléphone, pendant cet appel. Avant qu'il ne donne son accord, le fournisseur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 23 janvier 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 26 janvier 2026, Marcel écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 15 janvier 2026.
- Le consommateur a reçu la livraison le 23 janvier 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0247

**Texte**

Le 26 avril 2026, Claire entre de sa propre initiative dans une boutique de décoration, sans avoir été abordée ni appelée par personne, et y achète un tapis de salon. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 6 mai 2026. Le 10 mai 2026, Claire écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 26 avril 2026.
- Le consommateur a reçu la livraison le 6 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 10 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0248

**Texte**

Le 26 novembre 2026, Arthur entre de lui-même dans une boutique de randonnée, sans avoir été abordé ni appelé par personne, et y achète un sac à dos. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 4 décembre 2026. Le 13 décembre 2026, Arthur écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 26 novembre 2026.
- Le consommateur a reçu la livraison le 4 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0249

**Texte**

Le 19 octobre 2026, Rose marche dans une rue commerçante quand un vendeur d'un magasin d'électroménager l'aborde et lui présente un aspirateur. Juste après, elle le suit dans le magasin et y signe l'achat. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat. L'aspirateur lui est livré le 20 octobre 2026. Rose ne reçoit ces informations que plus tard, le 9 février 2027, par un courrier du magasin. Le 13 février 2027, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 19 octobre 2026.
- Le consommateur a reçu la livraison le 20 octobre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 9 février 2027.
- Le consommateur écrit au professionnel le 13 février 2027 pour renoncer au contrat.

**Écarts signalés** : aucun
