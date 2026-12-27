# Errori di accesso a SideStore in LiveContainer

[**English guide**](README.md) · [**Scarica il progetto ZIP**](https://github.com/SIVOEST/SideStore-Fix-V3/archive/refs/heads/main.zip) · [Crea l'IPA](#ottenere-il-file-ipa) · [Controlla la cache](#verificare-la-cache-anisette)

Se durante il login con Apple ID su iPhone compare **Failed to Sign In** con `-20970`, `-29004` o `-22410`, cerca il messaggio nella tabella. **SideStore-Fix-V3** è una versione sperimentale indipendente di LiveContainer 3.8.16 con SideStore 0.7.0. Integra la [PR 15 di SideSign](https://github.com/SideStore/SideSign/pull/15) e permette di confrontare le impostazioni Anisette senza accedere all'account Apple.

**Lo ZIP pubblico contiene le guide, il modello di compilazione e il verificatore.** Per ottenere l'IPA da firmare, esegui il workflow in un repository privato con GitHub Actions.

## Quale errore vedi?

| Codice e messaggio | Primo controllo |
| --- | --- |
| `-20970` · “Your account information was entered incorrectly.” | Verifica che l'indirizzo dell'account Apple sia scritto correttamente. La [segnalazione SideStore n. 1861](https://github.com/SideStore/SideStore/issues/1861) descrive lo stesso sintomo. La PR 15 interviene su questo errore. Il messaggio da solo non basta a stabilire la causa. |
| `-29004` · “This action could not be completed due to possible environment mismatch.” | Se usi già la V3, [confronta i dati Anisette](#verificare-la-cache-anisette) prima di cambiare impostazioni. Una differenza da sola non spiega il blocco. |
| `-22410` · “This action could not be completed. Try again.” | Annota se l'errore compare prima o dopo la richiesta del codice di verifica. Se persiste, [segnala il problema](#segnalare-un-problema) senza dati personali. Qui manca una soluzione verificata per questo codice. |

**Se hai già effettuato l'accesso**, conserva la configurazione funzionante e passa direttamente alla [prova di rinnovo](#provare-il-rinnovo-manuale). Non serve uscire dall'account, reinstallare o azzerare i dati.

**Esito della prova.** Su un iPhone con iOS 27.2 l'accesso è riuscito dopo diverse modifiche. Il rinnovo manuale si è concluso senza errori visibili e LiveContainer si è riaperto senza avvisi. La prova non ha isolato l'effetto della PR 15. Tutti e tre gli errori possono ripresentarsi.

## Verificare la cache Anisette

1. Apri SideStore da LiveContainer. Cerca **`+pr15v3`** in fondo allo schermo. Il numero 3.8.16 identifica solo LiveContainer. I suffissi `+test20970` e `+diag2` indicano prove precedenti. Il pannello descritto qui può mancare nella versione standard.
2. Vai in **Settings → User Customizations → Anisette Client Configuration**. Nella schermata **Client Config**, scorri fino in cima, sopra **Interactive / Raw JSON**.
3. In **Diagnosi V2** tocca **Verifica cache**. Il pannello ha mantenuto il nome V2. Confronta fino a nove campi salvati con la risposta del server HTTPS selezionato. Il controllo non accede ad Apple e non modifica i dati. Con **On-Device Anisette** attivo il controllo remoto è sospeso.

| Risultato | Come leggerlo |
| --- | --- |
| `V2 · R0 C0 D0 E0 A0` | I dati salvati coincidono con la risposta. Se l'accesso fallisce ancora, il confronto non ha trovato valori da sostituire. |
| `V2 · R0 C0 D1 E1 A0` | Un campo esiste solo sul telefono. Può essere intenzionale. I contatori non indicano quale campo sia. |
| `INCOMPLETA`, `HTTP` o `VERIFICA DA RIPETERE` | Il confronto non è valido. Verifica server selezionato e connessione prima di ripetere il controllo. |

**D** conta tutte le differenze. **E** conta i campi presenti solo in locale e **A** le differenze che coincidono con il risultato della vecchia unione della cache. Entrambi sono inclusi in D e possono sovrapporsi. **R** e **C** simulano la vecchia unione e contano rispettivamente i campi residui e i valori nuovi che verrebbero nascosti.

**Save as Overrides** compare solo se la risposta valida è diversa dai dati salvati. Confermando **Sostituisci** puoi perdere i campi presenti solo in locale e le modifiche non salvate. Se hai dubbi, scegli **Annulla**. Per leggere i contatori basta il controllo.

## Ottenere il file IPA

**Requisiti** · Un repository privato con GitHub Actions attivo e accesso a un runner `xcode-27` con Xcode 27.2 in `/Applications/Xcode_27.2.app`, Homebrew e accesso alle dipendenze esterne. Prima di procedere controlla la disponibilità del runner, i minuti macOS e gli eventuali costi.

1. Apri [SideStore-V3-PR15.yml](SideStore-V3-PR15.yml), leggi il file e copia il contenuto originale con **Copy raw file**. Qui il modello si trova nella cartella principale. Il pulsante **Run workflow** comparirà nella tua copia privata dopo il passaggio 2.
2. [Crea un repository privato](https://github.com/new?visibility=private) con un README o usane uno tuo. Nel ramo predefinito scegli **Add file → Create new file**. Nel campo del nome inserisci il percorso completo qui sotto, incolla il contenuto del file YAML e premi **Commit changes**. Non aggiungere credenziali, certificati o file di abbinamento.

   ```text
   .github/workflows/SideStore-V3-PR15.yml
   ```

3. Su iPhone apri **More → Actions** se la scheda è nascosta. Scegli **SideStore V3 PR15 → Run workflow**, lascia selezionato il ramo predefinito e conferma. Se il pulsante manca, controlla il percorso del file, il ramo e i permessi di Actions. Se la compilazione resta in coda, controlla la disponibilità del runner.
4. Dopo la spunta verde apri il riepilogo **Summary**. Tocca il numero sotto **Artifacts**, poi **LiveContainer-SideStore-V3-PR15**. Scarica lo ZIP entro tre giorni e conservalo in privato. Contiene l'IPA, il suo SHA-256, le revisioni, due patch e un file di test Swift.
5. Nell'app **File** di iPhone, tocca lo ZIP di Actions ed entra nella cartella estratta. Cerca `LiveContainer+SideStore-V3-PR15.ipa`. Se trovi solo guide e file YAML e Python, hai aperto lo ZIP del progetto. Torna al punto 4.

### Controllo facoltativo sul computer

Conserva lo ZIP originale di Actions. Salva [verifica.py](verifica.py) accanto allo ZIP e, da quella cartella, esegui il comando seguente con Python 3.

```sh
python3 verifica.py LiveContainer-SideStore-V3-PR15.zip
```

Cerca **OK · V3 PR15** e confronta il codice SHA-256 dell'IPA con quello del riepilogo della tua compilazione. Lo script controlla la coerenza interna, le versioni e alcuni marcatori. Non convalida la provenienza del codice, la firma sul telefono o l'accesso Apple. I test Swift usano dati simulati.

Prima di rendere pubblica una copia privata, controlla la [cronologia e i log di Actions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility) e gli [artefatti scaricabili](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).

## Installare su iPhone

Prima di sostituire LiveContainer, salva una copia dei dati che vuoi conservare. Segui la [guida a LiveContainer con SideStore integrato](https://livecontainer.github.io/docs/installation/lc_sidestore) con uno strumento di firma che accetti IPA locali. Seleziona il file del punto 5. I download Stable e Nightly offerti dalla guida sono versioni diverse.

Dopo l'installazione apri SideStore e verifica il suffisso **`+pr15v3`**. Mantieni il tunnel locale già funzionante. Se devi configurarlo, cerca **Export WireGuard Config** in SideStore e segui le istruzioni di SideStore per [WireGuard](https://docs.sidestore.io/docs/installation/prerequisites) ed [EMProxy](https://docs.sidestore.io/docs/installation/install.html). Tieni il profilo VPN sul dispositivo. LocalDevVPN è stata [rimossa dall'App Store](https://github.com/jkcoxson/LocalDevVPN/blob/main/README.md).

## Provare il rinnovo manuale

1. Con il Wi-Fi e il tunnel funzionante attivi, apri **My Apps**, tieni premuto **LiveContainer** e scegli **Refresh** una volta. Se compare una richiesta di revoca di un certificato, prima controlla quali altre app lo usano.
2. Riapri LiveContainer e controlla che SideStore sia accessibile. Se in modalità senza JIT manca il certificato, cerca **Import Certificate from SideStore** nella [guida di LiveContainer](https://livecontainer.github.io/docs/installation/lc_sidestore).
3. Se disponibile, confronta l'orario di scadenza del profilo prima e dopo il rinnovo. Sul dispositivo di prova il contatore indicava già **7 DAYS**. L'estensione effettiva della scadenza e il rinnovo automatico in background restano da verificare.

## Segnalare un problema

[Apri una segnalazione](https://github.com/SIVOEST/SideStore-Fix-V3/issues/new) indicando le versioni, il suffisso di SideStore, il passaggio che fallisce, il codice di errore e se è comparsa la richiesta del codice di verifica. **Copia esito** copia il risultato della diagnosi. Condividi solo i contatori. Tieni privati email, password, codici, identificativi del telefono, profili, certificati, file di abbinamento, configurazioni esportate, schermate di accesso e log completi.

## Revisioni e crediti

| Componente | Revisione |
| --- | --- |
| [LiveContainer](https://github.com/LiveContainer/LiveContainer) | [8db9124](https://github.com/LiveContainer/LiveContainer/commit/8db91242de6e8aba139bbb97dcd897dc7ea6294b) |
| [SideStore integrato](https://github.com/LiveContainer/SideStore) | [6c257ac](https://github.com/LiveContainer/SideStore/commit/6c257acf15ef95a47759aaf4ff73819d5305d03a) |
| [SideSign](https://github.com/SideStore/SideSign) | [752d1ef](https://github.com/SideStore/SideSign/commit/752d1ef602aa792a432ffa1e71646dc1ecf7363c) → [963bb45](https://github.com/SideStore/SideSign/pull/15/commits/963bb456041407535948aed989185cce8c129073) |
| [dylibify](https://github.com/LiveContainer/dylibify) | [1.0](https://github.com/LiveContainer/dylibify/releases/tag/1.0) |

SideStore **0.7.0-20261206.542+pr15v3** include la [PR 15 di yololippy per SideSign](https://github.com/SideStore/SideSign/pull/15). Il workflow verifica le revisioni principali. Le dipendenze di compilazione possono cambiare e produrre binari diversi. I rispettivi progetti mantengono le proprie licenze. Prima di ridistribuire una build, verifica le condizioni di tutti i componenti, i relativi avvisi e i sorgenti corrispondenti. Questo progetto non è una release ufficiale di LiveContainer o SideStore.

Le revisioni selezionate di [LiveContainer](https://github.com/LiveContainer/LiveContainer/blob/8db91242de6e8aba139bbb97dcd897dc7ea6294b/LICENSE) e del [fork di SideStore](https://github.com/LiveContainer/SideStore/blob/6c257acf15ef95a47759aaf4ff73819d5305d03a/LICENSE) includono la GNU AGPL v3. Il [README di SideSign](https://github.com/SideStore/SideSign/blob/963bb456041407535948aed989185cce8c129073/README.md#license) indica la GNU GPL v3. Questi riferimenti riguardano i componenti originali.
