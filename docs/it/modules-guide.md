# Guida ai moduli

[English](../modules-guide.md) · [Français](../fr/modules-guide.md) · [Español](../es/modules-guide.md) · **Italiano** · [Deutsch](../de/modules-guide.md)

Dolibarr è composto da moduli. Un'istanza nuova mostra solo il modulo Utenti e gli strumenti di
base. Si attiva ciò che serve in **Home > Impostazioni > Moduli/Applicazioni**, con un
interruttore per ogni modulo. Un modulo può essere disattivato in seguito: i suoi dati restano
nel database e ricompaiono quando viene riattivato.

Questa guida elenca i moduli di Dolibarr 24, raggruppati per esigenza, e indica a chi servono.
Termina con combinazioni già pronte per i profili più comuni. Iniziare in piccolo. Due o tre
moduli bastano per cominciare, e ognuno aggiunge menu che gli utenti devono imparare.

## Moduli gestiti dal modulo NS8

Non modificarli, è il modulo a impostarli:

- **Processi pianificati** (Cron) è sempre attivo. NS8 esegue i processi in scadenza ogni 5
  minuti.
- **Accesso LDAP** al dominio utenti NS8. Le impostazioni LDAP vengono riscritte a ogni
  configurazione, quindi una modifica fatta in Dolibarr va persa.
- **Email** passa dallo smarthost del cluster. Stessa regola: impostarlo in NS8, non in
  Dolibarr.

## Clienti e vendite

| Modulo | Cosa fa | Per chi |
| --- | --- | --- |
| Soggetti terzi | Clienti, potenziali clienti, fornitori e relativi contatti. Quasi tutti gli altri moduli ne hanno bisogno. | Tutti |
| Proposte | Preventivi, inviati in PDF, firmati online dal cliente. | Addetti alle vendite, liberi professionisti |
| Ordini Cliente | Ordini confermati dal cliente, trasformati in fatture o spedizioni. | Negozi, grossisti |
| Contratti/Abbonamenti | Contratti di servizio e abbonamenti ricorrenti, con le date di rinnovo. | Aziende di servizi, assistenza informatica |
| Interventi | Rapporti di lavoro per gli interventi sul posto, firmati dal cliente. | Tecnici, manutenzione |
| Spedizioni | Documenti di consegna e monitoraggio delle spedizioni. | Negozi, grossisti |
| Ticket | Help desk: richieste via email o da una pagina pubblica, assegnate a un operatore. | Team di supporto |
| Sistema di gestione della conoscenza | Una raccolta di risposte da riutilizzare nei ticket. | Team di supporto |
| Gestione del partenariato | Seguire partner o sponsor e la loro quota annuale. | Reti, associazioni |
| Margini | Margine su ogni preventivo, ordine e fattura. | Dirigenti, addetti alle vendite |

## Fatturazione e denaro

| Modulo | Cosa fa | Per chi |
| --- | --- | --- |
| Fatture | Fatture clienti e note di credito, pagamenti, solleciti. | Chiunque venda |
| Banche e cassa | Conti bancari, casse, riconciliazione con gli estratti conto. | Contabili, dirigenti |
| Tasse e spese speciali | IVA, oneri sociali e fiscali, dividendi. | Contabili |
| Stipendi | Registrare quanto viene pagato a ogni dipendente. Non calcola le buste paga. | Contabili, risorse umane |
| Prestiti | Prestiti e relativo piano di rimborso. | Contabili |
| Donazioni | Donazioni ricevute, con ricevute fiscali. | Associazioni, fondazioni |
| Pagamenti con addebito diretto | File di addebito diretto SEPA per incassare le fatture clienti. | Abbonamenti, associazioni |
| Pagamento con bonifico bancario | File di bonifico SEPA per pagare fornitori o stipendi. | Contabili |
| Contabilità (semplificata) | Fatturato e registri ricavati dalle fatture. Nessun libro mastro. | Liberi professionisti, piccole imprese |
| Contabilità (partita doppia) | Libro mastro completo, bilancio, esportazioni verso altri software di contabilità. | Contabili, aziende con un contabile interno |
| Cespiti | Beni e relativo ammortamento, collegati al libro mastro. | Contabili |
| Log inalterabile | Registro concatenato e in sola lettura degli eventi di vendita. Alcuni paesi lo richiedono per un registratore di cassa. | Negozi con registratore di cassa |
| Multivaluta | Prezzi e documenti in altre valute. | Export, import |
| PayPal, Stripe | Una pagina di pagamento online per una fattura o un ordine. | Venditori online |

## Acquisti

| Modulo | Cosa fa | Per chi |
| --- | --- | --- |
| Fornitori | Gestione degli acquisti: modulo necessario per i quattro successivi. | Addetti agli acquisti |
| Richieste quotazioni fornitore | Chiedere un prezzo a più fornitori prima di acquistare. | Addetti agli acquisti |
| Ordini fornitore | Ordini inviati ai fornitori, con fasi di approvazione. | Addetti agli acquisti |
| Fatture fornitore | Fatture dei fornitori e relativo pagamento. | Contabili |
| Ricezioni | Registrare ciò che arriva a fronte di un ordine fornitore. | Addetti al magazzino |
| Incoterms | Condizioni di consegna sui documenti internazionali. | Export, import |

## Prodotti, magazzino e produzione

| Modulo | Cosa fa | Per chi |
| --- | --- | --- |
| Prodotti | Catalogo di beni con prezzi, peso e dimensioni. | Negozi, grossisti, produttori |
| Servizi | Catalogo di servizi con prezzi e durata. | Aziende di servizi, liberi professionisti |
| Varianti prodotto | Taglie, colori e altre versioni di uno stesso prodotto. | Abbigliamento, vendita al dettaglio |
| Magazzino | Magazzini, movimenti di scorte, inventario. | Negozi, magazzini |
| Trasferimento scorte avanzato | Schede di trasferimento tra magazzini. | Magazzini in più sedi |
| Lotti di prodotto | Lotti, numeri di serie, date di scadenza. | Alimentare, sanità, elettronica |
| Codici a barre | Codici a barre e codici QR su prodotti ed etichette. | Negozi, magazzini |
| Distinte materiali | Di cosa è composto un prodotto. | Produttori, laboratori |
| Ordini di produzione | Pianificare e seguire la produzione a partire da una distinta materiali. | Laboratori, piccole fabbriche |
| Postazioni di lavoro | Macchine e centri di lavoro con il relativo costo. | Laboratori |

## Progetti e tempo

| Modulo | Cosa fa | Per chi |
| --- | --- | --- |
| Progetti o Opportunità | Progetti e attività, tempo lavorato, opportunità. Qualsiasi preventivo o fattura può essere collegato a un progetto per una visione completa. | Responsabili di progetto, agenzie, consulenti |
| Eventi/Agenda | Eventi e riunioni, e uno storico automatico di quanto accaduto su ogni record. | Tutti, soprattutto gli addetti alle vendite |
| Risorse | Sale, auto, dispositivi prenotati per gli eventi. | Responsabili d'ufficio |
| Organizzazione di eventi | Conferenze: invito a presentare interventi, iscrizione dei partecipanti e quote. | Organizzatori di eventi |

## Persone e risorse umane

| Modulo | Cosa fa | Per chi |
| --- | --- | --- |
| Utenti e gruppi | Account, gruppi, permessi, organigramma. NS8 crea gli utenti del dominio. | Amministratori |
| Richieste ferie / permesso | Richiedere le ferie, approvarle, seguire i saldi. | Ogni dipendente, risorse umane |
| Rimborso spese | Richieste di rimborso per viaggi e pasti, approvazione, pagamento. | Ogni dipendente, contabili |
| Risorse umane | Posizioni lavorative, competenze, valutazioni annuali e loro confronto. | Risorse umane, dirigenti |
| Selezione del personale | Offerte di lavoro, candidati, colloqui. | Risorse umane |
| Membri | Membri e relativa quota annuale, con un modulo di iscrizione pubblico. | Associazioni, circoli |

I fogli ore fanno parte del modulo Progetti. Dolibarr non calcola le buste paga: registra
quanto è stato pagato.

## Documenti e comunicazione

| Modulo | Cosa fa | Per chi |
| --- | --- | --- |
| Documenti (DMS / ECM) | Tutti i file generati o caricati, ordinati per record, con link di condivisione. | Tutti |
| Email Massive | Campagne email verso clienti, potenziali clienti o membri. | Marketing, associazioni |
| Notifiche di eventi aziendali | Un'email inviata quando succede qualcosa, come la convalida di una fattura. | Dirigenti |
| Raccolta email | Legge una casella di posta tramite IMAP e archivia le email, oppure crea opportunità o ticket. | Team di supporto, addetti alle vendite |
| Sondaggio, Indagine o Votazione | Sondaggi per scegliere una data e questionari, come Doodle. | Tutti |
| Pianificazione degli appuntamenti online | Una pagina pubblica per prenotare un appuntamento. Ancora sperimentale. | Liberi professionisti, consulenti |
| Portale web | Un portale pubblico per membri e partner. | Associazioni, reti |
| Siti web | Un piccolo CMS. Richiede una propria configurazione del server web, che questo modulo NS8 non fornisce. | Webmaster |
| Punti vendita TakePOS | Registratore di cassa touch screen per negozi, bar, ristoranti. | Negozi, ristoranti |
| Informativa sulla privacy dei dati (GDPR) | Anonimizzare o eliminare i vecchi contatti dopo un certo periodo. | Responsabili della protezione dei dati |

## Strumenti e connessioni

| Modulo | Cosa fa | Per chi |
| --- | --- | --- |
| Tag/categorie | Classificare clienti, prodotti o membri tramite tag. | Tutti |
| Importazione dati ed Esportazione dati | Caricare dati da un foglio di calcolo, esportare elenchi. | Amministratori, all'inizio |
| Flusso di lavoro tra moduli | Passaggi automatici, come una fattura creata quando un ordine viene spedito. | Amministratori |
| API / Web services (server REST) | Permette ad altri software di leggere e scrivere i dati di Dolibarr. | Sviluppatori, integratori |
| Webhook | Chiama un altro servizio quando un record cambia. | Sviluppatori, integratori |
| ClickToDial | Chiamare un contatto da Dolibarr attraverso il proprio sistema telefonico, come NethVoice. | Addetti alle vendite, supporto |
| WebDAV | Una condivisione WebDAV per i file. | Utenti esperti |
| Stampa con un clic | Stampa con un clic su una stampante di rete. | Uffici |
| Stampanti di scontrini | Stampanti di scontrini per il punto vendita. | Negozi |
| IA | Aiuto dell'IA per scrivere testi, con un servizio di IA esterno a scelta. | Tutti, se consentito dalle regole aziendali |
| Costruttore di moduli | Creare un proprio modulo con poco codice. | Sviluppatori |
| Barra di debug, Log di debug | Log tecnici. Disattivarli in produzione. | Sviluppatori |

I moduli contrassegnati come sperimentali o in sviluppo sono nascosti per impostazione
predefinita. Per mostrarli, andare in **Impostazioni > Altre impostazioni** e impostare la
costante `MAIN_FEATURES_LEVEL` a `1` o `2`. Provarli prima su un'istanza di test.

## Combinazioni già pronte

Scegliere il profilo più simile al proprio caso, attivare questi moduli, poi aggiungerne altri
quando se ne presenta l'esigenza.

**Libero professionista o consulente.** Soggetti terzi, Servizi, Proposte, Fatture, Banche e
cassa, Contabilità (semplificata), Progetti o Opportunità, Eventi/Agenda. Aggiungere
Pianificazione degli appuntamenti online per permettere ai clienti di prenotare un
appuntamento.

**Piccolo negozio.** Soggetti terzi, Prodotti, Magazzino, Fatture, Banche e cassa, Punti vendita
TakePOS, Log inalterabile, Codici a barre. Aggiungere Fornitori e Ordini fornitore per il
riassortimento.

**Azienda di servizi o assistenza informatica.** Soggetti terzi, Servizi, Proposte,
Contratti/Abbonamenti, Interventi, Ticket, Sistema di gestione della conoscenza, Fatture,
Progetti o Opportunità, Eventi/Agenda, Raccolta email. Aggiungere ClickToDial con NethVoice.

**Grossista o venditore online.** Soggetti terzi, Prodotti, Varianti prodotto, Magazzino,
Ordini Cliente, Spedizioni, Fatture, Fornitori, Ordini fornitore, Ricezioni, Stripe o PayPal,
Multivaluta.

**Laboratorio o piccola fabbrica.** Prodotti, Magazzino, Lotti di prodotto, Distinte
materiali, Ordini di produzione, Postazioni di lavoro, Fornitori, Ordini fornitore, Ricezioni,
Ordini Cliente.

**Associazione o circolo.** Membri, Soggetti terzi, Donazioni, Fatture, Banche e cassa,
Pagamenti con addebito diretto, Email Massive, Eventi/Agenda, Organizzazione di eventi,
Sondaggio, Indagine o Votazione, Portale web.

**Risorse umane per una piccola azienda.** Utenti e gruppi, Richieste ferie / permesso,
Rimborso spese, Risorse umane, Selezione del personale, Stipendi, Progetti per i fogli ore.

**Contabile interno.** Fatture, Fatture fornitore, Banche e cassa, Tasse e spese speciali,
Stipendi, Prestiti, Cespiti, Contabilità (partita doppia), Pagamento con bonifico bancario.

## Per saperne di più

Il [wiki di Dolibarr](https://wiki.dolibarr.org/index.php/Modules) ha una pagina per ogni
modulo. Il [Dolistore](https://www.dolistore.com) vende moduli aggiuntivi. Metterli nella
cartella `custom`: è inclusa nel backup e sopravvive agli aggiornamenti.
