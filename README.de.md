# ns8-dolibarr

[English](README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · **Deutsch**

[Dolibarr](https://www.dolibarr.org/) ERP und CRM für [NethServer 8](https://github.com/NethServer/ns8-core).
Angebote, Rechnungen, Kunden, Lager, Projekte, Urlaubsanträge, Spesenabrechnungen, Mitglieder
und vieles mehr, in einer einzigen Webanwendung. Sie aktivieren nur die Teile, die Sie
brauchen. Ihr Team meldet sich mit den Konten der NS8-Benutzerdomäne an.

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

Das Modul führt das offizielle Image `dolibarr/dolibarr` mit einer MariaDB-LTS-Datenbank in
einem rootless Pod aus. Traefik veröffentlicht es unter einem eigenen Hostnamen und leitet
HTTP auf HTTPS um.

Die Domänenbenutzer werden jede Stunde nach Dolibarr kopiert und melden sich mit ihrem
Domänenpasswort an. Die Mitglieder einer Domänengruppe werden Dolibarr-Administratoren.
E-Mails gehen über den Smarthost des Clusters. Geplante Jobs laufen alle 5 Minuten. Backup,
Wiederherstellung, Klonen und Datenbank-Upgrades nach einem Update übernimmt das Modul.

## Dokumentation

- [Modulübersicht](docs/de/modules-guide.md): die Dolibarr-Module, die Sie aktivieren können,
  für wen sie gedacht sind und fertige Zusammenstellungen für Freiberufler, Ladengeschäfte,
  Dienstleister, Vereine, Personalverwaltung oder Buchhalter. Beginnen Sie hier, um zu sehen,
  was Dolibarr kann.
- [Administratorhandbuch](docs/de/admin-guide.md): Installation, Einstellungen, Benutzer und
  Gruppen, E-Mail, Backup, Upgrade, Migration von NethServer 7, Fehlerbehebung.
- [Benutzerhandbuch](docs/de/user-guide.md): für alle, die mit Dolibarr arbeiten. Anmelden,
  sich zurechtfinden, alltägliche Aufgaben.
- [Architektur](docs/de/architecture.md): Container, Volumes, Timer und Aktionen.

## Schnellstart

```sh
add-module ghcr.io/stephdl/dolibarr:latest 1
```

Die Ausgabe des Befehls liefert den Namen der Instanz, zum Beispiel `dolibarr1`. Füllen Sie
dann die Seite Einstellungen aus, oder:

```sh
api-cli run module/dolibarr1/configure-module --data '{"host": "dolibarr.example.org", "lets_encrypt": false, "language": "fr_FR", "user_domain": "ad.example.org", "admin_group": "Domain Admins", "ldap_sync": true, "mail_from": "", "admin_password": "Choose,a-strong1"}'
```

Let's Encrypt benötigt für `host` einen gültigen öffentlichen Domainnamen, der auf den Knoten
zeigt. Setzen Sie `lets_encrypt` nur dann auf `true`, sonst schlägt die Zertifikatsanforderung
fehl.

Beim ersten Start wird die Datenbank installiert, das dauert etwa zwei Minuten. Öffnen Sie
`https://dolibarr.example.org/` und melden Sie sich als `admin` mit dem gewählten Passwort an.
Dolibarr fragt nach dem Firmennamen und dem Land. Aktivieren Sie dann Ihre ersten Module mit
der [Modulübersicht](docs/de/modules-guide.md) und vergeben Sie Rechte an die
Domänenbenutzer.

## Bekannte Einschränkungen

- Ein Domänenbenutzer kann sich erst anmelden, nachdem die Synchronisierung ihn kopiert hat.
  Sie läuft bei jeder Konfiguration und jede Stunde, oder über die Schaltfläche
  "Benutzer jetzt synchronisieren".
- Synchronisierte Benutzer erhalten keine Rechte. Vergeben Sie diese in Dolibarr, pro
  Benutzer oder pro Dolibarr-Gruppe.
- Die Einstellungen für Sprache, Absender, SMTP und LDAP werden vom Modul geschrieben. Eine
  in Dolibarr vorgenommene Änderung geht bei der nächsten Konfiguration verloren.
- Der Web-Installationsassistent ist gesperrt. Das Modul installiert und aktualisiert die
  Datenbank selbst.
- Das Modul Websites kann Websites erstellen und in der Vorschau anzeigen, aber dieses Modul
  kann sie nicht unter einer eigenen Domain veröffentlichen. Dafür wäre ein eigener virtueller
  Host im Webserver nötig, der nicht bereitgestellt wird.
- Ein Klon, oder eine Wiederherstellung neben der Quelle, hat denselben Hostnamen wie die
  Quelle. Entfernen Sie eine der beiden Instanzen, oder vergeben Sie einer von ihnen einen
  neuen Hostnamen.
- Eine Wiederherstellung, ein Klon und eine Verschiebung deaktivieren Let's Encrypt.
  Aktivieren Sie es in den Einstellungen wieder.
- Ohne den Smarthost des Clusters sendet Dolibarr überhaupt keine E-Mails.

## Tests

Testen Sie das Modul mit dem Skript `test-module.sh`:

```sh
./test-module.sh <NODE_ADDR> ghcr.io/stephdl/dolibarr:latest
```

Die Tests basieren auf [Robot Framework](https://robotframework.org/).

## Übersetzungen

Die Oberfläche ist in folgende Sprachen übersetzt: Englisch, Französisch, Italienisch,
Deutsch, Spanisch, Portugiesisch, brasilianisches Portugiesisch und Baskisch, in
`ui/public/i18n/<lang>/translation.json`. Diese README und die Seiten in `docs/` sind ins
Französische, Spanische, Italienische und Deutsche übersetzt, in `README.<lang>.md` und
`docs/<lang>/`.
