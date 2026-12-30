# Architettura

[English](../architecture.md) · [Français](../fr/architecture.md) · [Español](../es/architecture.md) · **Italiano** · [Deutsch](../de/architecture.md)

Questa pagina è per chi mantiene il modulo o vuole sapere come funziona.

## Container

Un unico pod rootless, `dolibarr`, contiene due container:

- `dolibarr-app`: l'immagine ufficiale `dolibarr/dolibarr`, Apache e PHP. Il pod pubblica la sua
  porta 80 solo su `127.0.0.1`, Traefik è l'unica via di accesso.
- `mariadb-app`: l'immagine ufficiale `mariadb`, sul ramo LTS.

| Volume | Contenuto |
| --- | --- |
| `mysql-data` | Dati di MariaDB |
| `dolibarr-documents` | File generati e caricati, log. Può risiedere su un disco aggiuntivo |
| `dolibarr-custom` | Moduli aggiuntivi dal Dolistore o sviluppati in proprio |

Due file della directory state del modulo sono montati in sola lettura in `dolibarr-app`:
`ns8-conf.php`, eseguito dall'immagine prima dell'avvio di Apache, e `ns8-apache.conf`, che
blocca la procedura di installazione web.

## Impostazioni

`dolibarr-apply-config.service` esegue `imageroot/dolibarr/apply-config.php` nel container
dell'applicazione. Scrive la lingua, il mittente, lo smarthost e le impostazioni LDAP nel
database di Dolibarr e attiva il modulo Processi pianificati. Viene eseguito a ogni
configurazione, avvio dell'applicazione, aggiornamento del modulo, modifica dello smarthost e
modifica del dominio utenti. I valori di bind LDAP provengono da `ldap.env`, scritto da
`discover-ldap` prima dell'avvio dell'applicazione.

## Timer

| Unità | Quando | Cosa |
| --- | --- | --- |
| `dolibarr-cron.timer` | ogni 5 minuti | `cron_run_jobs.php` con la chiave cron dell'istanza |
| `dolibarr-ldap-sync.timer` | ogni ora, quando `ldap_sync` è attivo | `sync_users_ldap2dolibarr.php`, poi i flag di amministratore |

## Azioni

| Azione | Scopo |
| --- | --- |
| `create-module` | Password casuali del database e `instance_unique_id` in `secrets/` |
| `configure-module` | Controlli, rotta Traefik, ambiente, password di admin, collegamento al dominio utenti, avvio |
| `get-configuration` | Impostazioni per l'interfaccia |
| `sync-users` | Sincronizzazione immediata degli utenti del dominio |
| `restore-module` | Carica il dump del database, poi esegue `configure-module` con le impostazioni dell'originale, Let's Encrypt disattivato |
| `clone-module` | Stessa esecuzione di `configure-module`, per una clonazione e per uno spostamento |

`configure-module` accetta senza controlli l'host e il dominio utenti già salvati: una copia
può condividere l'host dell'originale, e il suo dominio può essere assente. Un nuovo host già
usato altrove, o un nuovo dominio che non è presente nel cluster, viene rifiutato.

L'evento `smarthost-changed` applica di nuovo le impostazioni. `dolibarr-domain-changed`
gestisce `user-domain-changed` e `service-ldap-changed`: un dominio interno che torna
disponibile invia solo il secondo. Collega il dominio, attende il proxy LDAP e applica le
impostazioni solo quando le impostazioni LDAP non sono le stesse.

`update-module.d` esegue il dump del database, riavvia i servizi e applica le impostazioni. Gli
script di aggiornamento di Dolibarr vengono eseguiti una sola volta quando i file sono più
recenti del database.
Le versioni principali vengono aggiornate una alla volta: un'unica esecuzione attraverso più versioni
principali salterebbe le migrazioni intermedie.

## Migrazione da NethServer 7

`ns7/dolibarr-export` viene eseguito su NS7 e raccoglie il database, i documenti, i moduli
personalizzati e `instance_unique_id` in un unico archivio.
`imageroot/bin/dolibarr-import-ns7` lo carica in un'istanza, conserva l'identificativo in modo
che le password salvate restino leggibili, e aggiorna il database. La guida per
l'amministratore descrive i passaggi.
