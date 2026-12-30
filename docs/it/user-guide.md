# Guida utente

[English](../user-guide.md) · [Français](../fr/user-guide.md) · [Español](../es/user-guide.md) · **Italiano** · [Deutsch](../de/user-guide.md)

Questa guida è per chi lavora ogni giorno in Dolibarr. L'amministratore fornisce l'indirizzo,
del tipo `https://dolibarr.example.org/`.

## Accesso

Aprire l'indirizzo e accedere con il nome utente e la password aziendali di sempre, gli
stessi della posta elettronica. Non esiste una password separata per Dolibarr. Quando si cambia la
password aziendale, quella nuova funziona subito in Dolibarr.

Se compare "Errore: Username o password non corretti" con la password giusta, l'account
potrebbe non essere ancora presente in Dolibarr. Chiedere all'amministratore di eseguire la
sincronizzazione degli utenti.

## Cosa si vede

Si vedono solo i menu che l'amministratore ha reso disponibili. Un nuovo account non vede quasi
nulla finché non riceve dei diritti. Se manca un menu necessario, chiedere il diritto, non la
password di admin.

Il menu in alto contiene le aree, come Soggetti terzi, Commerciale, Contabilità o Risorse
umane. Il menu a sinistra contiene le azioni dell'area aperta. La casella di ricerca in alto a
sinistra trova un cliente, una fattura o un prodotto da qualsiasi pagina.

## Attività quotidiane

La maggior parte dei record segue lo stesso ciclo: si crea una bozza, la si convalida, poi
passa alla fase successiva.

- **Un preventivo**: Commerciale > Nuovo preventivo. Scegliere il cliente, aggiungere le righe,
  convalidare, poi inviarlo via email dal record. Quando la firma online è attivata, il cliente
  lo firma dal link presente nell'email.
- **Una fattura**: Contabilità > Nuova fattura, oppure il pulsante "Crea fattura" su un
  preventivo o un ordine. Una fattura convalidata riceve il numero definitivo e non può più
  essere modificata. Per correggerla, creare una nota di credito.
- **Una richiesta di ferie**: Risorse umane > Ferie / Permessi > Nuova richiesta. Il
  responsabile riceve un'email e la approva.
- **Una nota spese**: Risorse umane > Note spese > Nuova nota spese. Aggiungere una riga per
  ogni spesa e allegare la ricevuta.
- **Tempo lavorato**: Progetti > Monitoraggio del tempo. Inserire le ore per ogni attività.

Ogni record ha una scheda Documenti. Trascinarvi un file per conservarlo insieme al record.

## Lingua e preferenze

Il nome e l'email provengono dalla directory aziendale. La lingua, la pagina iniziale e le
notifiche si cambiano dalla propria scheda utente, in alto a destra.

## Aiuto

La [documentazione utente di Dolibarr](https://wiki.dolibarr.org/index.php/User_documentation)
descrive ogni schermata. Per un account o un diritto, rivolgersi all'amministratore.
