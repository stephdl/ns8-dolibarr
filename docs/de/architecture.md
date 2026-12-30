# Architektur

[English](../architecture.md) · [Français](../fr/architecture.md) · [Español](../es/architecture.md) · [Italiano](../it/architecture.md) · **Deutsch**

Diese Seite ist für alle, die das Modul pflegen oder wissen möchten, wie es funktioniert.

## Container

Ein rootless Pod, `dolibarr`, enthält zwei Container:

- `dolibarr-app`: das offizielle Image `dolibarr/dolibarr`, Apache und PHP. Der Pod
  veröffentlicht seinen Port 80 nur auf `127.0.0.1`, Traefik ist der einzige Zugang.
- `mariadb-app`: das offizielle Image `mariadb`, auf dem LTS-Zweig.

| Volume | Inhalt |
| --- | --- |
| `mysql-data` | MariaDB-Daten |
| `dolibarr-documents` | Erzeugte und hochgeladene Dateien, Logs. Kann auf einer zusätzlichen Festplatte liegen |
| `dolibarr-custom` | Zusatzmodule aus dem Dolistore oder eigene Module |

Zwei Dateien aus dem State-Verzeichnis des Moduls werden schreibgeschützt in `dolibarr-app` eingehängt:
`ns8-conf.php`, das vom Image vor dem Start von Apache ausgeführt wird, und `ns8-apache.conf`,
das den Web-Installationsassistenten sperrt.

## Einstellungen

`dolibarr-apply-config.service` führt `imageroot/dolibarr/apply-config.php` im App-Container
aus. Der Dienst schreibt die Sprache, den Absender, den Smarthost und die LDAP-Einstellungen in die
Dolibarr-Datenbank und aktiviert das Modul Geplante Jobs. Er läuft bei jeder Konfiguration,
jedem App-Start, Modul-Update, jeder Änderung des Smarthosts und jeder Änderung der
Benutzerdomäne. Die LDAP-Bind-Werte stammen aus `ldap.env`, das `discover-ldap` vor dem Start
der App schreibt.

## Timer

| Unit | Wann | Was |
| --- | --- | --- |
| `dolibarr-cron.timer` | alle 5 Minuten | `cron_run_jobs.php` mit dem Cron-Schlüssel der Instanz |
| `dolibarr-ldap-sync.timer` | stündlich, wenn `ldap_sync` aktiviert ist | `sync_users_ldap2dolibarr.php`, dann die Administratorkennzeichen |

## Aktionen

| Aktion | Zweck |
| --- | --- |
| `create-module` | Zufällige Datenbankpasswörter und `instance_unique_id` in `secrets/` |
| `configure-module` | Prüfungen, Traefik-Route, Umgebung, admin-Passwort, Bindung der Benutzerdomäne, Start |
| `get-configuration` | Einstellungen für die Oberfläche |
| `sync-users` | Sofortige Synchronisierung der Domänenbenutzer |
| `restore-module` | Lädt den Datenbank-Dump und führt dann `configure-module` mit den Einstellungen der Quelle aus, Let's Encrypt aus |
| `clone-module` | Derselbe `configure-module`-Lauf, für das Klonen und für das Verschieben |

`configure-module` akzeptiert den bereits gespeicherten Host und die bereits gespeicherte
Benutzerdomäne ohne Prüfung: eine Kopie darf den Host ihrer Quelle teilen, und ihre Domäne
darf fehlen. Ein neuer Host, der anderswo verwendet wird, oder eine neue Domäne, die nicht im
Cluster ist, wird abgelehnt.

Das Ereignis `smarthost-changed` wendet die Einstellungen erneut an.
`dolibarr-domain-changed` behandelt `user-domain-changed` und `service-ldap-changed`: eine
interne Domäne, die zurückkehrt, sendet nur das zweite. Der Handler bindet die Domäne, wartet auf den
LDAP-Proxy und wendet die Einstellungen nur an, wenn die LDAP-Einstellungen nicht dieselben
sind.

`update-module.d` erstellt einen Dump der Datenbank, startet die Dienste neu und wendet die
Einstellungen an. Die Upgrade-Skripte von Dolibarr laufen einmal, wenn die Dateien neuer sind
als die Datenbank. Jede Hauptversion wird nacheinander aktualisiert: ein einziger Lauf über
mehrere Hauptversionen würde die Migrationen dazwischen überspringen.

## Migration von NethServer 7

`ns7/dolibarr-export` läuft auf NS7 und packt die Datenbank, die Dokumente, die eigenen Module
und `instance_unique_id` in ein Archiv. `imageroot/bin/dolibarr-import-ns7` lädt es in eine
Instanz, behält die ID, damit die gespeicherten Passwörter lesbar bleiben, und aktualisiert die
Datenbank. Die Schritte stehen im Administratorhandbuch.
