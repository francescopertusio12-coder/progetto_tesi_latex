# Avvio della chat di scrittura dell'introduzione (capitolo 1)

*Scritto il 14 dicembre 2026; aggiornato il 15 dicembre alle 11:40, dopo la stesura e l'inserimento della sezione 1.1. Da leggere insieme a `stato_tesi.md` (sezioni 1, 2, 6, 7 e 12).*

## Stato
- **1.1 Context and motivation: completa.** Cinque paragrafi, inseriti in `capitoli/01_introduzione.tex` il 14 e 15 dicembre. Il capitolo ha titolo "Introduction" e label `ch:intro`; la sezione ha label `sec:intro_context`.
- Le fonti frase per frase, con le pagine, sono nei commenti di `capitoli/bozza_01_intro.tex`. Le versioni intermedie sono in `claude/backup/`.
- Voci aggiunte a `references.bib`: `spalart2016`, `drikakis2016`, `slotnick2014`, `goc2021`, `choi2012`, `bernardini2021` (versione pubblicata su CPC), `bernardini2023`.
- Due TODO nel capitolo, da trasformare in `\ref` quando esisteranno le label: "discussed later in this chapter" (paragrafo 2, verso la 1.2) e "in the next chapter" (paragrafo 3, verso il capitolo 2).
- Tesi intera compilata il 15 dicembre: 50 pagine, nessun errore, riferimento indefinito o overfull.
- 15 dicembre, 11:52: paragrafo 3 accorciato su richiesta di Francesco (tolti gli esponenti di Choi e Moin e il profilo alare con "uno-tre ordini di grandezza"; tenuti l'inciso sui vortici grandi che portano l'energia, la sigla DNS e la crescita lineare dei punti per la WMLES, che serve al paragrafo 4).
- **Prossimo passo:** sezione 1.2, in una chat nuova.

## Come lavorare (regole e lezioni della 1.1)
- Un paragrafo alla volta:
  1. si presenta a Francesco la struttura frase per frase, con le fonti (la vuole vedere prima del testo);
  2. si rilegge nel PDF ogni affermazione da citare e si scrive la bozza in `capitoli/bozza_01_intro.tex`;
  3. si inserisce nel capitolo solo dopo l'ok (backup, sostituzioni esatte, compilazione).
- Stile voluto, emerso dalle revisioni:
  - discorso generale e lineare, semplice e chiaro, con le citazioni a sostegno delle affermazioni; non una sequenza di frasi prese dai paper e incollate;
  - niente dettagli tecnici superflui (efficienze di scaling, linguaggi di programmazione, numeri di contorno);
  - un solo esempio per concetto, il più vicino alla tesi (per esempio il buffet transonico, non lo "stallo ad alta velocità").
- Niente previsioni datate riferite ad anni ormai passati (Chapman e la LES negli anni '90, l'exaflop "atteso per il 2025"): si scrivono solo fatti.
- Distinguere sempre la LES risolta a parete (impraticabile ai Reynolds di volo) dalla WMLES (praticabile). Non scrivere "LES di un velivolo completo" senza dire quale.
- Le stime degli autori si riportano con le loro condizioni (per esempio Goc: N ∝ Re, risorse aumentate insieme alla griglia).
- Dentro ogni `\cite` le chiavi vanno in ordine alfabetico: lo stile `sapthesis` numera la bibliografia in ordine alfabetico e non riordina i numeri.
- Termini: "WMLES" e "scale-resolving"; evitare "high fidelity".
- La VM di `device_bash` sul Mac non ha siunitx: la compilazione di prova si fa nel workspace cloud, con i file del progetto copiati lì.

## Struttura (approvata il 14 dicembre; la 1.1 com'è stata scritta)
**1.1 Context and motivation** (fatta)
1. Progetto aerodinamico tra gallerie e CFD; la crociera come applicazione più consolidata, con flusso attaccato e RANS accurate; le condizioni ai margini dell'inviluppo sono più difficili (`drikakis2016`, `spalart2016`, `slotnick2014`, `goc2021`).
2. Fuori dalla crociera lo strato limite separa; i flussi separati sono il punto debole delle RANS; il buffet transonico come caso di interesse diretto, con cui il paragrafo si chiude (`slotnick2014`, `spalart2016`). Il 15 dicembre è stata tolta la frase finale sul Grand Challenge 1 del Vision 2030 (LES di un velivolo completo): poteva confondere con il paragrafo 3 ed era un obiettivo datato.
3. Simulazioni scale-resolving e LES; costo della LES risolta a parete; la WMLES è praticabile perché i punti crescono solo linearmente con il Reynolds (`slotnick2014`, `spalart2016`, `choi2012`, `goc2021`). Versione breve: niente esponenti né numeri.
4. Dalle CPU alle GPU: crescita del calcolo, parallelismo, rallentamento del singolo processore, sistemi CPU+GPU, codici da adattare; WMLES di Goc et al. su GPU (`drikakis2016`, `spalart2016`, `bernardini2021`, `slotnick2014`, `goc2021`). Dal 15 dicembre, 12:07, Goc è in una sola frase (velivolo completo in condizioni di galleria, meno di un giorno, costo molto minore che su CPU): tolti celle, ore, costo monetario e stima per il volo.
5. STREAmS (`bernardini2021`, `bernardini2023`) e la versione per griglie non strutturate usata nella tesi, senza citazione.

**1.2 The NASA Common Research Model and transonic buffet** (prossima)
6. Il CRM: geometria pubblica, nata per il DPW-IV, dati di più gallerie; il DPW-7 si è spostato verso la separazione indotta dall'urto.
   - Fonti: `vassberg2008`, `vassberg2010` (riassunto del DPW-IV), `rivers2015`, `cartieri2017` (già nel .bib e verificati per il capitolo 2); Ueno et al. 2013 e Tinoco et al. 2023 (da verificare nei PDF).
   - Solo il ruolo del CRM: la 2.1 lo descrive già (evitare ripetizioni; decidere poi se snellire la 2.1). Geometria e condizioni restano nella 2.2.
7. Il buffet come fenomeno: oscillazioni d'urto autosostenute legate alla separazione, che limitano l'inviluppo di volo; perché serve un calcolo instazionario.
   - Fonte: Giannelis et al. 2017 (da verificare nel PDF).
   - Qui va la definizione del buffet: nella 1.1 è solo nominato. Niente meccanismi che Francesco non saprebbe difendere.
8. Le misure di Koike sul CRM in scala 80% nella galleria JAXA 2 m × 2 m. Fonti: Koike et al. 2016 (`koike2016`, PDF in `paper_introduzione/`), Ueno et al. 2013.
9. Simulazioni del buffet sul CRM: eventualmente una frase sui metodi ibridi RANS-LES (Schulte am Hülse et al. 2020, non scaricato), poi le WMLES (Ghate et al. 2021, non scaricato; Tamaki e Kawai 2024, scaricato). Nessuna affermazione di primato. Qui può servire la rassegna "Industrial LES" del 2025 (non scaricata).

**1.3 Objectives and structure of the thesis** (da scrivere per ultima, dopo i capitoli WMLES)
10. Obiettivo: validare STREAmS, prima con RANS in crociera, poi con WMLES del buffet confrontate con Koike e con il lavoro WMLES di riferimento.
11. Struttura dei capitoli 2–6.

## Fonti
PDF in `~/Desktop/file_tesi_utili/paper_introduzione/`: a ogni sessione chiedere a Francesco l'accesso in sola lettura.

| File | Articolo | Chiave | Stato |
|---|---|---|---|
| `spalart_venkat_2016.pdf` | Spalart e Venkatakrishnan, Aeronaut. J. 120(1223), 209–232, 2016 | `spalart2016` | nel .bib, usato nella 1.1 |
| `slotnick_2014.pdf` | Slotnick et al., CFD Vision 2030 Study, NASA/CR-2014-218178 | `slotnick2014` | nel .bib, usato nella 1.1 |
| `drikakis_kwak_2016.pdf` | Drikakis, Kwak e Kiris, Aeronaut. J. 120(1223), 13–36, 2016 | `drikakis2016` | nel .bib, usato nella 1.1 |
| `choi_moin_2012.pdf` | Choi e Moin, Phys. Fluids 24, 011702, 2012 | `choi2012` | nel .bib, usato nella 1.1 |
| `goc_2021.pdf` | Goc et al., Flow 1, E14, 2021 | `goc2021` | nel .bib, usato nella 1.1 |
| `bernardini_2021.pdf` | Bernardini et al., STREAmS, CPC 263, 107906, 2021 (versione pubblicata, sostituita al preprint il 15 dicembre) | `bernardini2021` | nel .bib, usato nella 1.1 |
| `bernardini_2023.pdf` | Bernardini et al., STREAmS-2.0, CPC 285, 108644, 2023 | `bernardini2023` | nel .bib, usato nella 1.1 |
| `giannellis_2017.pdf` | Giannelis, Vio e Levinski, Prog. Aerosp. Sci. 92, 39–84, 2017 | `giannelis2017` (proposta) | da verificare; paragrafo 7 |
| `Unsteady Pressure Measurement of Transonic Buffet on NASA Common Research Model.pdf` | Koike, Ueno, Nakakita e Hashimoto, AIAA 2016-4044 | `koike2016` (già nel .bib) | da verificare; paragrafo 8 |
| `ueno_2013.pdf` | Ueno et al., AIAA 2013-0493 | `ueno2013` (proposta) | da verificare; paragrafi 6 e 8 |
| `tamaki-kawai-2024-...pdf` | Tamaki e Kawai, AIAA J. 62(7), 2489–2504, 2024 | `tamaki2024` (proposta) | da verificare; paragrafo 9 e 1.3 |
| `tinoco-2023-summary-data-...pdf` | Tinoco et al., riassunto del DPW-7, AIAA 2023-3492 | `tinoco2023` (proposta) | da verificare; paragrafo 6 |

## Fatti verificati e correzioni (14–15 dicembre)
- **Choi e Moin:** i "da uno a tre ordini di grandezza" valgono per un profilo (allungamento 4, senza separazione) da Re_c = 10^7 in su, non per un velivolo completo. A Re_c = 10^6 la Table I dà numeri vicini (3.6×10^7 contro 5.2×10^7): il vantaggio della WMLES vale ai Reynolds di volo. Possibile domanda all'esame: perché la WMLES al Reynolds di Koike (1.5×10^6)? Risposta da preparare, magari con il relatore.
- **Bernardini 2021:** la versione pubblicata dà un'efficienza di weak scaling oltre il 97% su 1024 GPU (il preprint diceva "ideale fino a 2048"). Il confronto "una P100 ≈ 330 core KNL" era solo nel preprint: non usarlo. A p. 2: CPU e MPI standard per vent'anni, tendenza verso le GPU, efficienza energetica.
- **Goc et al. 2021:** JSM in atterraggio, M = 0.172, Re_c = 1.96×10^6 (p. E14-4). Table 1 (p. E14-17): 157 M celle, 7.5 giorni su 2000 core CPU contro 7 ore su 96 V100. Costo monetario fino a un ordine di grandezza minore (p. E14-4). La stima per il volo (Reynolds dieci volte più alto) è condizionata a N ∝ Re e a risorse aumentate insieme alla griglia (p. E14-17).
- **Pagine:** Spalart, certificazione a p. 214 (non 213), calcolo p. 222, WMLES p. 224, buffet p. 226. Vision 2030: limiti delle RANS p. 1 e p. 4, CPU/GPU p. 9, sez. 5.2 p. 12, Grand Challenge 1 p. 20.
- **TOP500:** verificato (Frontier primo sistema exascale, giugno 2022, CPU e GPU AMD), ma tolto dal testo perché non serviva al discorso.
- **Tamaki e Kawai 2024 (verificato nel PDF il 15 dicembre):** WMLES del CRM sul supercalcolatore Fugaku, cioè su CPU e non su GPU. Griglie da 2.2 e 9.4 miliardi di celle, 36,864 e 145,152 core CPU, circa 27 e 65 h per 30.8 c/u∞ dopo il transitorio. Per questo non va nel paragrafo 4 (esempio GPU); resta per il paragrafo 9 e per un eventuale confronto di costo con STREAmS su GPU nel capitolo WMLES.
- **Letti solo online, da verificare quando si usano:**
  - Giannelis: buffet = oscillazioni d'urto ampie e autosostenute, legate a strati separati in modo intermittente; limita l'inviluppo.
  - Koike: galleria JAXA 2 m × 2 m, CRM 80%, M = 0.85, Re_c = 1.5×10^6 (dalle slide JAXA). Le sue misure sono il riferimento del caso 2 del gruppo buffet del DPW-8/AePW-4: per ora solo presentazioni, non citabili.
  - Tamaki e Kawai 2024: secondo Lusher et al. prima WMLES del CRM in buffet, a Re 1.5×10^6. Controllare l'incidenza (tesi: 4.87°).
  - DPW-7: M = 0.85 e C_L = 0.58, sopra il C_L di progetto, dove inizia la separazione indotta dall'urto.
  - Goc et al. 2023: WMLES del CRM transonico, ma l'inizio del buffet è valutato su un NACA 0012, non sul CRM.
  - Rassegna "Industrial LES" 2025: RANS male vicino allo stallo; nove dei primi dieci sistemi TOP500 del 2023 con CPU e GPU; WMLES del CRM in transonico (Ghate et al. 2021, Tamaki e Kawai 2024, Maeyama et al. 2024).
- **Spunti non verificati** (servirebbero i PDF): Salvadore, Bernardini e Botti 2013 (J. Comput. Phys. 235, 129–142), primo solutore GPU del gruppo; "High-speed turbulent flows towards the exascale: STREAmS-2 porting and performance" (arXiv 2304.05494).

## Decisioni e domande aperte
- **Versione non strutturata di STREAmS:** l'articolo non è ancora sottomesso e non si cita (decisione di Francesco del 15 dicembre). Da chiedere al relatore se aggiungere "in preparation" o una nota. Si può usare come spunto per il capitolo 3, scrivendo con parole proprie e senza riportare risultati o figure inediti senza l'ok degli autori.
- **Ripetizioni con il capitolo 2:** l'introduzione dice solo perché (la LES risolta a parete costa troppo, la WMLES è praticabile, punti lineari con il Reynolds). Il capitolo 2 dice come: scale viscose, esponenti e numeri di Choi e Moin (Re^13/7 contro Re per la WMLES, Table I), modello di parete; con un rimando all'indietro e senza riscrivere le stesse frasi.
- **Lunghezza:** Francesco vuole un'introduzione asciutta; per la 1.2 partire già da paragrafi brevi.
- Figura nell'introduzione? Non deciso: la vista del CRM c'è già nella 2.1 (`fig:val_crm_iso`).
- Lavoro WMLES di riferimento: probabilmente Tamaki e Kawai 2024, da confermare con il relatore.
- Modello di sottogriglia e modello di parete delle WMLES: stato, sezione 12, punto 19.
- Titolo "Conclusioni" ancora da portare in inglese (stato, sezione 12, punto 12).

## File e coordinamento
- Capitolo: `capitoli/01_introduzione.tex`. Bozza: `capitoli/bozza_01_intro.tex`, che contiene i paragrafi 1–5 con le fonti; le voci .bib in fondo sono tutte già in `references.bib`. Per la 1.2 si continua nella stessa bozza.
- `MAIN_TESI.tex` include i capitoli con `\include{capitoli/...}` e non è ancora riorganizzato per i sei capitoli (stato, sezione 12, punto 20): non farlo senza chiedere.
- Prima di aggiornare `stato_tesi.md`, rileggerlo e cambiare solo la parte dell'introduzione: altre chat (per esempio quella della 2.9) possono averlo modificato.
