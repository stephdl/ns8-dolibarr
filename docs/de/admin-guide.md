# Administratorhandbuch

[English](../admin-guide.md) · [Français](../fr/admin-guide.md) · [Español](../es/admin-guide.md) · [Italiano](../it/admin-guide.md) · **Deutsch**

Dieses Handbuch ist für den NS8-Administrator, der Dolibarr installiert und betreibt. Welche
Dolibarr-Module Sie aktivieren sollten, lesen Sie in der [Modulübersicht](modules-guide.md).

## Installation

Instanziieren Sie das Modul mit:

    add-module ghcr.io/stephdl/dolibarr:latest 1

Die Ausgabe des Befehls liefert den Namen der Instanz, zum Beispiel `dolibarr1`:

    {"module_id": "dolibarr1", "image_name": "dolibarr", "image_url": "ghcr.io/stephdl/dolibarr:latest"}

Das Volume `dolibarr-documents` kann bei der Installation auf eine zusätzliche Festplatte
gelegt werden.

## Konfiguration

Füllen Sie die Seite Einstellungen aus, oder starten Sie `configure-module` mit diesen
Parametern:

- `host`: vollqualifizierter Domainname der Anwendung
- `lets_encrypt`: ein Let's-Encrypt-Zertifikat anfordern (true/false)
- `language`: Standardsprache von Dolibarr, eine von `auto` (Sprache des Browsers), `en_US`,
  `en_GB`, `fr_FR`, `it_IT`, `de_DE`, `es_ES`, `pt_PT`, `pt_BR`, `eu_ES`, `nl_NL`
- `user_domain`: NS8-Benutzerdomäne für die LDAP-Anmeldung, leer für nur lokale Konten
- `admin_group`: Gruppe der Benutzerdomäne, deren Mitglieder das Dolibarr-Administratorkennzeichen
  erhalten, leer für keine
- `ldap_sync`: die Domänenbenutzer jede Stunde synchronisieren (true/false)
- `mail_from`: Absender der Dolibarr-E-Mails, leer für `noreply@<host>`
- `admin_password`: Passwort des lokalen Dolibarr-Kontos `admin`, mindestens 8 Zeichen mit
  Klein- und Großbuchstaben, einer Zahl und einem Sonderzeichen. Bei der ersten Konfiguration
  erforderlich, später optional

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

Let's Encrypt benötigt für `host` einen gültigen öffentlichen Domainnamen, der auf den Knoten
zeigt.

Beim ersten Start wird die Dolibarr-Datenbank installiert, das dauert etwa zwei Minuten.
Dolibarr fragt bei der ersten Anmeldung von `admin` nach dem Firmennamen und dem Land. Der
Web-Installationsassistent ist gesperrt: das Modul installiert und aktualisiert die Datenbank
über die Befehlszeile.

Das Modul schreibt seine Einstellungen bei jeder Konfiguration, jedem App-Start, Modul-Update,
jeder Änderung des Smarthosts und jeder Änderung der Benutzerdomäne nach Dolibarr. Vom Modul
geschriebene Einstellungen (Sprache, Absender, SMTP, LDAP) werden überschrieben, wenn sie in
der Dolibarr-Oberfläche geändert werden.

Rufen Sie die aktuelle Konfiguration ab mit:

    api-cli run get-configuration --agent module/dolibarr1

## Benutzer und Gruppen

Dolibarr legt Benutzer nicht bei ihrer ersten LDAP-Anmeldung an: ein Domänenbenutzer muss
zuerst in Dolibarr vorhanden sein. Das Modul führt das Dolibarr-Skript
`sync_users_ldap2dolibarr.php` bei jeder Konfiguration aus, und mit `ldap_sync` jede Stunde
über die Benutzer-Unit `dolibarr-ldap-sync.timer`. Es legt die fehlenden Benutzer an und
aktualisiert ihren Namen, aus `displayName` übernommen, und ihre E-Mail-Adresse. Passwörter
werden nie kopiert: die Domäne prüft sie bei jeder Anmeldung. Aus der Domäne entfernte
Benutzer bleiben mit ihrer Historie in Dolibarr und können sich nicht mehr anmelden.

Die Schaltfläche "Benutzer jetzt synchronisieren" auf der Seite Einstellungen führt die
Synchronisierung sofort aus. Über die Befehlszeile:

    api-cli run sync-users --agent module/dolibarr1

Die Mitglieder von `admin_group` erhalten das Dolibarr-Administratorkennzeichen, die anderen
Domänenbenutzer verlieren es. Wenn die Domäne nicht gelesen werden kann, bleiben die
Kennzeichen unverändert. Wenn die Gruppe in der Domäne nicht existiert, verliert jeder
Domänenbenutzer das Kennzeichen und eine Warnung wird protokolliert. Lokale Dolibarr-Konten
werden nie geändert.

Ein synchronisierter Benutzer hat noch keine Rechte. Vergeben Sie diese in Dolibarr, pro
Benutzer oder mit einer Dolibarr-Gruppe, unter **Benutzer und Gruppen**.

Die Authentifizierung ist `ldap,dolibarr`: das lokale Konto `admin` funktioniert immer, auch
wenn die Benutzerdomäne nicht verfügbar ist. Ein Domänenbenutzer namens `admin` wird nie
synchronisiert und kann sich nicht anmelden, er kann also nie die Sitzung des lokalen Kontos
öffnen.

## E-Mail

Dolibarr verwendet die Smarthost-Einstellungen des Clusters im SMTP-Modus. Wenn der Smarthost
deaktiviert ist, entfernt das Modul die von ihm geschriebenen SMTP-Einstellungen, und ein von
Hand in Dolibarr eingetragener SMTP-Server bleibt erhalten. Das SMTP-EHLO verwendet den
Hostnamen von Dolibarr.

Das Image hat keinen lokalen Mailserver. Ohne den Smarthost und ohne einen von Hand
eingetragenen SMTP-Server deaktiviert das Modul alle Dolibarr-E-Mails, sonst würde jeder
Versand fehlschlagen. Sie werden wieder aktiviert, wenn der Smarthost wieder eingeschaltet
wird.

## Geplante Jobs

Die Benutzer-Unit `dolibarr-cron.timer` führt alle 5 Minuten `scripts/cron/cron_run_jobs.php`
mit dem Cron-Schlüssel der Instanz aus. Aktivieren Sie die auszuführenden Jobs auf der
Dolibarr-Seite Geplante Jobs.

## Backup, Wiederherstellung, Klonen

Das Backup enthält einen Dump der Datenbank, die Secrets und die Volumes `dolibarr-documents`
und `dolibarr-custom`. Zu den Secrets gehört `instance_unique_id`, womit die in der Datenbank
gespeicherten LDAP-, SMTP- und Cron-Passwörter verschlüsselt werden: Wiederherstellung und
Klonen behalten sie bei.

Eine Wiederherstellung, ein Klon und eine Verschiebung ergeben eine identische Kopie:
gleicher Hostname, gleiche Einstellungen, Daten und Passwörter. Auch eine Benutzerdomäne, die
nicht im Cluster ist, bleibt erhalten: nur die lokalen Konten können sich anmelden, bis sie
zurückkehrt, dann wird Dolibarr erneut konfiguriert, ohne dass etwas zu tun ist.

Ein Klon, oder eine Wiederherstellung neben einem laufenden Original, teilt sich den
Hostnamen mit diesem, und jede der beiden Instanzen kann antworten. Beide führen ihre
geplanten Jobs aus. Entfernen Sie eine von ihnen, oder vergeben Sie in den Einstellungen
einer von ihnen einen neuen Hostnamen.

Eine Wiederherstellung, ein Klon und eine Verschiebung deaktivieren Let's Encrypt, weil der
DNS-Eintrag möglicherweise noch auf den alten Knoten zeigt. Aktivieren Sie es in den
Einstellungen wieder, wenn der Hostname auf den neuen Knoten zeigt.

## Upgrade

Der Entrypoint des Images aktualisiert keine bereits installierte Datenbank. Nach einem
Image-Update erstellt das Modul einen Dump der Datenbank nach
`state/dolibarr-before-update.sql`, startet die Dienste neu und führt dann die
Upgrade-Skripte von Dolibarr einmal aus, wenn die Dateien neuer sind als die Datenbank. Das
Ergebnis wird im Journal des Moduls und in `documents/ns8-upgrade.log` protokolliert. Eine
während des Updates gestoppte App führt das Upgrade beim nächsten Start aus.

Renovate öffnet die PRs für Image-Updates. MariaDB bleibt auf dem LTS-Zweig 12.3. Nur reine
`x.y.z`-Tags von Dolibarr werden vorgeschlagen, und Major-Upgrades werden nicht automatisch
gemergt. Die Seite Über zeigt die Dolibarr-Version neben der Modulversion.

## Migration von NethServer 7

Das NS7-Migrationswerkzeug kennt nethserver-dolibarr nicht, deshalb übertragen zwei Skripte
die Daten. Sie wurden von nethserver-dolibarr 17.0.2 auf Dolibarr 24.0.3 getestet.

Wenn Dolibarr die NS7-Benutzer verwendet, migrieren Sie zuerst den Account-Provider.
Dolibarr ordnet seine Benutzer über den Login zu, `uid` bei OpenLDAP und `sAMAccountName`
bei Active Directory.
NS7 verwendete bei Active Directory `cn`, was für die über die NS7-Oberfläche angelegten
Benutzer derselbe Wert ist.
Ein Benutzer, dessen `cn` abweicht, zum Beispiel ein mit Windows-Werkzeugen angelegter,
kommt als neuer Dolibarr-Benutzer zurück.

Laden Sie auf NS7 das Exportskript herunter und führen Sie es aus.
Es schreibt die Datenbank, die Dokumente, die eigenen Module und die Verschlüsselungs-ID nach
`/root/dolibarr-ns7-export.tar.gz`:

    curl -fsSLo /root/dolibarr-export https://raw.githubusercontent.com/stephdl/ns8-dolibarr/main/ns7/dolibarr-export
    bash /root/dolibarr-export

Kopieren Sie das Archiv auf den NS8-Knoten.
Installieren Sie das Modul und konfigurieren Sie es über die Oberfläche: Hostname,
Benutzerdomäne und die anderen Einstellungen.
Ermitteln Sie die Modul-ID, sie wird auch auf der App-Seite der Oberfläche angezeigt:

    runagent -l | grep dolibarr

Importieren Sie dann das Archiv und ersetzen Sie dabei `dolibarr1` durch die Modul-ID:

    runagent -m dolibarr1 dolibarr-import-ns7 < dolibarr-ns7-export.tar.gz

Der Import ersetzt die Datenbank und die Dateien und aktualisiert dann die Datenbank
Hauptversion für Hauptversion.
Er lehnt eine Instanz ab, die bereits Geschäftspartner, Produkte oder Projekte enthält, fügen
Sie `--force` hinzu, um sie zu ersetzen.

Nach dem Import hat das Konto admin sein NS7-Passwort.
Legen Sie auf der Seite Einstellungen ein neues fest, das Modul verlangt danach.
Module in `custom`, die für PHP 7.3 geschrieben wurden, können unter PHP 8 fehlschlagen,
deaktivieren Sie sie, wenn eine Seite nicht funktioniert.
Das Archiv enthält die gesamte Datenbank im Klartext, löschen Sie es auf beiden Servern.

## Fehlerbehebung

Die Umgebung des Moduls anzeigen:

    runagent -m dolibarr1 env

Eine Shell im Dolibarr-Container öffnen:

    runagent -m dolibarr1 podman exec -ti dolibarr-app bash

Die Moduleinstellungen erneut auf Dolibarr anwenden:

    runagent -m dolibarr1 systemctl --user start dolibarr-apply-config.service

Die Synchronisierung der Domänenbenutzer jetzt ausführen:

    runagent -m dolibarr1 systemctl --user start dolibarr-ldap-sync.service

## Deinstallation

    remove-module --no-preserve dolibarr1
