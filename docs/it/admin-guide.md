# Guida per l'amministratore

[English](../admin-guide.md) · [Français](../fr/admin-guide.md) · [Español](../es/admin-guide.md) · **Italiano** · [Deutsch](../de/admin-guide.md)

Questa guida è per l'amministratore NS8 che installa e gestisce Dolibarr. Per scegliere quali
moduli di Dolibarr attivare, leggere la [guida ai moduli](modules-guide.md).

## Installazione

Creare un'istanza del modulo con:

    add-module ghcr.io/stephdl/dolibarr:latest 1

L'output del comando restituisce il nome dell'istanza, per esempio `dolibarr1`:

    {"module_id": "dolibarr1", "image_name": "dolibarr", "image_url": "ghcr.io/stephdl/dolibarr:latest"}

Al momento dell'installazione, il volume `dolibarr-documents` può essere collocato su un disco
aggiuntivo.

## Configurazione

Compilare la pagina Impostazioni, oppure eseguire `configure-module` con questi parametri:

- `host`: nome di dominio completo (FQDN) dell'applicazione
- `lets_encrypt`: richiede un certificato Let's Encrypt (true/false)
- `language`: lingua predefinita di Dolibarr, una tra `auto` (lingua del browser), `en_US`,
  `en_GB`, `fr_FR`, `it_IT`, `de_DE`, `es_ES`, `pt_PT`, `pt_BR`, `eu_ES`, `nl_NL`
- `user_domain`: dominio utenti NS8 per l'accesso LDAP, vuoto per usare solo gli account locali
- `admin_group`: gruppo del dominio utenti i cui membri ricevono il flag di amministratore di
  Dolibarr, vuoto per nessuno
- `ldap_sync`: sincronizza gli utenti del dominio ogni ora (true/false)
- `mail_from`: mittente delle email di Dolibarr, vuoto per `noreply@<host>`
- `admin_password`: password dell'account locale `admin` di Dolibarr, almeno 8 caratteri con
  lettere minuscole e maiuscole, un numero e un simbolo. Obbligatoria alla prima
  configurazione, facoltativa in seguito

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

Let's Encrypt richiede per `host` un nome di dominio pubblico valido, che punti al nodo.

Il primo avvio installa il database di Dolibarr e richiede circa due minuti. Al primo accesso
di `admin`, Dolibarr chiede il nome dell'azienda e il paese. La procedura di installazione web
è bloccata: il modulo installa e aggiorna il database dalla riga di comando.

Il modulo scrive le proprie impostazioni in Dolibarr a ogni configurazione, avvio
dell'applicazione, aggiornamento del modulo, modifica dello smarthost e modifica del dominio
utenti. Le impostazioni scritte dal modulo (lingua, mittente, SMTP, LDAP) vengono sovrascritte
se modificate dall'interfaccia di Dolibarr.

Leggere la configurazione attuale con:

    api-cli run get-configuration --agent module/dolibarr1

## Utenti e gruppi

Dolibarr non crea gli utenti al loro primo accesso LDAP: un utente del dominio deve prima
esistere in Dolibarr. Il modulo esegue lo script di Dolibarr `sync_users_ldap2dolibarr.php` a
ogni configurazione, e ogni ora con `ldap_sync` tramite l'unità utente
`dolibarr-ldap-sync.timer`. Lo script crea gli utenti mancanti e aggiorna il loro nome, preso
da `displayName`, e l'email. Le password non vengono mai copiate: è il dominio a verificarle a
ogni accesso. Gli utenti rimossi dal dominio restano in Dolibarr con il loro storico e non
possono più accedere.

Il pulsante "Sincronizza gli utenti ora" della pagina Impostazioni esegue subito la
sincronizzazione. Dalla riga di comando:

    api-cli run sync-users --agent module/dolibarr1

I membri di `admin_group` ricevono il flag di amministratore di Dolibarr, gli altri utenti del
dominio lo perdono. Se il dominio non può essere letto, i flag restano invariati. Se il gruppo
non esiste nel dominio, tutti gli utenti del dominio perdono il flag e viene registrato un
avviso. Gli account locali di Dolibarr non vengono mai modificati.

Un utente sincronizzato non ha ancora alcun diritto. Assegnare i diritti in Dolibarr, per
utente o con un gruppo Dolibarr, da **Utenti e gruppi**.

L'autenticazione è `ldap,dolibarr`: l'account locale `admin` funziona sempre, anche quando il
dominio utenti non è disponibile. Un utente del dominio chiamato `admin` non viene mai
sincronizzato e non può accedere, quindi non può mai aprire la sessione dell'account locale.

## Email

Dolibarr usa le impostazioni dello smarthost del cluster in modalità SMTP. Quando lo smarthost
è disabilitato, il modulo rimuove le impostazioni SMTP che aveva scritto, mentre un server SMTP
impostato manualmente in Dolibarr viene conservato. Il comando EHLO di SMTP usa il nome host
di Dolibarr.

L'immagine non ha un server di posta locale. Senza lo smarthost e senza un server SMTP
impostato manualmente, il modulo disattiva tutte le email di Dolibarr, altrimenti ogni invio
fallirebbe. Vengono riattivate quando lo smarthost è di nuovo abilitato.

## Processi pianificati

L'unità utente `dolibarr-cron.timer` esegue `scripts/cron/cron_run_jobs.php` ogni 5 minuti con
la chiave cron dell'istanza. Dalla pagina Processi pianificati di Dolibarr, abilitare i
processi da eseguire.

## Backup, ripristino, clonazione

Il backup contiene un dump del database, i segreti e i volumi `dolibarr-documents` e
`dolibarr-custom`. Tra i segreti c'è `instance_unique_id`, che cifra le password LDAP, SMTP e
cron salvate nel database: ripristino e clonazione lo conservano.

Un ripristino, una clonazione e uno spostamento producono una copia identica: stesso nome host,
impostazioni, dati e password. Viene conservato anche un dominio utenti che non è presente nel
cluster: possono accedere solo gli account locali finché il dominio non torna, poi Dolibarr
viene riconfigurato senza alcun intervento.

Un clone, o un ripristino accanto all'originale ancora in esecuzione, condivide il nome host
con esso, e può rispondere l'uno o l'altro. Entrambi eseguono i propri processi pianificati.
Rimuovere una delle due istanze, oppure impostare un nuovo nome host su una di esse nelle
Impostazioni.

Un ripristino, una clonazione e uno spostamento disattivano Let's Encrypt, perché il DNS
potrebbe puntare ancora al vecchio nodo. Riattivarlo nelle Impostazioni quando il nome host
punta a quello nuovo.

## Aggiornamento

L'entrypoint dell'immagine non aggiorna un database già installato. Dopo un aggiornamento
dell'immagine, il modulo salva un dump del database in `state/dolibarr-before-update.sql`,
riavvia i servizi, poi esegue una sola volta gli script di aggiornamento di Dolibarr se i file
sono più recenti del database. Il risultato viene registrato nel journal del modulo e in
`documents/ns8-upgrade.log`. Un'applicazione arrestata durante l'aggiornamento del modulo
esegue l'aggiornamento del database al successivo avvio.

Renovate apre le PR di aggiornamento delle immagini. MariaDB resta sul ramo LTS 12.3. Vengono
proposti solo i tag Dolibarr semplici `x.y.z`, e gli aggiornamenti di versione principale non
vengono integrati automaticamente. La pagina Informazioni mostra la versione di Dolibarr
accanto alla versione del modulo.

## Migrazione da NethServer 7

Lo strumento di migrazione di NS7 non conosce nethserver-dolibarr, quindi i dati vengono
spostati da due script. Sono stati testati da nethserver-dolibarr 17.0.2 a Dolibarr 24.0.3.

Se Dolibarr usa gli utenti di NS7, migrare prima il fornitore di account.
Dolibarr abbina i propri utenti in base al nome di accesso, `uid` per OpenLDAP e `sAMAccountName` per Active Directory.
NS7 usava `cn` con Active Directory, che ha lo stesso valore per gli utenti creati dall'interfaccia di NS7.
Un utente il cui `cn` è diverso, per esempio creato con gli strumenti di Windows, ricompare come un nuovo utente Dolibarr.

Su NS7, scaricare ed eseguire lo script di esportazione.
Lo script scrive il database, i documenti, i moduli personalizzati e l'identificativo di cifratura in `/root/dolibarr-ns7-export.tar.gz`:

    curl -fsSLo /root/dolibarr-export https://raw.githubusercontent.com/stephdl/ns8-dolibarr/main/ns7/dolibarr-export
    bash /root/dolibarr-export

Copiare l'archivio sul nodo NS8.
Installare il modulo e configurarlo dall'interfaccia: nome host, dominio utenti e le altre impostazioni.
Trovare l'identificativo del modulo, visibile anche nella pagina dell'applicazione nell'interfaccia:

    runagent -l | grep dolibarr

Importare poi l'archivio, sostituendo `dolibarr1` con l'identificativo del modulo:

    runagent -m dolibarr1 dolibarr-import-ns7 < dolibarr-ns7-export.tar.gz

L'importazione sostituisce il database e i file, poi aggiorna il database una versione principale alla volta.
Rifiuta un'istanza che contiene già soggetti terzi, prodotti o progetti, aggiungere `--force` per sostituirli.

Dopo l'importazione, l'account admin ha la password che aveva su NS7.
Impostarne una nuova dalla pagina Impostazioni, il modulo la richiede.
I moduli in `custom` scritti per PHP 7.3 potrebbero non funzionare con PHP 8, disabilitarli se una pagina non funziona.
L'archivio contiene l'intero database in chiaro, eliminarlo da entrambi i server.

## Risoluzione dei problemi

Mostrare l'ambiente del modulo:

    runagent -m dolibarr1 env

Aprire una shell nel container di Dolibarr:

    runagent -m dolibarr1 podman exec -ti dolibarr-app bash

Applicare di nuovo le impostazioni del modulo a Dolibarr:

    runagent -m dolibarr1 systemctl --user start dolibarr-apply-config.service

Eseguire subito la sincronizzazione degli utenti del dominio:

    runagent -m dolibarr1 systemctl --user start dolibarr-ldap-sync.service

## Disinstallazione

    remove-module --no-preserve dolibarr1
