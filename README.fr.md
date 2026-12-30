# ns8-dolibarr

[English](README.md) · **Français** · [Español](README.es.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

L'ERP et CRM [Dolibarr](https://www.dolibarr.org/) pour [NethServer 8](https://github.com/NethServer/ns8-core).
Devis, factures, clients, stock, projets, demandes de congés, notes de frais, adhérents et bien
plus, dans une seule application web. Vous n'activez que les parties dont vous avez besoin.
Votre équipe se connecte avec les comptes du domaine utilisateur NS8.

```mermaid
flowchart LR
    B[Browser] -- "https://host/" --> T["Traefik :443"]
    subgraph NS8["NS8 node"]
        T --> A["dolibarr-app<br/>Apache + PHP"]
        A --- M[("mariadb-app")]
        A --- V[("documents<br/>custom")]
        C["timers<br/>cron 5 min, LDAP sync hourly"] --> A
    end
    A -- "LDAP login<br/>and user sync" --> L["NS8 user domain"]
    A -- "SMTP" --> S["Cluster smarthost"]
```

Le module exécute l'image officielle `dolibarr/dolibarr` avec une base de données MariaDB LTS
dans un seul pod rootless. Traefik le publie sur son propre nom d'hôte et redirige HTTP vers
HTTPS.

Les utilisateurs du domaine sont copiés dans Dolibarr toutes les heures et se connectent avec
leur mot de passe du domaine. Les membres d'un groupe du domaine deviennent administrateurs de
Dolibarr. Les emails passent par le smarthost du cluster. Les travaux planifiés s'exécutent
toutes les 5 minutes. La sauvegarde, la restauration, le clonage et la mise à niveau de la base
de données après une mise à jour sont pris en charge par le module.

## Documentation

- [Guide des modules](docs/fr/modules-guide.md) : les modules Dolibarr que vous pouvez activer,
  à qui ils s'adressent, et des sélections toutes prêtes pour un indépendant, un commerce, une
  société de services, une association, les RH ou un comptable. Commencez ici pour voir ce que
  Dolibarr sait faire.
- [Guide de l'administrateur](docs/fr/admin-guide.md) : installation, paramètres, utilisateurs
  et groupes, email, sauvegarde, mise à niveau, migration depuis NethServer 7, dépannage.
- [Guide de l'utilisateur](docs/fr/user-guide.md) : pour les personnes qui travaillent dans
  Dolibarr. Se connecter, s'y retrouver, les tâches courantes.
- [Architecture](docs/fr/architecture.md) : conteneurs, volumes, minuteries et actions.

## Démarrage rapide

```sh
add-module ghcr.io/stephdl/dolibarr:latest 1
```

La commande renvoie le nom de l'instance, par exemple `dolibarr1`. Remplissez ensuite la page
Paramètres, ou exécutez :

```sh
api-cli run module/dolibarr1/configure-module --data '{"host": "dolibarr.example.org", "lets_encrypt": false, "language": "fr_FR", "user_domain": "ad.example.org", "admin_group": "Domain Admins", "ldap_sync": true, "mail_from": "", "admin_password": "Choose,a-strong1"}'
```

Let's Encrypt exige pour `host` un nom de domaine public valide, qui pointe vers le nœud. Ne
mettez `lets_encrypt` à `true` que dans ce cas, sinon la demande de certificat échoue.

Le premier démarrage installe la base de données, cela prend environ deux minutes. Ouvrez
`https://dolibarr.example.org/` et connectez-vous en tant que `admin` avec le mot de passe que
vous avez choisi. Dolibarr demande le nom de la société et le pays. Activez ensuite vos
premiers modules avec le [guide des modules](docs/fr/modules-guide.md), et donnez des droits
aux utilisateurs du domaine.

## Limites connues

- Un utilisateur du domaine ne peut se connecter qu'après avoir été copié par la
  synchronisation. Elle s'exécute à chaque configuration et toutes les heures, ou avec le bouton
  « Synchroniser les utilisateurs maintenant ».
- Les utilisateurs synchronisés n'ont aucun droit. Attribuez des droits dans Dolibarr, par
  utilisateur ou par groupe Dolibarr.
- Les paramètres de langue, d'expéditeur, SMTP et LDAP sont écrits par le module. Une
  modification faite dans Dolibarr est perdue à la configuration suivante.
- L'assistant d'installation web est interdit d'accès. Le module installe et met à niveau la
  base de données lui-même.
- Le module Sites web permet de créer et de prévisualiser des sites, mais ce module ne peut pas
  les publier sur leur propre domaine. Il faudrait pour cela un hôte virtuel dédié sur le
  serveur web, qui n'est pas fourni.
- Un clone, ou une restauration à côté de sa source, a le même nom d'hôte que sa source.
  Supprimez l'un des deux, ou définissez un nouveau nom d'hôte sur l'un d'eux.
- Une restauration, un clonage et un déplacement désactivent Let's Encrypt. Réactivez-le dans
  les Paramètres.
- Sans le smarthost du cluster, Dolibarr n'envoie aucun email.

## Tests

Testez le module avec le script `test-module.sh` :

```sh
./test-module.sh <NODE_ADDR> ghcr.io/stephdl/dolibarr:latest
```

Les tests sont réalisés avec [Robot Framework](https://robotframework.org/).

## Traductions

L'interface est traduite en anglais, français, italien, allemand, espagnol, portugais,
portugais du Brésil et basque, dans `ui/public/i18n/<lang>/translation.json`. Ce README et les
pages de `docs/` sont traduits en français, espagnol, italien et allemand, dans
`README.<lang>.md` et `docs/<lang>/`.
