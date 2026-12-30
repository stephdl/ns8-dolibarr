# Architecture

[English](../architecture.md) · **Français** · [Español](../es/architecture.md) · [Italiano](../it/architecture.md) · [Deutsch](../de/architecture.md)

Cette page s'adresse à ceux qui maintiennent le module ou veulent savoir comment il fonctionne.

## Conteneurs

Un seul pod rootless, `dolibarr`, contient deux conteneurs :

- `dolibarr-app` : l'image officielle `dolibarr/dolibarr`, Apache et PHP. Le pod publie son
  port 80 sur `127.0.0.1` uniquement, Traefik est la seule voie d'accès.
- `mariadb-app` : l'image officielle `mariadb`, sur la branche LTS.

| Volume | Contenu |
| --- | --- |
| `mysql-data` | Données MariaDB |
| `dolibarr-documents` | Fichiers générés et téléversés, journaux. Peut être placé sur un disque supplémentaire |
| `dolibarr-custom` | Modules supplémentaires du Dolistore ou les vôtres |

Deux fichiers du répertoire state du module sont montés en lecture seule dans `dolibarr-app` :
`ns8-conf.php`, exécuté par l'image avant le démarrage d'Apache, et `ns8-apache.conf`, qui
interdit l'accès à l'assistant d'installation web.

## Paramètres

`dolibarr-apply-config.service` exécute `imageroot/dolibarr/apply-config.php` dans le conteneur
de l'application. Il écrit la langue, l'expéditeur, le smarthost et les paramètres LDAP dans la
base de données Dolibarr, et active le module Travaux planifiés. Il s'exécute à chaque
configuration, démarrage de l'application, mise à jour du module, changement de smarthost et
changement de domaine utilisateur. Les valeurs de liaison LDAP viennent de `ldap.env`, écrit
par `discover-ldap` avant le démarrage de l'application.

## Minuteries

| Unité | Quand | Quoi |
| --- | --- | --- |
| `dolibarr-cron.timer` | toutes les 5 minutes | `cron_run_jobs.php` avec la clé cron de l'instance |
| `dolibarr-ldap-sync.timer` | toutes les heures, quand `ldap_sync` est activé | `sync_users_ldap2dolibarr.php`, puis les indicateurs d'administrateur |

## Actions

| Action | Rôle |
| --- | --- |
| `create-module` | Mots de passe aléatoires de la base de données et `instance_unique_id` dans `secrets/` |
| `configure-module` | Vérifications, route Traefik, environnement, mot de passe admin, liaison au domaine utilisateur, démarrage |
| `get-configuration` | Paramètres pour l'interface |
| `sync-users` | Synchronisation immédiate des utilisateurs du domaine |
| `restore-module` | Charge l'export de la base de données, puis exécute `configure-module` avec les paramètres de la source, Let's Encrypt désactivé |
| `clone-module` | Même exécution de `configure-module`, pour un clonage et pour un déplacement |

`configure-module` accepte l'hôte et le domaine utilisateur déjà enregistrés, sans
vérification : une copie peut partager l'hôte de sa source, et son domaine peut être absent. Un
nouvel hôte utilisé ailleurs, ou un nouveau domaine qui n'est pas dans le cluster, est refusé.

L'événement `smarthost-changed` applique de nouveau les paramètres. `dolibarr-domain-changed`
traite `user-domain-changed` et `service-ldap-changed` : un domaine interne qui revient
n'envoie que le second. Il se lie au domaine, attend le proxy LDAP, et n'applique les
paramètres que si les paramètres LDAP ne sont plus les mêmes.

`update-module.d` exporte la base de données, redémarre les services et applique les
paramètres. Les scripts de mise à niveau de Dolibarr s'exécutent une fois quand les fichiers
sont plus récents que la base de données. Les versions majeures sont mises à niveau l'une
après l'autre : une seule exécution pour plusieurs versions sauterait les migrations
intermédiaires.

## Migration depuis NethServer 7

`ns7/dolibarr-export` s'exécute sur NS7 et regroupe la base de données, les documents, les
modules personnalisés et `instance_unique_id` dans une seule archive.
`imageroot/bin/dolibarr-import-ns7` la charge dans une instance, conserve l'identifiant pour
que les mots de passe enregistrés restent lisibles, et met à niveau la base de données. Le
guide de l'administrateur détaille les étapes.
