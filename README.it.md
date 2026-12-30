# ns8-dolibarr

[English](README.md) · [Français](README.fr.md) · [Español](README.es.md) · **Italiano** · [Deutsch](README.de.md)

[Dolibarr](https://www.dolibarr.org/) ERP e CRM per [NethServer 8](https://github.com/NethServer/ns8-core).
Preventivi, fatture, clienti, magazzino, progetti, richieste di ferie, note spese, membri e
molto altro, in un'unica applicazione web. Si attivano solo le parti necessarie. Il team accede
con gli account del dominio utenti NS8.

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

Il modulo esegue l'immagine ufficiale `dolibarr/dolibarr` con un database MariaDB LTS in un
unico pod rootless. Traefik lo pubblica sul proprio nome host e reindirizza HTTP verso HTTPS.

Gli utenti del dominio vengono copiati in Dolibarr ogni ora e accedono con la password del
dominio. I membri di un gruppo del dominio diventano amministratori di Dolibarr. Le email
passano dallo smarthost del cluster. I processi pianificati vengono eseguiti ogni 5 minuti. Il
modulo gestisce backup, ripristino, clonazione e aggiornamento del database dopo un
aggiornamento.

## Documentazione

- [Guida ai moduli](docs/it/modules-guide.md): i moduli di Dolibarr che si possono attivare, a
  chi servono e combinazioni già pronte per un libero professionista, un negozio, un'azienda di
  servizi, un'associazione, le risorse umane o un contabile. Iniziare da qui per scoprire cosa
  può fare Dolibarr.
- [Guida per l'amministratore](docs/it/admin-guide.md): installazione, impostazioni, utenti e
  gruppi, email, backup, aggiornamento, migrazione da NethServer 7, risoluzione dei problemi.
- [Guida utente](docs/it/user-guide.md): per chi lavora in Dolibarr. Accedere, orientarsi,
  attività quotidiane.
- [Architettura](docs/it/architecture.md): container, volumi, timer e azioni.

## Avvio rapido

```sh
add-module ghcr.io/stephdl/dolibarr:latest 1
```

L'output del comando restituisce il nome dell'istanza, per esempio `dolibarr1`. Compilare poi
la pagina Impostazioni, oppure:

```sh
api-cli run module/dolibarr1/configure-module --data '{"host": "dolibarr.example.org", "lets_encrypt": false, "language": "fr_FR", "user_domain": "ad.example.org", "admin_group": "Domain Admins", "ldap_sync": true, "mail_from": "", "admin_password": "Choose,a-strong1"}'
```

Let's Encrypt richiede per `host` un nome di dominio pubblico valido, che punti al nodo.
Impostare `lets_encrypt` a `true` solo in questo caso, altrimenti la richiesta del certificato
fallisce.

Il primo avvio installa il database e richiede circa due minuti. Aprire
`https://dolibarr.example.org/` e accedere come `admin` con la password scelta. Dolibarr chiede
il nome dell'azienda e il paese. Attivare poi i primi moduli con la
[guida ai moduli](docs/it/modules-guide.md) e assegnare i diritti agli utenti del dominio.

## Limiti noti

- Un utente del dominio può accedere solo dopo essere stato copiato dalla sincronizzazione.
  Questa viene eseguita a ogni configurazione e ogni ora, oppure con il pulsante
  "Sincronizza gli utenti ora".
- Gli utenti sincronizzati non ricevono alcun diritto. Assegnarli in Dolibarr, per utente o per
  gruppo Dolibarr.
- Le impostazioni di lingua, mittente, SMTP e LDAP sono scritte dal modulo. Una modifica fatta
  in Dolibarr va persa alla configurazione successiva.
- La procedura di installazione web è bloccata. Il modulo installa e aggiorna il database da
  solo.
- Il modulo Siti web può creare siti e mostrarne l'anteprima, ma questo modulo non può
  pubblicarli su un proprio dominio. Servirebbe un virtual host dedicato del server web, che
  non è fornito.
- Un clone, o un ripristino accanto all'originale, ha lo stesso nome host dell'originale.
  Rimuovere una delle due istanze, oppure impostare un nuovo nome host su una di esse.
- Un ripristino, una clonazione e uno spostamento disattivano Let's Encrypt. Riattivarlo nelle
  Impostazioni.
- Senza lo smarthost del cluster, Dolibarr non invia alcuna email.

## Test

Testare il modulo con lo script `test-module.sh`:

```sh
./test-module.sh <NODE_ADDR> ghcr.io/stephdl/dolibarr:latest
```

I test sono realizzati con [Robot Framework](https://robotframework.org/).

## Traduzioni

L'interfaccia è tradotta in inglese, francese, italiano, tedesco, spagnolo, portoghese,
portoghese brasiliano e basco, in `ui/public/i18n/<lang>/translation.json`. Questo README e le
pagine di `docs/` sono tradotti in francese, spagnolo, italiano e tedesco, in
`README.<lang>.md` e `docs/<lang>/`.
