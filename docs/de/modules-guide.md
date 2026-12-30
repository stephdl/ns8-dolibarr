# Modulübersicht

[English](../modules-guide.md) · [Français](../fr/modules-guide.md) · [Español](../es/modules-guide.md) · [Italiano](../it/modules-guide.md) · **Deutsch**

Dolibarr besteht aus Modulen. Eine neue Instanz zeigt nur das Modul Benutzer und Gruppen und
die Basiswerkzeuge. Sie aktivieren, was Sie brauchen, unter
**Start > Einstellungen > Module/Anwendungen**, ein Schalter pro Modul. Sie können ein Modul
später deaktivieren: seine Daten bleiben in der Datenbank und sind wieder da, wenn Sie es
erneut aktivieren.

Diese Übersicht listet die Module von Dolibarr 24 nach Bedarf gruppiert auf und sagt, für wen
sie gedacht sind. Am Ende stehen fertige Zusammenstellungen für häufige Profile. Fangen Sie
klein an. Zwei oder drei Module reichen für den Anfang, und jedes fügt Menüs hinzu, die Ihre
Benutzer kennenlernen müssen.

## Vom NS8-Modul verwaltete Module

Lassen Sie diese unverändert, das Modul richtet sie für Sie ein:

- **Geplante Jobs** (Cron) ist immer aktiviert. NS8 führt die fälligen Jobs alle 5 Minuten aus.
- **LDAP-Anmeldung** an der NS8-Benutzerdomäne. Die LDAP-Einstellungen werden bei jeder
  Konfiguration erneut geschrieben, eine in Dolibarr vorgenommene Änderung geht also verloren.
- **E-Mail** läuft über den Smarthost des Clusters. Dieselbe Regel: Stellen Sie ihn in NS8
  ein, nicht in Dolibarr.

## Kunden und Vertrieb

| Modul | Was es tut | Für wen |
| --- | --- | --- |
| Geschäftspartner | Kunden, Interessenten, Lieferanten und ihre Kontakte. Fast jedes andere Modul benötigt es. | Alle |
| Angebote | Angebote, als PDF versendet, vom Kunden online unterschrieben. | Vertriebsmitarbeiter, Freiberufler |
| Kundenaufträge | Vom Kunden bestätigte Aufträge, die zu Rechnungen oder Lieferungen werden. | Läden, Großhändler |
| Verträge/Abonnements | Serviceverträge und wiederkehrende Abonnements mit ihren Verlängerungsterminen. | Dienstleister, IT-Support |
| Serviceaufträge | Arbeitsberichte für Einsätze vor Ort, vom Kunden unterschrieben. | Techniker, Wartung |
| Lieferungen | Lieferscheine und Versandverfolgung. | Läden, Großhändler |
| Tickets | Helpdesk: Anfragen per E-Mail oder über eine öffentliche Seite, einem Bearbeiter zugewiesen. | Supportteams |
| Wissensmanagement-System | Eine Sammlung von Antworten zur Wiederverwendung in Tickets. | Supportteams |
| Partnerschaften | Partner oder Sponsoren und ihren Jahresbeitrag verfolgen. | Netzwerke, Vereine |
| Gewinnspannen | Marge auf jedes Angebot, jeden Auftrag und jede Rechnung. | Führungskräfte, Vertriebsmitarbeiter |

## Abrechnung und Finanzen

| Modul | Was es tut | Für wen |
| --- | --- | --- |
| Rechnungen | Kundenrechnungen und Stornorechnungen, Zahlungen, Mahnungen. | Alle, die verkaufen |
| Banken &verbar; Kassen | Bankkonten, Kassen, Abgleich mit Kontoauszügen. | Buchhalter, Führungskräfte |
| Steuern & Sonderausgaben | Mehrwertsteuer, Sozial- und Steuerabgaben, Dividenden. | Buchhalter |
| Gehälter | Erfasst, was an jeden Mitarbeiter gezahlt wird. Es berechnet keine Lohnabrechnung. | Buchhalter, Personalabteilung |
| Darlehen | Darlehen und ihr Tilgungsplan. | Buchhalter |
| Spenden | Erhaltene Spenden, mit Spendenbescheinigungen. | Vereine, Stiftungen |
| Zahlungen per Lastschrifteinzug | SEPA-Lastschriftdateien zum Einzug von Kundenrechnungen. | Abonnements, Vereine |
| Zahlung per Überweisung | SEPA-Überweisungsdateien zur Bezahlung von Lieferanten oder Gehältern. | Buchhalter |
| Buchhaltung (vereinfacht) | Umsatz und Journale aus den Rechnungen. Kein Hauptbuch. | Freiberufler, kleine Unternehmen |
| Buchhaltung (erweitert) | Vollständiges Hauptbuch, Bilanz, Exporte in andere Buchhaltungssoftware. | Buchhalter, Unternehmen mit eigenem Buchhalter |
| Anlagenverwaltung | Anlagegüter und ihre Abschreibung, mit dem Hauptbuch verknüpft. | Buchhalter |
| Unveränderbare Logs und Archive | Verkettetes, schreibgeschütztes Protokoll der Verkaufsereignisse. Manche Länder verlangen es für eine Registrierkasse. | Läden mit Registrierkasse |
| Mehrere Währungen | Preise und Dokumente in anderen Währungen. | Export, Import |
| PayPal, Stripe | Eine Online-Zahlungsseite für eine Rechnung oder einen Auftrag. | Onlinehändler |

## Einkauf

| Modul | Was es tut | Für wen |
| --- | --- | --- |
| Lieferanten/Hersteller | Einkaufsverwaltung: für die nächsten vier erforderlich. | Einkäufer |
| Angebotsanforderung | Vor dem Kauf bei mehreren Lieferanten einen Preis anfragen. | Einkäufer |
| Lieferantenbestellungen | An Lieferanten gesendete Bestellungen, mit Genehmigungsschritten. | Einkäufer |
| Lieferantenrechnungen | Lieferantenrechnungen und ihre Bezahlung. | Buchhalter |
| Wareneingänge | Erfassen, was zu einer Lieferantenbestellung eintrifft. | Lagerpersonal |
| Incoterms | Lieferbedingungen auf internationalen Dokumenten. | Export, Import |

## Produkte, Lager und Fertigung

| Modul | Was es tut | Für wen |
| --- | --- | --- |
| Produkte | Warenkatalog mit Preisen, Gewicht und Größe. | Läden, Großhändler, Hersteller |
| Leistungen | Leistungskatalog mit Preisen und Dauer. | Dienstleister, Freiberufler |
| Produktvarianten | Größe, Farbe und andere Ausführungen eines Produkts. | Bekleidung, Einzelhandel |
| Lagerverwaltung | Lager, Lagerbewegungen, Inventur. | Läden, Lager |
| Erweiterte Umlagerung | Umlagerungsbelege zwischen Lagern. | Lager mit mehreren Standorten |
| Produktchargen und -Serien | Chargen, Seriennummern, Verfallsdaten. | Lebensmittel, Gesundheit, Elektronik |
| Barcodes | Barcodes und QR-Codes auf Produkten und Etiketten. | Läden, Lager |
| Stücklisten (BOM) | Woraus ein Produkt besteht. | Hersteller, Werkstätten |
| Fertigungsaufträge | Fertigung anhand einer Stückliste planen und verfolgen. | Werkstätten, kleine Fabriken |
| Arbeitsstationen | Maschinen und Arbeitsplätze mit ihren Kosten. | Werkstätten |

## Projekte und Zeit

| Modul | Was es tut | Für wen |
| --- | --- | --- |
| Projekt- und Aufgabenverwaltung | Projekte und Aufgaben, Zeitaufwand, Leads. Jedes Angebot oder jede Rechnung kann mit einem Projekt verknüpft werden, für den Gesamtüberblick. | Projektleiter, Agenturen, Berater |
| Agenda | Ereignisse und Termine, und eine automatische Historie dessen, was mit jedem Datensatz geschehen ist. | Alle, vor allem Vertriebsmitarbeiter |
| Ressourcen | Räume, Fahrzeuge, Geräte, die für Ereignisse gebucht werden. | Büroleiter |
| Veranstaltungsorganisation | Konferenzen: Aufruf für Vorträge, Teilnehmeranmeldung und Gebühren. | Veranstalter |

## Personal und HR

| Modul | Was es tut | Für wen |
| --- | --- | --- |
| Benutzer und Gruppen | Konten, Gruppen, Berechtigungen, Organigramm. NS8 erstellt die Domänenbenutzer. | Administratoren |
| Urlaubsanträge | Urlaub beantragen, genehmigen, Salden verfolgen. | Alle Mitarbeiter, Personalabteilung |
| Spesenabrechnungen | Erstattungsanträge für Reisen und Verpflegung, Genehmigung, Bezahlung. | Alle Mitarbeiter, Buchhalter |
| Personal | Stellen, Kompetenzen, jährliche Beurteilungen und ihr Vergleich. | Personalabteilung, Führungskräfte |
| Personalbeschaffung | Stellenangebote, Bewerber, Vorstellungsgespräche. | Personalabteilung |
| Mitglieder | Mitglieder und ihr Jahresbeitrag, mit einem öffentlichen Anmeldeformular. | Vereine, Clubs |

Stundenzettel sind Teil des Moduls Projekt- und Aufgabenverwaltung. Dolibarr berechnet keine Lohnabrechnung: es
erfasst, was Sie gezahlt haben.

## Dokumente und Kommunikation

| Modul | Was es tut | Für wen |
| --- | --- | --- |
| DMS/ECM | Jede erzeugte oder hochgeladene Datei, nach Datensatz sortiert, mit Freigabelinks. | Alle |
| E-Mail-Kampagnen | E-Mail-Kampagnen an Kunden, Interessenten oder Mitglieder. | Marketing, Vereine |
| Benachrichtigungen | Eine E-Mail, die gesendet wird, wenn etwas geschieht, etwa bei einer freigegebenen Rechnung. | Führungskräfte |
| eMail-Collector | Liest ein Postfach über IMAP und legt die E-Mails ab, oder erstellt Leads oder Tickets. | Supportteams, Vertriebsmitarbeiter |
| Umfrage und Terminfindung | Terminabstimmungen und Umfragen, wie Doodle. | Alle |
| Online-Terminvereinbarung | Eine öffentliche Seite zur Terminbuchung. Noch experimentell. | Freiberufler, Berater |
| Web-Portal | Ein öffentliches Portal für Mitglieder und Partner. | Vereine, Netzwerke |
| Websites | Ein kleines CMS. Es benötigt eine eigene Webserver-Einrichtung, die dieses NS8-Modul nicht bereitstellt. | Webmaster |
| Kassensystem TakePOS | Touchscreen-Kasse für Läden, Bars, Restaurants. | Läden, Restaurants |
| Datenschutzrichtlinien (DSGVO) | Alte Kontakte nach einer Frist anonymisieren oder löschen. | Datenschutzbeauftragte |

## Werkzeuge und Verbindungen

| Modul | Was es tut | Für wen |
| --- | --- | --- |
| Kategorien | Kunden, Produkte oder Mitglieder mit Schlagwörtern sortieren. | Alle |
| Datenimporte und Datenexporte | Daten aus einer Tabelle laden, Listen exportieren. | Administratoren, zu Beginn |
| Workflow zwischen Modulen | Automatische Schritte, etwa eine Rechnung, die beim Versand eines Auftrags erstellt wird. | Administratoren |
| API/Webservices (REST Server) | Ermöglicht anderer Software, Dolibarr-Daten zu lesen und zu schreiben. | Entwickler, Integratoren |
| Webhook | Ruft einen anderen Dienst auf, wenn sich ein Datensatz ändert. | Entwickler, Integratoren |
| ClickToDial | Einen Kontakt aus Dolibarr über Ihre Telefonanlage anrufen, zum Beispiel NethVoice. | Vertriebsmitarbeiter, Support |
| WebDAV | Eine WebDAV-Freigabe für Dateien. | Erfahrene Benutzer |
| Ein-Klick-Drucken | Drucken mit einem Klick auf einem Netzwerkdrucker. | Büros |
| Quittungsdrucker | Bondrucker für die Kasse. | Läden |
| KI | KI-Hilfe beim Schreiben von Texten, mit einem externen KI-Dienst Ihrer Wahl. | Alle, wenn Ihre Richtlinie es erlaubt |
| Module-Builder | Ein eigenes Modul ohne viel Code erstellen. | Entwickler |
| Debug-Leiste, Debug Logs | Technische Protokolle. Deaktivieren Sie sie im Produktivbetrieb. | Entwickler |

Als experimentell oder in Entwicklung markierte Module sind standardmäßig ausgeblendet. Um sie
anzuzeigen, setzen Sie unter **Einstellungen > Erweiterte Einstellungen** die Konstante
`MAIN_FEATURES_LEVEL` auf `1` oder `2`. Verwenden Sie sie zuerst auf einer Testinstanz.

## Fertige Zusammenstellungen

Wählen Sie die Zeile, die zu Ihnen passt, aktivieren Sie diese Module und ergänzen Sie
weitere, wenn sich ein Bedarf zeigt.

**Freiberufler oder Berater.** Geschäftspartner, Leistungen, Angebote, Rechnungen,
Banken | Kassen, Buchhaltung (vereinfacht), Projekt- und Aufgabenverwaltung, Agenda. Fügen Sie
Online-Terminvereinbarung hinzu, damit Kunden einen Termin vereinbaren können.

**Kleines Ladengeschäft.** Geschäftspartner, Produkte, Lagerverwaltung, Rechnungen,
Banken | Kassen, Kassensystem TakePOS, Unveränderbare Logs und Archive, Barcodes. Fügen Sie
Lieferanten/Hersteller und Lieferantenbestellungen zum Nachbestellen hinzu.

**Dienstleister oder IT-Support.** Geschäftspartner, Leistungen, Angebote,
Verträge/Abonnements, Serviceaufträge, Tickets, Wissensmanagement-System, Rechnungen,
Projekt- und Aufgabenverwaltung, Agenda, eMail-Collector.
Fügen Sie ClickToDial mit NethVoice hinzu.

**Großhändler oder Onlinehändler.** Geschäftspartner, Produkte, Produktvarianten,
Lagerverwaltung, Kundenaufträge, Lieferungen, Rechnungen, Lieferanten/Hersteller,
Lieferantenbestellungen, Wareneingänge, Stripe oder PayPal, Mehrere Währungen.

**Werkstatt oder kleine Fabrik.** Produkte, Lagerverwaltung, Produktchargen und -Serien,
Stücklisten (BOM), Fertigungsaufträge, Arbeitsstationen, Lieferanten/Hersteller,
Lieferantenbestellungen, Wareneingänge, Kundenaufträge.

**Verein oder Club.** Mitglieder, Geschäftspartner, Spenden, Rechnungen, Banken | Kassen,
Zahlungen per Lastschrifteinzug, E-Mail-Kampagnen, Agenda, Veranstaltungsorganisation,
Umfrage und Terminfindung, Web-Portal.

**Personalverwaltung für ein kleines Unternehmen.** Benutzer und Gruppen, Urlaubsanträge,
Spesenabrechnungen, Personal, Personalbeschaffung, Gehälter,
Projekt- und Aufgabenverwaltung für Stundenzettel.

**Eigener Buchhalter.** Rechnungen, Lieferantenrechnungen, Banken | Kassen,
Steuern & Sonderausgaben, Gehälter, Darlehen, Anlagenverwaltung, Buchhaltung (erweitert),
Zahlung per Überweisung.

## Mehr erfahren

Das [Dolibarr-Wiki](https://wiki.dolibarr.org/index.php/Modules) hat eine Seite pro Modul.
Der [Dolistore](https://www.dolistore.com) verkauft Zusatzmodule. Legen Sie diese in den
Ordner `custom`: er wird vom Backup gesichert und übersteht Updates.
