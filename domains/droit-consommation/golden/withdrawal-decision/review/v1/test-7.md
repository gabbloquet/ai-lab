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

## Cas W0300

**Texte**

Le 2 septembre 2026, un vendeur d'une boutique de vidéo vient chez Gilberte et lui vend, à son domicile, un coffret de films. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le coffret est livré sous scellé, dans un film plastique, le 4 septembre 2026, et Gilberte ouvre l'emballage scellé après la livraison. Le 9 septembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un coffret de films sous film plastique.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 2 septembre 2026.
- Le consommateur a reçu la livraison le 4 septembre 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0301

**Texte**

Le 19 mai 2026, Thierry reçoit l'appel d'un vendeur d'un magasin d'électroménager, qui l'invite à venir voir une cuisinière. À la suite de cet appel, il se rend au magasin et y signe le jour même l'achat de la cuisinière, avec sa livraison et son raccordement par un technicien. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La cuisinière est livrée et raccordée le 25 mai 2026. Le 2 juin 2026, Thierry écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une cuisinière livrée et raccordée.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 19 mai 2026.
- Le consommateur a reçu la livraison le 25 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 2 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0302

**Texte**

Le 10 avril 2026, Ilyès commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 13 avril 2026. Le 27 avril 2026, Ilyès écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 10 avril 2026.
- Le consommateur a reçu la livraison le 13 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0303

**Texte**

Le 24 novembre 2026, Norbert commande une chaise de jardin sur le site internet d'une jardinerie. Lors de la commande, la jardinerie ne lui donne aucune information sur la possibilité de renoncer au contrat. La chaise lui est livrée le 3 décembre 2026. Norbert ne reçoit ces informations que plus tard, le 12 mai 2027, par un courriel de la jardinerie. Le 19 mai 2027, il écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 24 novembre 2026.
- Le consommateur a reçu la livraison le 3 décembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 12 mai 2027.
- Le consommateur écrit au professionnel le 19 mai 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0304

**Texte**

Le 18 septembre 2026, Yvonne commande un aspirateur sur le site internet d'un magasin d'électroménager. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat. L'aspirateur lui est livré le 24 septembre 2026. Yvonne ne reçoit ces informations que plus tard, le 6 mars 2027, par un courriel du magasin. Le 13 mars 2027, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 18 septembre 2026.
- Le consommateur a reçu la livraison le 24 septembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 6 mars 2027.
- Le consommateur écrit au professionnel le 13 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0305

**Texte**

Le 19 mars 2026, Maxime souscrit en ligne, sur le site d'un fournisseur d'énergie, un contrat de fourniture de gaz naturel. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 20 avril 2026, Maxime écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de gaz naturel.
- Comment le contrat a été conclu : commande en ligne, le 19 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0306

**Texte**

Le 9 octobre 2026, Chloé commande une chaise de jardin sur le site internet d'une jardinerie. Lors de la commande, la jardinerie ne lui donne aucune information sur la possibilité de renoncer au contrat, et Chloé n'en recevra jamais par la suite. La chaise lui est livrée le 17 octobre 2026. Le 28 avril 2027, Chloé écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 9 octobre 2026.
- Le consommateur a reçu la livraison le 17 octobre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 28 avril 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0307

**Texte**

Le 30 juin 2026, Ivan visite un salon de la maison, où le vendeur d'une boutique de décoration l'aborde à son stand et lui montre un tapis de salon. Juste après, le même jour, il commande le tapis en ligne, sur le site de la boutique. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 3 juillet 2026. Le 20 juillet 2026, Ivan écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 30 juin 2026.
- Le consommateur a reçu la livraison le 3 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0308

**Texte**

Le 15 mai 2026, Philippine achète en ligne, sur le site d'un éditeur de presse, un numéro d'un quotidien national, sans abonnement, à se faire livrer. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le journal lui est livré le 20 mai 2026. Le 30 mai 2026, Philippine écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un quotidien acheté au numéro.
- Comment le contrat a été conclu : commande en ligne, le 15 mai 2026.
- Le consommateur a reçu la livraison le 20 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0309

**Texte**

Le 11 septembre 2026, Octavie souscrit sur le site internet d'une maison de thé une box de thé livrée chaque mois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit la première box le 12 septembre 2026, et les suivantes doivent arriver chaque mois. Le 22 septembre 2026, Octavie écrit à la maison de thé pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une box de thé livrée chaque mois.
- Comment le contrat a été conclu : commande en ligne, le 11 septembre 2026.
- Le consommateur a reçu la livraison le 12 septembre 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0310

**Texte**

Le 19 novembre 2026, Kilian marche dans une rue commerçante quand un vendeur d'une boutique de jeux l'aborde et lui présente un jeu vidéo dématérialisé. Juste après, il le suit dans la boutique et y signe l'achat. Le contrat est payant. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Kilian n'a encore ni téléchargé ni lancé le jeu. Le 11 décembre 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 19 novembre 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0311

**Texte**

Le 4 décembre 2026, une vendeuse d'un magasin de literie vient chez Fernande et lui vend, à son domicile, une couette. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 7 décembre 2026. Le 15 décembre 2026, Fernande écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 4 décembre 2026.
- Le consommateur a reçu la livraison le 7 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0312

**Texte**

Le 6 janvier 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Edmond y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Edmond reçoit le tableau le 8 janvier 2026. Le 15 janvier 2026, il écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 6 janvier 2026.
- Le consommateur a reçu la livraison le 8 janvier 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0313

**Texte**

Le 27 novembre 2026, Viviane souscrit en ligne, sur le site d'une entreprise d'espaces verts, un contrat d'entretien de son jardin. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, elle demande expressément que les travaux commencent tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'elle perdra alors la possibilité de renoncer au contrat. L'entretien est entièrement réalisé le 30 novembre 2026. Le 1er décembre 2026, Viviane écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat d'entretien de jardin.
- Comment le contrat a été conclu : commande en ligne, le 27 novembre 2026.
- Le service a été entièrement exécuté le 30 novembre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0314

**Texte**

Le 24 octobre 2026, Louise commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 31 octobre 2026. Le 1er décembre 2026, Louise écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 24 octobre 2026.
- Le consommateur a reçu la livraison le 31 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 1er décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0315

**Texte**

Le 2 mars 2026, Hugo commande une chaise de jardin sur le site internet d'une jardinerie. Lors de la commande, la jardinerie ne lui donne aucune information sur la possibilité de renoncer au contrat, et Hugo n'en recevra jamais par la suite. La chaise lui est livrée le 10 mars 2026. Le 28 mai 2026, Hugo écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 2 mars 2026.
- Le consommateur a reçu la livraison le 10 mars 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 28 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0316

**Texte**

Le 28 septembre 2026, un conseiller d'un éditeur de logiciels vient chez Lucas et lui vend, à son domicile, un logiciel en téléchargement. Le contrat est payant. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de signer, Lucas demande expressément à pouvoir utiliser le logiciel tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. L'éditeur ne lui envoie ensuite aucune confirmation de cet accord. Lucas commence à télécharger le logiciel le 3 octobre 2026. Le 9 octobre 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en téléchargement.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 28 septembre 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 3 octobre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel ne lui a envoyé aucune confirmation de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0317

**Texte**

Le 21 mai 2026, Mathurin entre de lui-même dans une jardinerie, sans avoir été abordé ni appelé par personne, et y achète une chaise de jardin. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 29 mai 2026. Le 8 juin 2026, Mathurin écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 21 mai 2026.
- Le consommateur a reçu la livraison le 29 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 8 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0318

**Texte**

Le 3 juillet 2026, Sophie achète en ligne, sur le site d'un studio de yoga, un carnet de dix cours de yoga, sans date fixée. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 6 juillet 2026, Sophie écrit au studio pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un carnet de dix cours de yoga, sans date fixée.
- Comment le contrat a été conclu : commande en ligne, le 3 juillet 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 6 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0319

**Texte**

Le 9 novembre 2026, Titouan entre de lui-même dans une boutique de randonnée, sans avoir été abordé ni appelé par personne, et y achète un sac à dos. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 15 novembre 2026. Le 17 novembre 2026, Titouan écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 9 novembre 2026.
- Le consommateur a reçu la livraison le 15 novembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0320

**Texte**

Le 11 mai 2026, Honoré se rend de lui-même à l'agence d'un fournisseur de combustibles, sans avoir été abordé ni appelé par personne, et y commande des granulés de bois. Avant qu'il ne signe, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les granulés sont livrés le 13 mai 2026 et versés dans son silo, où ils se mélangent au stock déjà présent, sans pouvoir en être séparés. Le 15 mai 2026, Honoré écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des granulés de bois versés dans le silo.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 11 mai 2026.
- Le consommateur a reçu la livraison le 13 mai 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0321

**Texte**

Le 2 novembre 2026, Lise visite un salon du cinéma, où le représentant d'une plateforme de vidéo l'aborde à son stand et lui présente un film en téléchargement. Juste après, le même jour, elle achète le film en ligne, sur le site de la plateforme. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, elle demande expressément à pouvoir regarder le film tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'elle perdra alors la possibilité de renoncer au contrat. La plateforme lui envoie une confirmation écrite de cet accord. Lise commence à télécharger le film le 2 novembre 2026. Le 11 novembre 2026, elle écrit à la plateforme pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un film en téléchargement.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 2 novembre 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 2 novembre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0322

**Texte**

Le 29 novembre 2026, Andréa commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 7 décembre 2026. Le 11 décembre 2026, Andréa écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 29 novembre 2026.
- Le consommateur a reçu la livraison le 7 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0323

**Texte**

Le 4 mai 2026, Corentin réserve en ligne, sur le site d'une agence de location de voitures, une voiture pour un week-end. Le contrat est payant. La location doit commencer le 26 mai 2026, date fixée à la réservation. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 5 mai 2026, Corentin écrit à l'agence pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une location de voiture pour un week-end.
- Comment le contrat a été conclu : commande en ligne, le 4 mai 2026.
- Le service doit être fourni le 26 mai 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0324

**Texte**

Le 1er octobre 2026, Prisca entre de sa propre initiative dans une jardinerie, sans avoir été abordée ni appelée par personne, et y achète une chaise de jardin. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 11 octobre 2026. Le 13 octobre 2026, Prisca écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 1er octobre 2026.
- Le consommateur a reçu la livraison le 11 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0325

**Texte**

Le 5 novembre 2026, une vendeuse d'une entreprise de produits d'hygiène vient chez Mauricette et lui vend, à son domicile, une brosse à dents électrique. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Mauricette la reçoit le 14 novembre 2026 et la laisse dans sa boîte : l'emballage scellé n'a pas été ouvert. Le 15 novembre 2026, elle écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée, restée fermée.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 5 novembre 2026.
- Le consommateur a reçu la livraison le 14 novembre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 15 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0326

**Texte**

Le 25 avril 2026, Achille commande un lingot d'argent sur le site internet d'un négociant en métaux précieux. Son prix suit le cours du marché de l'argent métal, un marché financier que le négociant ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le lingot lui est livré le 3 mai 2026. Le 13 mai 2026, Achille écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un lingot d'argent au cours du marché.
- Comment le contrat a été conclu : commande en ligne, le 25 avril 2026.
- Le consommateur a reçu la livraison le 3 mai 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0327

**Texte**

Le 3 septembre 2026, un vendeur d'un atelier d'impression vient chez Tess et lui vend, à son domicile, un t-shirt imprimé avec une photo qu'elle lui confie. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le t-shirt lui est livré le 12 septembre 2026. Le 20 septembre 2026, Tess écrit à l'atelier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un t-shirt imprimé avec la photo du client.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 3 septembre 2026.
- Le consommateur a reçu la livraison le 12 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0328

**Texte**

Le 19 septembre 2026, un vendeur d'un magasin d'électroménager vient chez Gérard et lui vend, à son domicile, un aspirateur. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 21 septembre 2026. Le 6 octobre 2026, Gérard écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 19 septembre 2026.
- Le consommateur a reçu la livraison le 21 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 6 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0329

**Texte**

Le 5 juillet 2026, Ronan entre de lui-même dans un magasin de luminaires, sans avoir été abordé ni appelé par personne, et y achète une lampe de bureau. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 9 juillet 2026. Le 19 juillet 2026, Ronan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 5 juillet 2026.
- Le consommateur a reçu la livraison le 9 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0330

**Texte**

Le 12 août 2026, Célia commande une poêle sur le site internet d'un magasin d'articles de cuisine. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 17 août 2026. Le 26 août 2026, Célia écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 12 août 2026.
- Le consommateur a reçu la livraison le 17 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0331

**Texte**

Le 4 juillet 2026, Adrienne reçoit l'appel d'une vendeuse d'un magasin de literie, qui l'invite à venir voir une couette. À la suite de cet appel, elle se rend au magasin et y signe l'achat le jour même. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 13 juillet 2026. Le 30 juillet 2026, Adrienne écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 4 juillet 2026.
- Le consommateur a reçu la livraison le 13 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0332

**Texte**

Le 5 février 2026, Olivier visite un salon de la maison, où le vendeur d'une boutique de décoration l'aborde à son stand et lui montre un tapis de salon. Juste après, le même jour, il commande le tapis en ligne, sur le site de la boutique. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 12 février 2026. Le 25 février 2026, Olivier écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 5 février 2026.
- Le consommateur a reçu la livraison le 12 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 25 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0333

**Texte**

Le 5 novembre 2026, Anatole commande une poêle sur le site internet d'un magasin d'articles de cuisine. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat. La poêle lui est livrée le 9 novembre 2026. Anatole ne reçoit ces informations que plus tard, le 15 mai 2027, par un courriel du magasin. Le 8 juin 2027, il écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : commande en ligne, le 5 novembre 2026.
- Le consommateur a reçu la livraison le 9 novembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 15 mai 2027.
- Le consommateur écrit au professionnel le 8 juin 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0334

**Texte**

Le 10 août 2026, Patrice reçoit l'appel d'une cave à vin, qui l'invite à venir goûter un vin livré sous huit jours. À la suite de cet appel, il se rend à la cave et y signe l'achat le jour même. Le prix de ce vin suit les cours du marché du vin, que la cave ne contrôle pas. Avant la signature, le caviste lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les bouteilles lui sont livrées le 12 août 2026. Le 16 août 2026, Patrice écrit à la cave pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin livré sous huit jours, au prix lié au marché du vin.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 10 août 2026.
- Le consommateur a reçu la livraison le 12 août 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0335

**Texte**

Le 2 avril 2026, Aimé participe à une excursion en car organisée par le gestionnaire du réseau de chaleur de sa ville pour présenter ses offres. Pendant la sortie, il souscrit auprès de lui un abonnement au chauffage urbain. Avant qu'il ne signe, le gestionnaire lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 29 mai 2026, Aimé écrit au gestionnaire pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement au chauffage urbain.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 2 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0336

**Texte**

Le 13 septembre 2026, Annie reçoit l'appel d'un vendeur d'un magasin d'articles de cuisine, qui lui propose une poêle ; elle l'achète au téléphone, pendant cet appel. Le vendeur ne lui donne aucune information sur la possibilité de renoncer au contrat, et Annie n'en recevra jamais par la suite. La poêle lui est livrée le 20 septembre 2026. Le 23 juin 2027, Annie écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 13 septembre 2026.
- Le consommateur a reçu la livraison le 20 septembre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 23 juin 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0337

**Texte**

Le 6 juin 2026, une vendeuse d'une pâtisserie passe chez Aurélie et lui vend, à son domicile, un gâteau d'anniversaire. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le gâteau lui est livré le 8 juin 2026. Le 12 juin 2026, Aurélie écrit à la pâtisserie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un gâteau d'anniversaire.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 6 juin 2026.
- Le consommateur a reçu la livraison le 8 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0338

**Texte**

Le 7 juillet 2026, Elena commande un maillot de bain sur le site internet d'une boutique de vêtements de plage. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le maillot est livré sous un emballage scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé. Elena le reçoit le 11 juillet 2026 et, après la livraison, ouvre l'emballage scellé. Le 23 juillet 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un maillot de bain sous emballage scellé.
- Comment le contrat a été conclu : commande en ligne, le 7 juillet 2026.
- Le consommateur a reçu la livraison le 11 juillet 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0339

**Texte**

Le 22 avril 2026, un commercial d'un fournisseur de fioul vient chez Lucien et lui vend, à son domicile, du fioul domestique. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 26 avril 2026 et versé dans la cuve de Lucien, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 27 avril 2026, Lucien écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 22 avril 2026.
- Le consommateur a reçu la livraison le 26 avril 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 27 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0340

**Texte**

Le 12 avril 2026, Céline commande un bouquet de fleurs coupées sur le site internet d'un fleuriste. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le bouquet lui est livré le 21 avril 2026. Le 28 mai 2026, Céline écrit au fleuriste pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bouquet de fleurs coupées.
- Comment le contrat a été conclu : commande en ligne, le 12 avril 2026.
- Le consommateur a reçu la livraison le 21 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0341

**Texte**

Le 8 février 2026, Juliette reçoit l'appel d'un vendeur d'un magasin de literie, qui lui propose une couette ; elle l'achète au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 16 février 2026. Le 18 février 2026, Juliette écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 8 février 2026.
- Le consommateur a reçu la livraison le 16 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0342

**Texte**

Le 23 juin 2026, Dimitri achète du vin en primeur sur le site internet d'une maison de négoce. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché du vin, que la maison ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 24 juin 2026, Dimitri écrit à la maison de négoce pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin acheté en primeur.
- Comment le contrat a été conclu : commande en ligne, le 23 juin 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0343

**Texte**

Le 18 mars 2026, Lucile commande une chaise de jardin sur le site internet d'une jardinerie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 22 mars 2026. Le 5 avril 2026, Lucile écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : commande en ligne, le 18 mars 2026.
- Le consommateur a reçu la livraison le 22 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0344

**Texte**

Le 4 février 2026, Kenzo reçoit l'appel d'une vendeuse d'une boutique de randonnée, qui l'invite à venir voir un sac à dos. À la suite de cet appel, il se rend à la boutique et y signe l'achat le jour même. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 5 février 2026. Le 21 février 2026, Kenzo écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 4 février 2026.
- Le consommateur a reçu la livraison le 5 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 21 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0345

**Texte**

Le 22 octobre 2026, Mathilde entre de sa propre initiative dans une boutique de randonnée, sans avoir été abordée ni appelée par personne, et y achète un sac à dos. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 24 octobre 2026. Le 3 novembre 2026, Mathilde écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 22 octobre 2026.
- Le consommateur a reçu la livraison le 24 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 3 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0346

**Texte**

Le 3 août 2026, Raphaël commande un logiciel en boîte sur le site internet d'une boutique informatique. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le logiciel est livré sous scellé le 12 août 2026 et, après la livraison, Raphaël ouvre l'emballage scellé. Le 19 août 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en boîte scellée.
- Comment le contrat a été conclu : commande en ligne, le 3 août 2026.
- Le consommateur a reçu la livraison le 12 août 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 19 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0347

**Texte**

Le 3 mars 2026, Delphine commande deux meubles sur le site internet d'un magasin d'ameublement, dans une même commande livrée en plusieurs fois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le premier meuble lui est livré le 6 mars 2026 ; le second, dernière livraison de la commande, arrive le 16 mars 2026. Le 20 mars 2026, Delphine écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : deux meubles d'une même commande, livrés séparément.
- Comment le contrat a été conclu : commande en ligne, le 3 mars 2026.
- Le consommateur a reçu la livraison le 6 mars 2026, puis le 16 mars 2026.
- C'est la dernière livraison de la commande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0348

**Texte**

Le 12 février 2026, Yann visite un salon des services à la personne, où la conseillère d'une entreprise de ménage l'aborde à son stand. Juste après, le même jour, il souscrit en ligne, sur le site de l'entreprise, un contrat de ménage à domicile. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 22 février 2026, Yann écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de ménage à domicile.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 12 février 2026.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0349

**Texte**

Le 7 mai 2026, une vendeuse d'un magasin de literie vient chez Jocelyne et lui vend, à son domicile, une couette. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 14 mai 2026. Le 26 mai 2026, Jocelyne écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 7 mai 2026.
- Le consommateur a reçu la livraison le 14 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
