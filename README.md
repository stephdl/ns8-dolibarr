# ns8-dolibarr

**English** · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

[Dolibarr](https://www.dolibarr.org/) ERP and CRM for [NethServer 8](https://github.com/NethServer/ns8-core).
Quotes, invoices, customers, stock, projects, leave requests, expense reports, members and much
more, in one web application. You turn on only the parts you need. Your team logs in with the
accounts of the NS8 user domain.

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

The module runs the official `dolibarr/dolibarr` image with a MariaDB LTS database in one
rootless pod. Traefik publishes it on its own host name and redirects HTTP to HTTPS.

Domain users are copied into Dolibarr every hour and log in with their domain password.
Members of one domain group become Dolibarr administrators. Mails go through the cluster
smarthost. Scheduled jobs run every 5 minutes. Backup, restore, clone and database upgrades
after an update are handled by the module.

## Documentation

- [Modules guide](docs/modules-guide.md): the Dolibarr modules you can turn on, who they are
  for, and ready-made sets for a freelancer, a shop, a service company, an association, HR or
  an accountant. Start here to see what Dolibarr can do.
- [Admin guide](docs/admin-guide.md): install, settings, users and groups, mail, backup,
  upgrade, migration from NethServer 7, troubleshooting.
- [User guide](docs/user-guide.md): for the people who work in Dolibarr. Log in, find your way,
  everyday tasks.
- [Architecture](docs/architecture.md): containers, volumes, timers and actions.

## Quick start

```sh
add-module ghcr.io/stephdl/dolibarr:latest 1
```

The output of the command returns the instance name, for example `dolibarr1`. Then fill in
the Settings page, or:

```sh
api-cli run module/dolibarr1/configure-module --data '{"host": "dolibarr.example.org", "lets_encrypt": false, "language": "fr_FR", "user_domain": "ad.example.org", "admin_group": "Domain Admins", "ldap_sync": true, "mail_from": "", "admin_password": "Choose,a-strong1"}'
```

Let's Encrypt needs a valid public domain name for `host`, pointing to the node. Set
`lets_encrypt` to `true` only then, or the certificate request fails.

The first start installs the database, it takes about two minutes. Open
`https://dolibarr.example.org/` and log in as `admin` with the password you chose. Dolibarr
asks for the company name and country. Then turn on your first modules with the
[modules guide](docs/modules-guide.md), and give rights to the domain users.

## Known limits

- A domain user can log in only after the synchronization has copied them. It runs at each
  configuration and every hour, or from the "Synchronize users now" button.
- Synchronized users get no rights. Give them in Dolibarr, per user or per Dolibarr group.
- The language, sender, SMTP and LDAP settings are written by the module. A change made in
  Dolibarr is lost at the next configuration.
- The web install wizard is denied. The module installs and upgrades the database itself.
- The Websites module can create and preview sites, but this module cannot publish them on their
  own domain. That needs a dedicated web server virtual host, which is not provided.
- A clone, or a restore next to its source, has the same host name as its source. Remove one of
  them, or set a new host name on one of them.
- A restore, a clone and a move turn Let's Encrypt off. Turn it on again in Settings.
- Without the cluster smarthost, Dolibarr sends no mail at all.

## Testing

Test the module using the `test-module.sh` script:

```sh
./test-module.sh <NODE_ADDR> ghcr.io/stephdl/dolibarr:latest
```

The tests are made using [Robot Framework](https://robotframework.org/).

## Translations

The UI is translated in English, French, Italian, German, Spanish, Portuguese, Brazilian
Portuguese and Basque, in `ui/public/i18n/<lang>/translation.json`. This README and the pages
of `docs/` are translated in French, Spanish, Italian and German, in `README.<lang>.md` and `docs/<lang>/`.
