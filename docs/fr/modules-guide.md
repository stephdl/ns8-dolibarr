# Guide des modules

[English](../modules-guide.md) · **Français** · [Español](../es/modules-guide.md) · [Italiano](../it/modules-guide.md) · [Deutsch](../de/modules-guide.md)

Dolibarr est composé de modules. Une instance neuve n'affiche que le module Utilisateurs &
Groupes et les outils de base. Vous activez ce dont vous avez besoin dans
**Accueil > Configuration > Modules / Applications**, avec un interrupteur par module. Vous
pouvez désactiver un module plus tard : ses données restent dans la base de données et
reviennent quand vous le réactivez.

Ce guide liste les modules de Dolibarr 24, regroupés par besoin, et indique à qui ils
s'adressent. Il se termine par des sélections toutes prêtes pour les profils courants.
Commencez petit. Deux ou trois modules suffisent pour débuter, et chacun ajoute des menus que
vos utilisateurs doivent apprendre.

## Modules gérés par le module NS8

N'y touchez pas, le module les configure pour vous :

- **Travaux planifiés** (Cron) est toujours activé. NS8 exécute les travaux à échéance toutes
  les 5 minutes.
- **Connexion LDAP** au domaine utilisateur NS8. Les paramètres LDAP sont réécrits à chaque
  configuration, une modification faite dans Dolibarr est donc perdue.
- **Email** passe par le smarthost du cluster. Même règle : configurez-le dans NS8, pas dans
  Dolibarr.

## Clients et ventes

| Module | À quoi il sert | Pour qui |
| --- | --- | --- |
| Tiers | Clients, prospects, fournisseurs et leurs contacts. Presque tous les autres modules en ont besoin. | Tout le monde |
| Propositions commerciales | Devis, envoyés en PDF, signés en ligne par le client. | Commerciaux, indépendants |
| Commandes | Commandes confirmées par le client, transformées en factures ou en expéditions. | Commerces, grossistes |
| Contrats/Abonnements | Contrats de service et abonnements récurrents, avec leurs dates de renouvellement. | Sociétés de services, support informatique |
| Interventions | Comptes rendus des travaux sur site, signés par le client. | Techniciens, maintenance |
| Expéditions | Bons de livraison et suivi des envois. | Commerces, grossistes |
| Gestionnaire de tickets | Centre d'assistance : demandes par email ou depuis une page publique, assignées à un agent. | Équipes support |
| Base de connaissance | Une base de réponses à réutiliser dans les tickets. | Équipes support |
| Gestion des partenariats | Suivre les partenaires ou les sponsors et leur cotisation annuelle. | Réseaux, associations |
| Marges | Marge sur chaque devis, commande et facture. | Dirigeants, commerciaux |

## Facturation et finances

| Module | À quoi il sert | Pour qui |
| --- | --- | --- |
| Factures et avoirs | Factures clients et avoirs, paiements, relances. | Tous ceux qui vendent |
| Banques et caisses | Comptes bancaires, caisses, rapprochement avec les relevés. | Comptables, dirigeants |
| Taxes et dépenses spéciales | TVA, charges sociales et fiscales, dividendes. | Comptables |
| Salaires | Enregistrer ce qui est versé à chaque salarié. Il ne calcule pas la paie. | Comptables, RH |
| Emprunts | Les emprunts et leur plan de remboursement. | Comptables |
| Dons | Dons reçus, avec reçus fiscaux. | Associations, fondations |
| Règlement par Prélèvement | Fichiers de prélèvement SEPA pour encaisser les factures clients. | Abonnements, associations |
| Paiement par virement bancaire | Fichiers de virement SEPA pour payer les fournisseurs ou les salaires. | Comptables |
| Comptabilité (simplifié) | Chiffre d'affaires et journaux établis à partir des factures. Pas de grand livre. | Indépendants, petites entreprises |
| Comptabilité (partie double) | Grand livre complet, balance, exports vers d'autres logiciels de comptabilité. | Comptables, entreprises avec un comptable en interne |
| Immobilisations | Les immobilisations et leur amortissement, liés au grand livre. | Comptables |
| Archives et journaux inaltérables | Journal chaîné, en lecture seule, des événements de vente. Certains pays l'exigent pour une caisse enregistreuse. | Commerces avec une caisse enregistreuse |
| Multi-devise | Prix et documents dans d'autres devises. | Export, import |
| PayPal, Stripe | Une page de paiement en ligne pour une facture ou une commande. | Vendeurs en ligne |

## Achats

| Module | À quoi il sert | Pour qui |
| --- | --- | --- |
| Fournisseurs | Gestion des achats : nécessaire pour les quatre suivants. | Acheteurs |
| Propositions commerciales fournisseurs | Demander un prix à plusieurs fournisseurs avant d'acheter. | Acheteurs |
| Commandes fournisseurs | Commandes envoyées aux fournisseurs, avec des étapes d'approbation. | Acheteurs |
| Facture fournisseur | Les factures des fournisseurs et leur paiement. | Comptables |
| Réceptions | Enregistrer ce qui arrive au titre d'une commande fournisseur. | Magasiniers |
| Incoterms | Conditions de livraison sur les documents internationaux. | Export, import |

## Produits, stock et production

| Module | À quoi il sert | Pour qui |
| --- | --- | --- |
| Produits | Catalogue de marchandises avec prix, poids et dimensions. | Commerces, grossistes, fabricants |
| Services | Catalogue de services avec prix et durée. | Sociétés de services, indépendants |
| Variantes de produits | Taille, couleur et autres déclinaisons d'un même produit. | Habillement, commerce de détail |
| Stock | Entrepôts, mouvements de stock, inventaire. | Commerces, entrepôts |
| Transfert de Stock Avancé | Fiches de transfert entre entrepôts. | Entrepôts multisites |
| Numéros de Lot/Série | Lots, numéros de série, dates de péremption. | Alimentaire, santé, électronique |
| Codes-barres | Codes-barres et QR codes sur les produits et les étiquettes. | Commerces, entrepôts |
| Nomenclatures (BOM) | De quoi un produit est composé. | Fabricants, ateliers |
| Ordres de fabrication (OF) | Planifier et suivre la production à partir d'une nomenclature. | Ateliers, petites usines |
| Postes de travail | Machines et centres de travail avec leur coût. | Ateliers |

## Projets et temps

| Module | À quoi il sert | Pour qui |
| --- | --- | --- |
| Projets ou Opportunités | Projets et tâches, temps consommé, opportunités. Tout devis ou facture peut être lié à un projet pour une vue complète. | Chefs de projet, agences, consultants |
| Événements/Agenda | Événements et réunions, et un historique automatique de ce qui s'est passé sur chaque fiche. | Tout le monde, surtout les commerciaux |
| Ressources | Salles, voitures, appareils réservés pour des événements. | Responsables de bureau |
| Organisation d'événements | Conférences : appel à interventions, inscription des participants et frais. | Organisateurs d'événements |

## Personnel et RH

| Module | À quoi il sert | Pour qui |
| --- | --- | --- |
| Utilisateurs & Groupes | Comptes, groupes, permissions, organigramme. NS8 crée les utilisateurs du domaine. | Administrateurs |
| Demandes de congés | Demander un congé, l'approuver, suivre les soldes. | Tous les salariés, RH |
| Notes de frais | Demandes de remboursement des déplacements et des repas, approbation, paiement. | Tous les salariés, comptables |
| GRH | Postes, compétences, entretiens annuels et leur comparaison. | RH, dirigeants |
| Recrutement | Offres d'emploi, candidats, entretiens. | RH |
| Adhérents | Les adhérents et leur cotisation annuelle, avec un formulaire d'inscription public. | Associations, clubs |

Les feuilles de temps font partie du module Projets. Dolibarr ne calcule pas la paie : il
enregistre ce que vous avez payé.

## Documents et communication

| Module | À quoi il sert | Pour qui |
| --- | --- | --- |
| GED | Tous les fichiers générés ou téléversés, classés par fiche, avec des liens de partage. | Tout le monde |
| Emailing | Campagnes d'emails vers les clients, les prospects ou les adhérents. | Marketing, associations |
| Notifications sur les événements métiers | Un email envoyé quand quelque chose se produit, comme une facture validée. | Dirigeants |
| Collecteur de courrier électronique | Lit une boîte mail en IMAP et classe les emails, ou crée des opportunités ou des tickets. | Équipes support, commerciaux |
| Sondage ou Vote | Sondages de dates et enquêtes, comme Doodle. | Tout le monde |
| Prise de rendez-vous en ligne | Une page publique pour prendre rendez-vous. Encore expérimental. | Indépendants, consultants |
| Portail Web | Un portail public pour les adhérents et les partenaires. | Associations, réseaux |
| Sites web | Un petit CMS. Il nécessite sa propre configuration de serveur web, que ce module NS8 ne fournit pas. | Webmasters |
| Point de vente (PdV TakePOS) | Caisse enregistreuse à écran tactile pour commerces, bars, restaurants. | Commerces, restaurants |
| Politique de confidentialité des données (RGPD) | Anonymiser ou supprimer les anciens contacts après un délai. | Délégués à la protection des données |

## Outils et connexions

| Module | À quoi il sert | Pour qui |
| --- | --- | --- |
| Libellés/Catégories | Classer les clients, les produits ou les adhérents par libellés. | Tout le monde |
| Imports de données et Exports de données | Charger des données depuis un tableur, exporter des listes. | Administrateurs, au démarrage |
| Workflow Inter-modules | Étapes automatiques, comme une facture créée quand une commande est expédiée. | Administrateurs |
| API / Web services (serveur REST) | Permet à d'autres logiciels de lire et d'écrire les données de Dolibarr. | Développeurs, intégrateurs |
| Webhook | Appelle un autre service quand une fiche change. | Développeurs, intégrateurs |
| ClickToDial | Appeler un contact depuis Dolibarr avec votre système téléphonique, comme NethVoice. | Commerciaux, support |
| WebDAV | Un partage WebDAV pour les fichiers. | Utilisateurs avancés |
| Impression en un clic | Impression en un clic sur une imprimante réseau. | Bureaux |
| Imprimantes de tickets | Imprimantes de tickets pour le point de vente. | Commerces |
| IA | Aide de l'IA pour rédiger des textes, avec un service d'IA externe de votre choix. | Tout le monde, si votre politique l'autorise |
| Module Builder | Créer votre propre module sans beaucoup de code. | Développeurs |
| Barre de débogage, Journaux et traces de Debug | Journaux techniques. Désactivez-les en production. | Développeurs |

Les modules marqués comme expérimentaux ou en cours de développement sont masqués par défaut.
Affichez-les avec **Configuration > Divers**, constante `MAIN_FEATURES_LEVEL` à `1` ou `2`.
Utilisez-les d'abord sur une instance de test.

## Sélections toutes prêtes

Choisissez la ligne qui vous ressemble, activez ces modules, puis ajoutez-en quand un besoin se
présente.

**Indépendant ou consultant.** Tiers, Services, Propositions commerciales, Factures et avoirs,
Banques et caisses, Comptabilité (simplifié), Projets, Agenda. Ajoutez Prise de rendez-vous en
ligne pour permettre aux clients de prendre rendez-vous.

**Petit commerce.** Tiers, Produits, Stock, Factures et avoirs, Banques et caisses, Point de
vente, Archives et journaux inaltérables, Codes-barres. Ajoutez Fournisseurs et Commandes
fournisseurs pour vous réapprovisionner.

**Société de services ou support informatique.** Tiers, Services, Propositions commerciales,
Contrats/Abonnements, Interventions, Gestionnaire de tickets, Base de connaissance,
Factures et avoirs, Projets, Agenda, Collecteur de courrier électronique. Ajoutez ClickToDial
avec NethVoice.

**Grossiste ou vendeur en ligne.** Tiers, Produits, Variantes de produits, Stock, Commandes,
Expéditions, Factures et avoirs, Fournisseurs, Commandes fournisseurs, Réceptions, Stripe ou
PayPal, Multi-devise.

**Atelier ou petite usine.** Produits, Stock, Numéros de Lot/Série, Nomenclatures (BOM), Ordres
de fabrication (OF), Postes de travail, Fournisseurs, Commandes fournisseurs, Réceptions,
Commandes.

**Association ou club.** Adhérents, Tiers, Dons, Factures et avoirs, Banques et caisses,
Règlement par Prélèvement, Emailing, Agenda, Organisation d'événements, Sondage ou Vote,
Portail Web.

**RH d'une petite entreprise.** Utilisateurs & Groupes, Demandes de congés, Notes de frais,
GRH, Recrutement, Salaires, Projets pour les feuilles de temps.

**Comptable en interne.** Factures et avoirs, Facture fournisseur, Banques et caisses, Taxes et
dépenses spéciales, Salaires, Emprunts, Immobilisations, Comptabilité (partie double),
Paiement par virement bancaire.

## Pour aller plus loin

Le [wiki Dolibarr](https://wiki.dolibarr.org/index.php/Modules) a une page par module.
Le [Dolistore](https://www.dolistore.com) vend des modules supplémentaires. Placez-les dans le
dossier `custom` : il est inclus dans la sauvegarde et survit aux mises à jour.
