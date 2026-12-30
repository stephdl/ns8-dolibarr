# Guide de l'administrateur

[English](../admin-guide.md) · **Français** · [Español](../es/admin-guide.md) · [Italiano](../it/admin-guide.md) · [Deutsch](../de/admin-guide.md)

Ce guide s'adresse à l'administrateur NS8 qui installe et exploite Dolibarr. Pour choisir les
modules Dolibarr à activer, lisez le [guide des modules](modules-guide.md).

## Installation

Instanciez le module avec :

    add-module ghcr.io/stephdl/dolibarr:latest 1

La commande renvoie le nom de l'instance, par exemple `dolibarr1` :

    {"module_id": "dolibarr1", "image_name": "dolibarr", "image_url": "ghcr.io/stephdl/dolibarr:latest"}

Le volume `dolibarr-documents` peut être placé sur un disque supplémentaire à l'installation.

## Configuration

Remplissez la page Paramètres, ou lancez `configure-module` avec ces paramètres :

- `host` : nom de domaine complet de l'application
- `lets_encrypt` : demander un certificat Let's Encrypt (true/false)
- `language` : langue par défaut de Dolibarr, au choix `auto` (langue du navigateur), `en_US`,
  `en_GB`, `fr_FR`, `it_IT`, `de_DE`, `es_ES`, `pt_PT`, `pt_BR`, `eu_ES`, `nl_NL`
- `user_domain` : domaine utilisateur NS8 pour la connexion LDAP, vide pour les comptes locaux
  uniquement
- `admin_group` : groupe du domaine utilisateur dont les membres reçoivent l'indicateur
  d'administrateur Dolibarr, vide pour aucun
- `ldap_sync` : synchroniser les utilisateurs du domaine toutes les heures (true/false)
- `mail_from` : expéditeur des emails de Dolibarr, vide pour `noreply@<host>`
- `admin_password` : mot de passe du compte local `admin` de Dolibarr, au moins 8 caractères
  avec des minuscules, des majuscules, un chiffre et un symbole. Obligatoire à la première
  configuration, facultatif ensuite

```bash
api-cli run configure-module --agent module/dolibarr1 --data - <<EOF
{
  "host": "dolibarr.domain.com",
  "lets_encrypt": false,
  "language": "fr_FR",
  "user_domain": "ad.domain.com",
  "admin_group": "Domain Admins",
  "ldap_sync": true,
  "mail_from": "",
  "admin_password": "Choose,a-strong1"
}
EOF
```

Let's Encrypt exige pour `host` un nom de domaine public valide, qui pointe vers le nœud.

Le premier démarrage installe la base de données Dolibarr, cela prend environ deux minutes.
Dolibarr demande le nom de la société et le pays à la première connexion de `admin`.
L'assistant d'installation web est interdit d'accès : le module installe et met à niveau la
base de données en ligne de commande.

Le module écrit ses paramètres dans Dolibarr à chaque configuration, démarrage de
l'application, mise à jour du module, changement de smarthost et changement de domaine
utilisateur. Les paramètres écrits par le module (langue, expéditeur, SMTP, LDAP) sont écrasés
s'ils sont modifiés depuis l'interface de Dolibarr.

Affichez la configuration actuelle avec :

    api-cli run get-configuration --agent module/dolibarr1

## Utilisateurs et groupes

Dolibarr ne crée pas les utilisateurs à leur première connexion LDAP : un utilisateur du
domaine doit d'abord exister dans Dolibarr. Le module exécute le script Dolibarr
`sync_users_ldap2dolibarr.php` à chaque configuration, et toutes les heures avec `ldap_sync`
par l'unité utilisateur `dolibarr-ldap-sync.timer`. Il crée les utilisateurs manquants et met à
jour leur nom, tiré de `displayName`, et leur email. Les mots de passe ne sont jamais copiés :
le domaine les vérifie à chaque connexion. Les utilisateurs retirés du domaine restent dans
Dolibarr avec leur historique, et ne peuvent plus se connecter.

Le bouton "Synchroniser les utilisateurs maintenant" de la page Paramètres lance la
synchronisation immédiatement. En ligne de commande :

    api-cli run sync-users --agent module/dolibarr1

Les membres de `admin_group` reçoivent l'indicateur d'administrateur Dolibarr, les autres
utilisateurs du domaine le perdent. Si le domaine ne peut pas être lu, les indicateurs sont
conservés tels quels. Si le groupe n'existe pas dans le domaine, chaque utilisateur du domaine
perd l'indicateur et un avertissement est journalisé. Les comptes locaux de Dolibarr ne sont
jamais modifiés.

Un utilisateur synchronisé n'a encore aucun droit. Attribuez des droits dans Dolibarr, par
utilisateur ou avec un groupe Dolibarr, depuis **Utilisateurs & Groupes**.

L'authentification est `ldap,dolibarr` : le compte local `admin` fonctionne toujours, même
quand le domaine utilisateur est indisponible. Un utilisateur du domaine nommé `admin` n'est
jamais synchronisé et ne peut pas se connecter, il ne peut donc jamais ouvrir la session du
compte local.

## Email

Dolibarr utilise les paramètres du smarthost du cluster en mode SMTP. Quand le smarthost est
désactivé, le module supprime les paramètres SMTP qu'il a écrits, et un serveur SMTP défini à
la main dans Dolibarr est conservé. La commande SMTP EHLO utilise le nom d'hôte de Dolibarr.

L'image n'a pas de serveur de messagerie local. Sans le smarthost et sans serveur SMTP défini à
la main, le module désactive tous les emails de Dolibarr, sinon chaque envoi échouerait. Ils
reviennent quand le smarthost est de nouveau activé.

## Travaux planifiés

L'unité utilisateur `dolibarr-cron.timer` exécute `scripts/cron/cron_run_jobs.php` toutes les
5 minutes avec la clé cron de l'instance. Activez les travaux à exécuter depuis la page Travaux
planifiés de Dolibarr.

## Sauvegarde, restauration, clonage

La sauvegarde contient un export de la base de données, les secrets et les volumes
`dolibarr-documents` et `dolibarr-custom`. Les secrets comprennent `instance_unique_id`, qui
chiffre les mots de passe LDAP, SMTP et cron stockés dans la base de données : la restauration
et le clonage le conservent.

Une restauration, un clonage et un déplacement donnent une copie identique : même nom d'hôte,
paramètres, données et mots de passe. Un domaine utilisateur absent du cluster est conservé
aussi : seuls les comptes locaux se connectent jusqu'à son retour, puis Dolibarr est
reconfiguré sans aucune action de votre part.

Un clone, ou une restauration à côté d'un original en fonctionnement, partage avec lui le même
nom d'hôte, et l'un ou l'autre peut répondre. Les deux exécutent leurs travaux planifiés.
Supprimez l'un des deux, ou définissez un nouveau nom d'hôte sur l'un d'eux dans les
Paramètres.

Une restauration, un clonage et un déplacement désactivent Let's Encrypt, parce que le DNS peut
encore pointer vers l'ancien nœud. Réactivez-le dans les Paramètres quand le nom d'hôte pointe
vers le nouveau.

## Mise à niveau

Le point d'entrée de l'image ne met pas à niveau une base de données déjà installée. Après une
mise à jour de l'image, le module exporte la base de données dans
`state/dolibarr-before-update.sql`, redémarre les services, puis exécute une fois les scripts
de mise à niveau de Dolibarr si les fichiers sont plus récents que la base de données. Le
résultat est consigné dans le journal du module et dans `documents/ns8-upgrade.log`. Une
application arrêtée pendant la mise à jour exécute la mise à niveau à son prochain démarrage.

Renovate ouvre les PR de mise à jour des images. MariaDB reste sur la branche 12.3 LTS. Seuls
les tags Dolibarr de la forme `x.y.z` sont proposés, et les mises à niveau majeures ne sont pas
fusionnées automatiquement. La page À propos affiche la version de Dolibarr à côté de la
version du module.

## Migration depuis NethServer 7

L'outil de migration NS7 ne connaît pas nethserver-dolibarr, deux scripts déplacent donc les
données. Ils ont été testés de nethserver-dolibarr 17.0.2 vers Dolibarr 24.0.3.

Si Dolibarr utilise les utilisateurs NS7, migrez d'abord le fournisseur de comptes.
Dolibarr fait correspondre ses utilisateurs par identifiant, `uid` pour OpenLDAP et
`sAMAccountName` pour Active Directory.
NS7 utilisait `cn` avec Active Directory, qui a la même valeur pour les utilisateurs créés
depuis l'interface NS7.
Un utilisateur dont le `cn` diffère, par exemple un utilisateur créé avec des outils Windows,
apparaît comme un nouvel utilisateur Dolibarr.

Sur NS7, téléchargez et exécutez le script d'export.
Il écrit la base de données, les documents, les modules personnalisés et l'identifiant de
chiffrement dans `/root/dolibarr-ns7-export.tar.gz` :

    curl -fsSLo /root/dolibarr-export https://raw.githubusercontent.com/stephdl/ns8-dolibarr/main/ns7/dolibarr-export
    bash /root/dolibarr-export

Copiez l'archive sur le nœud NS8.
Installez le module et configurez-le depuis l'interface : nom d'hôte, domaine utilisateur et
les autres paramètres.
Trouvez l'identifiant du module, il est aussi affiché sur la page de l'application dans
l'interface :

    runagent -l | grep dolibarr

Importez ensuite l'archive, en remplaçant `dolibarr1` par l'identifiant du module :

    runagent -m dolibarr1 dolibarr-import-ns7 < dolibarr-ns7-export.tar.gz

L'import remplace la base de données et les fichiers, puis met à niveau la base de données une
version majeure à la fois.
Il refuse une instance qui contient déjà des tiers, des produits ou des projets, ajoutez
`--force` pour les remplacer.

Après l'import, le compte admin a son mot de passe NS7.
Définissez-en un nouveau depuis la page Paramètres, le module le demande.
Les modules de `custom` écrits pour PHP 7.3 peuvent échouer avec PHP 8, désactivez-les si une
page ne fonctionne plus.
L'archive contient toute la base de données en clair, supprimez-la sur les deux serveurs.

## Dépannage

Afficher l'environnement du module :

    runagent -m dolibarr1 env

Ouvrir un shell dans le conteneur Dolibarr :

    runagent -m dolibarr1 podman exec -ti dolibarr-app bash

Appliquer de nouveau les paramètres du module à Dolibarr :

    runagent -m dolibarr1 systemctl --user start dolibarr-apply-config.service

Lancer maintenant la synchronisation des utilisateurs du domaine :

    runagent -m dolibarr1 systemctl --user start dolibarr-ldap-sync.service

## Désinstallation

    remove-module --no-preserve dolibarr1
