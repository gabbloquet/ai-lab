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

Le 12 mai 2026, Lionel commande du vin sur le site internet d'un caviste, avec une livraison sous huit jours. Le prix de ce vin suit les cours du marché du vin, que le caviste ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les bouteilles lui sont livrées le 21 mai 2026. Le 22 mai 2026, Lionel écrit au caviste pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du vin livré sous huit jours, au prix lié au marché du vin.
- Comment le contrat a été conclu : commande en ligne, le 12 mai 2026.
- Le consommateur a reçu la livraison le 21 mai 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 mai 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0101

**Texte**

Le 29 janvier 2026, Pauline achète un livre numérique sur le site d'une librairie en ligne. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Pauline n'a encore ni téléchargé ni ouvert le livre. Le 26 mars 2026, elle écrit à la librairie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un livre numérique.
- Comment le contrat a été conclu : commande en ligne, le 29 janvier 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0102

**Texte**

Le 5 février 2026, Serge marche dans une rue commerçante quand un vendeur d'un magasin d'électroménager l'aborde et lui présente un lave-linge. Juste après, il le suit dans le magasin et y signe l'achat du lave-linge, avec sa livraison et son installation par un technicien. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le lave-linge est livré et installé le 10 février 2026. Le 20 avril 2026, Serge écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un lave-linge livré et installé.
- Comment le contrat a été conclu : signé en boutique juste après une sollicitation dans la rue, le 5 février 2026.
- Le consommateur a reçu la livraison le 10 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0103

**Texte**

Le 21 juillet 2026, Anaïs visite un salon du voyage, où le vendeur d'une boutique de randonnée l'aborde à son stand et lui présente un sac à dos. Juste après, le même jour, elle commande le sac en ligne, sur le site de la boutique. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 27 juillet 2026. Le 12 août 2026, Anaïs écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 21 juillet 2026.
- Le consommateur a reçu la livraison le 27 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0104

**Texte**

Le 17 août 2026, Tristan commande sur le site internet d'un atelier d'impression un t-shirt imprimé avec une photo qu'il envoie lui-même. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le t-shirt lui est livré le 26 août 2026. Le 4 septembre 2026, Tristan écrit à l'atelier pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un t-shirt imprimé avec la photo du client.
- Comment le contrat a été conclu : commande en ligne, le 17 août 2026.
- Le consommateur a reçu la livraison le 26 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0105

**Texte**

Le 7 juin 2026, Chantal visite un salon de la maison, où le vendeur d'un magasin d'électroménager l'aborde à son stand et lui montre un grille-pain. Juste après, le même jour, elle commande le grille-pain en ligne, sur le site du magasin. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Rien ne lui est encore livré quand, le 12 juin 2026, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un grille-pain.
- Comment le contrat a été conclu : commandé en ligne juste après une sollicitation sur un salon, le 7 juin 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0106

**Texte**

Le 28 mars 2026, Mathias reçoit l'appel d'une vendeuse d'une boutique de randonnée, qui l'invite à venir voir un sac à dos. À la suite de cet appel, il se rend à la boutique et y signe l'achat le jour même. Avant la signature, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le sac lui est livré le 30 mars 2026. Le 12 avril 2026, Mathias écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 28 mars 2026.
- Le consommateur a reçu la livraison le 30 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 12 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0107

**Texte**

Le 14 avril 2026, Robin commande un jeu vidéo vendu sous blister sur le site internet d'une boutique de jeux. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le jeu est livré sous scellé le 21 avril 2026. Robin ne l'ouvre pas : l'emballage scellé n'a pas été ouvert. Le 24 avril 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo sous blister, resté fermé.
- Comment le contrat a été conclu : commande en ligne, le 14 avril 2026.
- Le consommateur a reçu la livraison le 21 avril 2026.
- Le bien est livré sous scellé.
- L'emballage scellé n'a pas été ouvert.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0108

**Texte**

Le 26 juin 2026, un conseiller d'une plateforme de vidéo vient chez Huguette et lui vend, à son domicile, un film en téléchargement. Le contrat est payant. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Huguette n'a encore ni téléchargé ni regardé le film. Le 17 juillet 2026, elle écrit à la plateforme pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un film en téléchargement.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 26 juin 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 17 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0109

**Texte**

Le 19 mai 2026, Noël commande un bouquet de fleurs coupées sur le site internet d'un fleuriste. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le bouquet lui est livré le 28 mai 2026. Le 5 juin 2026, Noël écrit au fleuriste pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bouquet de fleurs coupées.
- Comment le contrat a été conclu : commande en ligne, le 19 mai 2026.
- Le consommateur a reçu la livraison le 28 mai 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0110

**Texte**

Le 8 octobre 2026, une vendeuse d'une entreprise de produits d'hygiène vient chez Josette et lui vend, à son domicile, une brosse à dents électrique. Avant la signature, elle lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle est livrée scellée pour des raisons d'hygiène : une fois ouverte, elle ne peut plus être renvoyée. Josette la reçoit le 12 octobre 2026 et, après la livraison, ouvre l'emballage scellé. Le 18 octobre 2026, elle écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une brosse à dents électrique scellée.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 8 octobre 2026.
- Le consommateur a reçu la livraison le 12 octobre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0111

**Texte**

Le 30 janvier 2026, Maxence commande un casque audio sur le site internet d'un magasin de matériel audio. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat. Le casque lui est livré le 9 février 2026. Maxence ne reçoit ces informations que plus tard, le 16 mai 2026, par un courriel du magasin. Le 11 juillet 2026, il écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un casque audio.
- Comment le contrat a été conclu : commande en ligne, le 30 janvier 2026.
- Le consommateur a reçu la livraison le 9 février 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 16 mai 2026.
- Le consommateur écrit au professionnel le 11 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0112

**Texte**

Le 8 juillet 2026, un vendeur d'un fournisseur de combustibles vient chez Armand et lui vend, à son domicile, des granulés de bois. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les granulés sont livrés le 14 juillet 2026 et versés dans le silo d'Armand, où ils se mélangent au stock déjà présent, sans pouvoir en être séparés. Le 18 juillet 2026, Armand écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des granulés de bois versés dans le silo.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 8 juillet 2026.
- Le consommateur a reçu la livraison le 14 juillet 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0113

**Texte**

Le 19 novembre 2026, Liam achète un jeu vidéo dématérialisé sur le site d'un éditeur de jeux. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Liam n'a encore ni téléchargé ni lancé le jeu. Le 22 décembre 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : commande en ligne, le 19 novembre 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0114

**Texte**

Le 12 août 2026, un vendeur d'une jardinerie vient chez Viviane et lui vend, à son domicile, une chaise de jardin. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 19 août 2026. Le 2 septembre 2026, Viviane écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 12 août 2026.
- Le consommateur a reçu la livraison le 19 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 2 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0115

**Texte**

Le 5 avril 2026, Michel achète en ligne, sur le site d'une maison de cognac, du cognac en vente anticipée. La livraison est prévue dans dix-huit mois, et rien n'est encore livré. Le prix suit les cours du marché des eaux-de-vie, que la maison ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 14 avril 2026, Michel écrit à la maison pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du cognac acheté en vente anticipée.
- Comment le contrat a été conclu : commande en ligne, le 5 avril 2026.
- La livraison est prévue dans dix-huit mois : rien n'est encore livré.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 avril 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0116

**Texte**

Le 21 novembre 2026, un conseiller d'une boutique informatique vient chez Gérald et lui vend, à son domicile, un logiciel en boîte. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le logiciel est livré sous scellé le 27 novembre 2026 et, après la livraison, Gérald ouvre l'emballage scellé. Le 28 novembre 2026, il écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un logiciel en boîte scellée.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 21 novembre 2026.
- Le consommateur a reçu la livraison le 27 novembre 2026.
- Le bien est livré sous scellé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 28 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0117

**Texte**

Le 2 août 2026, Céleste commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 4 août 2026. Le 18 août 2026, Céleste écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 2 août 2026.
- Le consommateur a reçu la livraison le 4 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0118

**Texte**

Le 30 août 2026, Raphaël commande une couette sur le site internet d'un magasin de literie. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 31 août 2026. Le 13 septembre 2026, Raphaël écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 30 août 2026.
- Le consommateur a reçu la livraison le 31 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0119

**Texte**

Le 16 août 2026, un représentant d'un éditeur de presse vient chez Paulette et lui vend, à son domicile, un abonnement d'un an à un magazine de cuisine. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Paulette reçoit le premier numéro le 20 août 2026, et les suivants doivent arriver chaque mois. Le 23 août 2026, elle écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un abonnement d'un an à un magazine.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 16 août 2026.
- Le consommateur a reçu la livraison le 20 août 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0120

**Texte**

Le 29 juin 2026, Gaspard achète en ligne, sur le site d'un éditeur de presse, un numéro d'un quotidien national, sans abonnement, à se faire livrer. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le journal lui est livré le 1er juillet 2026. Le 11 juillet 2026, Gaspard écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un quotidien acheté au numéro.
- Comment le contrat a été conclu : commande en ligne, le 29 juin 2026.
- Le consommateur a reçu la livraison le 1er juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0121

**Texte**

Le 10 juin 2026, un vendeur d'un fournisseur de combustibles vient chez Rolande et lui vend, à son domicile, des granulés de bois. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les granulés sont livrés le 16 juin 2026 et versés dans son silo, où ils se mélangent au stock déjà présent, sans pouvoir en être séparés. Le 22 août 2026, Rolande écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des granulés de bois versés dans le silo.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 10 juin 2026.
- Le consommateur a reçu la livraison le 16 juin 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 22 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0122

**Texte**

Le 2 février 2026, Samuel commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 7 février 2026. Le 24 février 2026, Samuel écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 2 février 2026.
- Le consommateur a reçu la livraison le 7 février 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 février 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0123

**Texte**

Le 11 septembre 2026, Lola commande une couette sur le site internet d'un magasin de literie. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La couette lui est livrée le 15 septembre 2026. Le 2 octobre 2026, Lola écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 11 septembre 2026.
- Le consommateur a reçu la livraison le 15 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 2 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0124

**Texte**

Le 7 juin 2026, Quentin commande un sac à dos sur le site internet d'une boutique de randonnée. Lors de la commande, la boutique ne lui donne aucune information sur la possibilité de renoncer au contrat, et Quentin n'en recevra jamais par la suite. Le sac lui est livré le 12 juin 2026. Le 26 août 2027, Quentin écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un sac à dos.
- Comment le contrat a été conclu : commande en ligne, le 7 juin 2026.
- Le consommateur a reçu la livraison le 12 juin 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur écrit au professionnel le 26 août 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0125

**Texte**

Le 5 décembre 2026, Iris commande un tapis de salon sur le site internet d'une boutique de décoration. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 6 décembre 2026. Le 18 décembre 2026, Iris écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : commande en ligne, le 5 décembre 2026.
- Le consommateur a reçu la livraison le 6 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0126

**Texte**

Le 2 octobre 2026, Gilles achète un livre numérique sur le site d'une librairie en ligne. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Gilles n'a encore ni téléchargé ni ouvert le livre. Le 29 octobre 2026, il écrit à la librairie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un livre numérique.
- Comment le contrat a été conclu : commande en ligne, le 2 octobre 2026.
- Le consommateur n'a encore ni téléchargé ni utilisé le contenu.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0127

**Texte**

Le 26 mars 2026, Albertine se rend d'elle-même à l'agence d'un fournisseur de fioul, sans avoir été abordée ni appelée par personne, et y commande du fioul domestique. Avant qu'elle ne signe, l'employé lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le fioul est livré le 28 mars 2026 et versé dans sa cuve, où il se mélange au fioul déjà présent, sans pouvoir en être séparé. Le 31 mars 2026, Albertine écrit au fournisseur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du fioul livré dans la cuve.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 26 mars 2026.
- Le consommateur a reçu la livraison le 28 mars 2026.
- Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 31 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0128

**Texte**

Le 5 janvier 2026, Étienne commande du café en grains sur le site internet d'un torréfacteur. Le prix de ce café suit les cours du marché du café, que le torréfacteur ne contrôle pas. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le café lui est livré le 11 janvier 2026. Le 20 janvier 2026, Étienne écrit au torréfacteur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : du café en grains au prix lié au marché du café.
- Comment le contrat a été conclu : commande en ligne, le 5 janvier 2026.
- Le consommateur a reçu la livraison le 11 janvier 2026.
- Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 20 janvier 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0129

**Texte**

Le 1er juin 2026, une maison de ventes organise une vente aux enchères publique de tableaux. Sans se rendre dans la salle, Hubert y participe par téléphone et porte la dernière enchère sur un tableau, qui lui est adjugé. Avant la vente, la maison lui a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Hubert reçoit le tableau le 4 juin 2026. Le 9 juin 2026, il écrit à la maison de ventes pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique.
- Comment le contrat a été conclu : enchère portée par téléphone, à distance, le 1er juin 2026.
- Le consommateur a reçu la livraison le 4 juin 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 9 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0130

**Texte**

Le 11 octobre 2026, Brigitte reçoit l'appel d'un vendeur d'une jardinerie, qui l'invite à venir voir une chaise de jardin. À la suite de cet appel, elle se rend à la jardinerie et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 15 octobre 2026. Le 30 octobre 2026, Brigitte écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 11 octobre 2026.
- Le consommateur a reçu la livraison le 15 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0131

**Texte**

Le 24 novembre 2026, Agathe souscrit en ligne, sur le site d'une entreprise de ménage, un contrat de ménage à domicile. Le contrat est payant. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, elle demande expressément que le ménage commence tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'elle perdra alors la possibilité de renoncer au contrat. Le ménage prévu est entièrement réalisé le 29 novembre 2026. Le 30 novembre 2026, Agathe écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un contrat de ménage à domicile.
- Comment le contrat a été conclu : commande en ligne, le 24 novembre 2026.
- Le service a été entièrement exécuté le 29 novembre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 30 novembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0132

**Texte**

Le 23 avril 2026, Fabrice reçoit l'appel d'un vendeur d'un magasin d'électroménager, qui lui propose une cuisinière avec sa livraison et son raccordement par un technicien ; il l'achète au téléphone, pendant cet appel. Avant qu'il ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La cuisinière est livrée et raccordée le 24 avril 2026. Le 4 juillet 2026, Fabrice écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une cuisinière livrée et raccordée.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 23 avril 2026.
- Le consommateur a reçu la livraison le 24 avril 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0133

**Texte**

Le 5 décembre 2026, Mathilde entre de sa propre initiative dans une jardinerie, sans avoir été abordée ni appelée par personne, et y achète une chaise de jardin. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 10 décembre 2026. Le 16 décembre 2026, Mathilde écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 5 décembre 2026.
- Le consommateur a reçu la livraison le 10 décembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0134

**Texte**

Le 20 octobre 2026, Zoé commande un maillot de bain sur le site internet d'une boutique de vêtements de plage. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le maillot est livré sous un emballage scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé. Zoé le reçoit le 25 octobre 2026 et, après la livraison, ouvre l'emballage scellé. Le 24 décembre 2026, elle écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un maillot de bain sous emballage scellé.
- Comment le contrat a été conclu : commande en ligne, le 20 octobre 2026.
- Le consommateur a reçu la livraison le 25 octobre 2026.
- Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut plus être renvoyé.
- Après la livraison, le consommateur a ouvert l'emballage scellé.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 24 décembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0135

**Texte**

Le 18 septembre 2026, un vendeur d'une boutique de décoration vient chez Alexis et lui vend, à son domicile, un tapis de salon. Avant la signature, il lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 23 septembre 2026. Le 6 octobre 2026, Alexis écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : vente au domicile du consommateur, le 18 septembre 2026.
- Le consommateur a reçu la livraison le 23 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 6 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0136

**Texte**

Le 16 octobre 2026, Charlotte commande une couette sur le site internet d'un magasin de literie. Lors de la commande, le magasin ne lui donne aucune information sur la possibilité de renoncer au contrat. La couette lui est livrée le 19 octobre 2026. Charlotte ne reçoit ces informations que plus tard, le 17 mars 2027, par un courriel du magasin. Le 23 mars 2027, elle écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une couette.
- Comment le contrat a été conclu : commande en ligne, le 16 octobre 2026.
- Le consommateur a reçu la livraison le 19 octobre 2026.
- À la conclusion, le professionnel n'a remis aucune information sur la possibilité de renoncer au contrat.
- Le consommateur a reçu ces informations plus tard, le 17 mars 2027.
- Le consommateur écrit au professionnel le 23 mars 2027 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0137

**Texte**

Le 3 juillet 2026, Valentin entre de lui-même dans un magasin d'articles de cuisine, sans avoir été abordé ni appelé par personne, et y achète une poêle. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La poêle lui est livrée le 9 juillet 2026. Le 18 juillet 2026, Valentin écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une poêle.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 3 juillet 2026.
- Le consommateur a reçu la livraison le 9 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0138

**Texte**

Le 24 septembre 2026, Solène souscrit sur le site internet d'une animalerie un abonnement de croquettes pour chat livrées chaque mois. Avant de valider, elle reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Elle reçoit la première livraison le 29 septembre 2026, et les suivantes doivent arriver chaque mois. Le 5 octobre 2026, Solène écrit à l'animalerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des croquettes pour chat livrées chaque mois.
- Comment le contrat a été conclu : commande en ligne, le 24 septembre 2026.
- Le consommateur a reçu la livraison le 29 septembre 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0139

**Texte**

Le 30 juin 2026, Dorian entre de sa propre initiative dans une boutique de décoration, sans avoir été abordé ni appelé par personne, et y achète un tapis de salon. Avant le paiement, la vendeuse lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 9 juillet 2026. Le 13 juillet 2026, Dorian écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 30 juin 2026.
- Le consommateur a reçu la livraison le 9 juillet 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0140

**Texte**

Le 29 septembre 2026, Nadine reçoit l'appel d'une consultante d'un cabinet d'orientation, qui lui propose un bilan de compétences ; elle l'accepte au téléphone, pendant cet appel. Le contrat est payant. Avant qu'elle ne donne son accord, la consultante lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant de donner son accord, Nadine demande expressément que le bilan commence tout de suite, sans attendre quatorze jours ; en revanche, elle ne reconnaît pas qu'elle perdrait alors la possibilité de renoncer au contrat. Le bilan est entièrement réalisé le 4 octobre 2026. Le 11 octobre 2026, Nadine écrit au cabinet pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un bilan de compétences.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 29 septembre 2026.
- Le service a été entièrement exécuté le 4 octobre 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il n'a pas reconnu qu'il perdrait la possibilité de renoncer au contrat.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 11 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0141

**Texte**

Le 23 mars 2026, Hervé entre de lui-même dans un magasin de luminaires, sans avoir été abordé ni appelé par personne, et y achète une lampe de bureau. Avant le paiement, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe lui est livrée le 24 mars 2026. Le 26 mars 2026, Hervé écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté en boutique, sans démarchage, le 23 mars 2026.
- Le consommateur a reçu la livraison le 24 mars 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 26 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0142

**Texte**

Le 4 mars 2026, Timéo achète un jeu vidéo dématérialisé sur le site d'un éditeur de jeux. Le contrat est payant. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Toujours avant la validation, il demande expressément à pouvoir jouer tout de suite, sans attendre quatorze jours, et reconnaît par écrit qu'il perdra alors la possibilité de renoncer au contrat. L'éditeur lui envoie une confirmation écrite de cet accord. Timéo commence à télécharger le jeu le 8 mars 2026. Le 14 mars 2026, il écrit à l'éditeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un jeu vidéo dématérialisé.
- Comment le contrat a été conclu : commande en ligne, le 4 mars 2026.
- Le consommateur a commencé à télécharger ou à utiliser le contenu le 8 mars 2026.
- Le contrat est payant.
- Avant la conclusion, le consommateur a demandé expressément que l'exécution commence tout de suite, sans attendre quatorze jours.
- Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat.
- Le professionnel lui a envoyé une confirmation écrite de cet accord.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 14 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0143

**Texte**

Le 28 septembre 2026, Bérénice reçoit l'appel d'un conseiller d'une entreprise de déménagement, qui l'invite à venir à l'agence. À la suite de cet appel, elle s'y rend et y signe le jour même un contrat de déménagement. Le contrat est payant. Le déménagement doit avoir lieu le 25 octobre 2026, date fixée à la réservation. Avant la signature, le conseiller lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le 4 octobre 2026, Bérénice écrit à l'entreprise pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un déménagement.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 28 septembre 2026.
- Le service doit être fourni le 25 octobre 2026, date fixée à la réservation.
- Le contrat est payant.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 4 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0144

**Texte**

Le 29 juin 2026, Raoul participe à une excursion en car organisée par un négociant en métaux précieux pour présenter ses produits. Pendant la sortie, il lui achète des pièces d'or. Leur prix suit le cours de la bourse, un marché financier que le négociant ne contrôle pas. Avant qu'il ne signe, le négociant lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Les pièces lui sont livrées le 4 juillet 2026. Le 16 juillet 2026, Raoul écrit au négociant pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des pièces d'or au cours de la bourse.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 29 juin 2026.
- Le consommateur a reçu la livraison le 4 juillet 2026.
- Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 16 juillet 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0145

**Texte**

Le 3 septembre 2026, Mélodie reçoit l'appel d'un vendeur d'une boutique de décoration, qui lui propose un tapis de salon ; elle l'achète au téléphone, pendant cet appel. Avant qu'elle ne donne son accord, le vendeur lui communique les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Le tapis lui est livré le 13 septembre 2026. Le 29 septembre 2026, Mélodie écrit à la boutique pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un tapis de salon.
- Comment le contrat a été conclu : conclu au téléphone, lors d'un appel du vendeur, le 3 septembre 2026.
- Le consommateur a reçu la livraison le 13 septembre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 29 septembre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0146

**Texte**

Le 30 septembre 2026, Yohan commande un aspirateur sur le site internet d'un magasin d'électroménager. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. L'aspirateur lui est livré le 8 octobre 2026. Le 23 octobre 2026, Yohan écrit au magasin pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : un aspirateur.
- Comment le contrat a été conclu : commande en ligne, le 30 septembre 2026.
- Le consommateur a reçu la livraison le 8 octobre 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 23 octobre 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0147

**Texte**

Le 28 juillet 2026, Ernest reçoit l'appel d'un vendeur d'une jardinerie, qui l'invite à venir voir une chaise de jardin. À la suite de cet appel, il se rend à la jardinerie et y signe l'achat le jour même. Avant la signature, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La chaise lui est livrée le 4 août 2026. Le 18 août 2026, Ernest écrit à la jardinerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une chaise de jardin.
- Comment le contrat a été conclu : signé en boutique à la suite d'un appel du vendeur, le 28 juillet 2026.
- Le consommateur a reçu la livraison le 4 août 2026.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 18 août 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0148

**Texte**

Le 28 février 2026, Suzanne participe à une excursion en car organisée par un vendeur de luminaires pour présenter ses produits. Pendant la sortie, elle lui achète une lampe de bureau. Avant qu'elle ne signe, le vendeur lui remet les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. La lampe doit lui être livrée plus tard. Le 5 mars 2026, alors que rien ne lui a encore été livré, Suzanne écrit au vendeur pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : une lampe de bureau.
- Comment le contrat a été conclu : acheté pendant une excursion organisée par le vendeur, le 28 février 2026.
- Rien n'est encore livré au moment de la demande.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 5 mars 2026 pour renoncer au contrat.

**Écarts signalés** : aucun

## Cas W0149

**Texte**

Le 10 juin 2026, Grégory souscrit sur le site internet d'une animalerie un abonnement de croquettes pour chat livrées chaque mois. Avant de valider, il reçoit les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type. Il reçoit la première livraison le 12 juin 2026, et les suivantes doivent arriver chaque mois. Le 13 juin 2026, Grégory écrit à l'animalerie pour renoncer au contrat.

**Faits à retrouver**

- Ce qui est vendu : des croquettes pour chat livrées chaque mois.
- Comment le contrat a été conclu : commande en ligne, le 10 juin 2026.
- Le consommateur a reçu la livraison le 12 juin 2026.
- Les livraisons continuent chaque mois.
- Avant la conclusion, le professionnel a remis les informations sur la possibilité de renoncer au contrat : conditions, délai, modalités et formulaire type.
- Le consommateur écrit au professionnel le 13 juin 2026 pour renoncer au contrat.

**Écarts signalés** : aucun
