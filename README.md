# SideStore-Fix-V3

Esperimento indipendente per LiveContainer **3.8.16** con SideStore **0.7.0-20261206.542+pr15v3**. Integra la [proposta n. 15 di SideSign](https://github.com/SideStore/SideSign/pull/15) di yololippy e aggiunge un confronto tra la configurazione Anisette salvata e la risposta corrente del server.

Qui trovi il [modello per GitHub Actions](SideStore-V3-PR15.yml) e un [verificatore offline](verifica.py). Il modello rimane nella cartella principale. Per compilare la tua copia segui la [guida alla compilazione](#compilare-in-un-repository-privato). Il repository contiene solo file di testo.

> **Build sperimentale.** La prova riguarda un solo iPhone con iOS 27.2. L'accesso è riuscito dopo diverse modifiche. Non è stato possibile attribuire il risultato alla sola PR 15. Gli errori `-20970`, `-29004` e `-22410` possono ripresentarsi.

## Esito della prova su iPhone

| Verifica | Esito |
| --- | --- |
| Integrità del pacchetto V3 | Il digest SHA-256 dell'IPA corrisponde al valore nell'archivio. I cinque file della PR 15 e i due della diagnosi corrispondono alle modifiche previste. |
| Accesso a SideStore | Riuscito sul dispositivo di prova. |
| **My Apps → LiveContainer → Refresh** | Operazione manuale completata senza errori visibili. |
| Riapertura di LiveContainer | L'app si è riaperta senza avvisi. |
| Estensione della scadenza | Non misurata. Il contatore indicava già sette giorni prima della prova. |
| Rinnovo automatico in background | Non verificato. |

Le build `+test20970` e `+diag2` sono prove precedenti. Per ripetere il test, usa il workflow V3 e controlla il suffisso di SideStore dopo l'installazione.

## Controllo su iPhone

1. Apri SideStore da LiveContainer. In fondo alla schermata cerca **+pr15v3**. Il numero 3.8.16 identifica solo LiveContainer.
2. Se l'accesso funziona, lascia invariati account, configurazione e abbinamento. Non serve uscire o azzerare i dati per provare il rinnovo.
3. Collegati al Wi-Fi e mantieni attivo il tunnel locale già funzionante. In **My Apps**, tieni premuto **LiveContainer** e scegli **Refresh** una volta. Se compare una richiesta di revoca dei certificati, annulla e controlla quali altre app usano il certificato.
4. Verifica l'esito dell'operazione. Riapri LiveContainer e controlla che SideStore sia ancora accessibile. Se il contatore indicava già **7 DAYS**, il numero da solo non prova che sia avvenuto un nuovo rinnovo. Controlla l'orario di scadenza del profilo prima e dopo, se disponibile.
5. Se usi la modalità senza JIT e manca il certificato, consulta la [guida di LiveContainer](https://github.com/LiveContainer/livecontainer.github.io/blob/main/docs/installation/lc_sidestore.md), alla voce **Import Certificate from SideStore**.

[LocalDevVPN è stata rimossa dall'App Store](https://github.com/jkcoxson/LocalDevVPN/blob/main/README.md). Se manca un tunnel funzionante, questa build include **Export WireGuard Config**. La [procedura della comunità](https://github.com/SideStore/SideStore/issues/1838) descrive l'uso del profilo locale con [WireGuard](https://apps.apple.com/it/app/wireguard/id1441195209). Conserva il profilo sul dispositivo. Evita di cambiare VPN durante una prova riuscita.

## Leggere la diagnosi

Apri **Client Config** nelle impostazioni di SideStore e scorri fino in cima. Il pannello **Diagnosi V2** si trova sopra **Interactive / Raw JSON**. Tocca **Verifica cache**. La V3 conserva il nome del pannello V2. Il controllo interroga il server HTTPS scelto e confronta fino a nove campi. Non effettua un accesso Apple e non applica le differenze. In modalità sul dispositivo il controllo remoto è sospeso.

| Indicatore | Cosa conta |
| --- | --- |
| R | Campi che resterebbero dalla cache precedente anche se assenti nella nuova risposta |
| C | Valori nuovi che la vecchia logica di unione nasconderebbe |
| D | Differenze tra i dati salvati e la risposta attuale |
| E | Differenze di D dovute a campi presenti solo in locale |
| A | Differenze che coincidono con il risultato della vecchia logica di unione |

`R0 C0 D1 E1 A0` indica un campo solo locale. Il conteggio non dice quale sia e non dimostra un errore. Con tutti zeri i dati confrontati coincidono, ma l'accesso può comunque fallire.

**Save as Overrides** compare solo se la risposta valida è diversa dai dati salvati. Confermando **Sostituisci**, applichi i valori ricevuti dal server. I campi personalizzati assenti sul server e le modifiche non salvate possono andare persi. Usa **Copia esito** per condividere i soli contatori. Tieni privati indirizzo Apple, password, codici, identificativi del telefono, file di abbinamento, profili, certificati, configurazioni e log completi.

## Compilare in un repository privato

1. Leggi il file [SideStore-V3-PR15.yml](SideStore-V3-PR15.yml) e i riferimenti alle dipendenze. Copialo nel percorso `.github/workflows/SideStore-V3-PR15.yml` di un tuo repository privato. Non aggiungere segreti personali.
2. Verifica di avere accesso al runner `xcode-27` con Xcode 27.2 in `/Applications/Xcode_27.2.app`. Servono anche Homebrew e accesso alle dipendenze esterne. Controlla i minuti macOS e gli eventuali costi del piano. In assenza di un runner compatibile il lavoro può restare in coda.
3. In **Actions → SideStore V3 PR15 → Run workflow** seleziona il ramo che contiene il file. Il workflow parte manualmente. Esegue test Swift con dati fittizi, compila e verifica la struttura del pacchetto.
4. A esecuzione riuscita, apri **Summary → Artifacts**. L'archivio di prova ha una conservazione prevista di tre giorni. Include l'IPA, il suo SHA-256, le revisioni, due patch e i test della diagnosi. Mantieni l'archivio privato. Prima di cambiare la visibilità del repository verifica anche le esecuzioni precedenti. GitHub rende visibili [cronologia e log di Actions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility) e consente agli utenti autenticati con accesso in lettura di [scaricare gli artefatti disponibili](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).
5. Per un controllo facoltativo su un computer con Python 3, scarica [verifica.py](verifica.py) da questo repository. Salvalo accanto allo ZIP di Actions ancora compresso e, da quella cartella, esegui il comando seguente.

```sh
python3 verifica.py LiveContainer-SideStore-V3-PR15.zip
```

Il controllo legge l'archivio localmente. Il digest interno segnala incoerenze tra file dello stesso pacchetto. Per verificare la provenienza usa anche il riepilogo di una tua esecuzione fidata. Un archivio coerente non certifica la sicurezza del codice, la firma sul dispositivo o l'accesso Apple.

## Segnalare un problema

Indica il suffisso di SideStore, la versione di LiveContainer, l'operazione tentata e l'eventuale codice di errore. Per la diagnosi della cache bastano i cinque contatori. Evita di condividere schermate del login o file esportati dal telefono.

## Revisioni e crediti

| Componente | Revisione |
| --- | --- |
| [LiveContainer](https://github.com/LiveContainer/LiveContainer) | [8db9124](https://github.com/LiveContainer/LiveContainer/commit/8db91242de6e8aba139bbb97dcd897dc7ea6294b) |
| [SideStore integrato](https://github.com/LiveContainer/SideStore) | [6c257ac](https://github.com/LiveContainer/SideStore/commit/6c257acf15ef95a47759aaf4ff73819d5305d03a) |
| [SideSign](https://github.com/SideStore/SideSign) | [752d1ef](https://github.com/SideStore/SideSign/commit/752d1ef602aa792a432ffa1e71646dc1ecf7363c) → [963bb45](https://github.com/SideStore/SideSign/pull/15/commits/963bb456041407535948aed989185cce8c129073) |
| [dylibify](https://github.com/LiveContainer/dylibify) | [1.0](https://github.com/LiveContainer/dylibify/releases/tag/1.0) |

Il workflow verifica le revisioni principali. Le dipendenze di compilazione possono cambiare e produrre binari diversi. I rispettivi progetti mantengono le proprie licenze. Prima di ridistribuire una build, verifica le condizioni di tutti i componenti, i relativi avvisi e i sorgenti corrispondenti. Questo progetto non è una release ufficiale di LiveContainer o SideStore.

Le revisioni selezionate di [LiveContainer](https://github.com/LiveContainer/LiveContainer/blob/8db91242de6e8aba139bbb97dcd897dc7ea6294b/LICENSE) e del [fork di SideStore](https://github.com/LiveContainer/SideStore/blob/6c257acf15ef95a47759aaf4ff73819d5305d03a/LICENSE) includono la GNU AGPL v3. Il [README di SideSign](https://github.com/SideStore/SideSign/blob/963bb456041407535948aed989185cce8c129073/README.md#license) indica la GNU GPL v3. Questi riferimenti riguardano i componenti originali.
