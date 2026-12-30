# Architecture

**English** · [Français](fr/architecture.md) · [Español](es/architecture.md) · [Italiano](it/architecture.md) · [Deutsch](de/architecture.md)

This page is for those who maintain the module or want to know how it works.

## Containers

One rootless pod, `dolibarr`, holds two containers:

- `dolibarr-app`: the official `dolibarr/dolibarr` image, Apache and PHP. The pod publishes its
  port 80 on `127.0.0.1` only, Traefik is the single way in.
- `mariadb-app`: the official `mariadb` image, on the LTS branch.

| Volume | Content |
| --- | --- |
| `mysql-data` | MariaDB data |
| `dolibarr-documents` | Generated and uploaded files, logs. Can sit on an additional disk |
| `dolibarr-custom` | Extra modules from the Dolistore or your own |

Two files from the module state are mounted read-only into `dolibarr-app`:
`ns8-conf.php`, run by the image before Apache starts, and `ns8-apache.conf`, which denies the
web install wizard.

## Settings

`dolibarr-apply-config.service` runs `imageroot/dolibarr/apply-config.php` inside the app
container. It writes the language, the sender, the smarthost and the LDAP settings into the
Dolibarr database, and turns on the Scheduled jobs module. It runs at every configuration, app
start, module update, smarthost change and user domain change. The LDAP bind values come from
`ldap.env`, written by `discover-ldap` before the app starts.

## Timers

| Unit | When | What |
| --- | --- | --- |
| `dolibarr-cron.timer` | every 5 minutes | `cron_run_jobs.php` with the instance cron key |
| `dolibarr-ldap-sync.timer` | hourly, when `ldap_sync` is on | `sync_users_ldap2dolibarr.php`, then the administrator flags |

## Actions

| Action | Purpose |
| --- | --- |
| `create-module` | Random database passwords and `instance_unique_id` in `secrets/` |
| `configure-module` | Checks, Traefik route, environment, admin password, user domain binding, start |
| `get-configuration` | Settings for the UI |
| `sync-users` | Domain users synchronization now |
| `restore-module` | Loads the database dump, then runs `configure-module` with the settings of the source, Let's Encrypt off |
| `clone-module` | Same `configure-module` run, for a clone and for a move |

`configure-module` accepts the host and the user domain already saved, without a check: a copy
may share the host of its source, and its domain may be missing. A new host used elsewhere, or a
new domain that is not in the cluster, is refused.

The `smarthost-changed` event applies the settings again. `dolibarr-domain-changed` handles
`user-domain-changed` and `service-ldap-changed`: an internal domain that comes back sends only
the second one. It binds the domain, waits for the LDAP proxy, and applies the settings only when
the LDAP settings are not the same.

`update-module.d` dumps the database, restarts the services and applies the settings. The
upgrade scripts of Dolibarr run once when the files are newer than the database.
Each major version is upgraded in turn: one run across several majors would skip the
migrations in between.

## Migration from NethServer 7

`ns7/dolibarr-export` runs on NS7 and packs the database, the documents, the custom modules and
`instance_unique_id` into one archive. `imageroot/bin/dolibarr-import-ns7` loads it into an
instance, keeps the id so the stored passwords stay readable, and upgrades the database. The
admin guide has the steps.
