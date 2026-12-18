# Avvio della chat di scrittura della sezione 2.9 (Validation of STREAmS)

*Scritto il 10 dicembre 2026. Da leggere insieme a `stato_tesi.md`, sezioni 8, 8.1 e 8.2.*

## Obiettivo e regola principale
- Scrivere subito una bozza della 2.9 con i risultati del run STREAmS di settembre, mentre il run con la viscosità corretta aspetta la coda di Space (decisione di Francesco del 10 dicembre). Serve a capire come presentare i risultati e se manca qualche figura.
- **I numeri di settembre sono segnaposto:** vengono da un run con Re ≈ 4.52×10⁶ invece di 5×10⁶ e non devono restare in tesi. Nella bozza ogni numero che viene dal run di settembre va dentro una macro, così si ritrovano tutti con una ricerca:
  ```
  \providecommand{\sett}[1]{\textcolor{red}{#1}}   % numeri del run di settembre, da sostituire
  ```
  (xcolor è già caricato da tikz). Restano fuori dalla macro solo i numeri che non dipendono dal run: condizioni, mesh, setup, valori di Fluent.
- Quando arrivano i numeri del run nuovo non basta sostituirli: anche le frasi qualitative (urto più a valle, attrito, $C_M$) possono cambiare, quindi la sezione va riletta per intero.
- Bozza in `capitoli/bozza_2_9_streams.tex`; si inserisce nel capitolo solo dopo l'ok di Francesco (regole del progetto). Nel .tex c'è già lo scheletro: `\section{Validation of STREAmS}` con `\label{sec:val_streams}` e le sottosezioni vuote "Solver and setup" e "Comparison with Fluent and experimental data".

## Cosa leggere prima di scrivere
- `stato_tesi.md`, sezioni 3, 6 (DPW-IV), 8, 8.1, 8.2.
- Nel capitolo: 2.4 (Numerical setup, per non ripetere quello che c'è già e per lo stile), 2.7 (Turbulence model sensitivity: è il modello per struttura, tabella e figura, ed è la sezione dove Fluent SA viene presentato come riferimento per la 2.9), la fine della 2.6 per i rimandi a `sec:val_cruise_exp`.

## Impostazione concordata (10 dicembre)
- Nucleo: STREAmS SA contro Fluent SA, stessa mesh, stesso modello, stessa α. È il confronto importante. ETW e DPW-IV restano sullo sfondo, con rimando alla 2.6.4 per le cause degli scarti con le misure, come nella 2.7. Il DPW-IV è a $C_L$ = 0.5: con lo scarto di $C_L$ di STREAmS il $C_D$ non si confronta direttamente. Fluent SA sta dentro la dispersione del DPW-IV per la resistenza (+5 counts, circa una σ); il $C_M$ è a circa 1.7 σ.
- Nessuna causa dello scarto STREAmS–Fluent, perché non l'abbiamo identificata. Si possono elencare in modo fattuale le differenze di setup: schema numerico (AEC + HLLC con sensore contro il second'ordine di Fluent), variante della SA (da verificare), ν̃ al far field (ν̃/ν = 5 in STREAmS, nel sorgente di oggi; rapporto di viscosità 10 in Fluent), distanza dalla parete calcolata fino a circa 2.7 m.
- Convergenza: figura con tutta la storia di $C_L$ e $C_D$ (settembre + run nuovo, linea verticale a 100,100), senza le colonne 4–5 di `progress.out` (non sappiamo cosa siano). Serve una frase: le prime 100,000 iterazioni sono state calcolate con una viscosità più alta (Re ≈ 4.5×10⁶), poi il calcolo è proseguito con quella corretta. Una frase sull'oscillazione della resistenza di pressione (ampiezza, media usata), senza causa.
- Costi di calcolo: rimandati.
- Possibile aggiunta futura: run STREAmS a pari $C_L$ (α ≈ 2.27°). Se si fa, il paragrafo sulla resistenza cambia.

## Proposta di struttura (da discutere con Francesco)
1. Apertura (un paragrafo): perché si valida STREAmS (è il solutore delle WMLES dei capitoli successivi); confronto RANS SA sulla stessa griglia e alla stessa condizione della 2.7.
2. **Solver and setup:** il solutore (versione non strutturata, GPU, volumi finiti); trasferimento della mesh (Fluent → CGNS → 8 partizioni, stesse 27,558,305 celle); setup numerico (Runge–Kutta di Wray a tre stadi low-storage, local time stepping, CFL 1.2; flusso convettivo AEC più HLLC con sensore; Venkatakrishnan; gradienti ai minimi quadrati; SA; contorni; distanza dalla parete); hardware (1 nodo, 8 H100); convergenza con la figura e la media usata.
   - **Prima di scrivere questa parte servono informazioni dal relatore o da chi sviluppa il codice** (stato 8.1, "Da recuperare"): descrizione dello schema (cosa sia "AEC", ruolo del sensore), variante della SA, tipo 8 = parete adiabatica?, tipo 9 = far field di che tipo?, eventuale articolo da citare. Non scrivere dettagli che Francesco non sa difendere: nel dubbio, chiedere o descrivere a livello più generale.
3. **Comparison with Fluent and experimental data:** tabella e testo sui coefficienti (totali e componenti); figura dei $C_p$ e testo (accordo lontano dagli urti, posizione dell'urto, η 0.950); collocazione rispetto a ETW e DPW-IV con rimando alla 2.6.4.

## Numeri di settembre disponibili (da mettere in `\sett{}`)
Tutti nella sezione 8.2 di `stato_tesi.md`. In breve:
- STREAmS: $C_L$ 0.5220, $C_D$ 293.5 (p 168.0, f 125.5), $C_M$ −0.053. Fluent SA: 0.5052, 277.0 (153.0, 123.9), −0.051.
- Differenze: $C_L$ +0.0167 (+3.3%, circa 0.11–0.12° di α), quasi tutta sull'ala; $C_D$ +16.5, di cui +15.0 di pressione (ala +12.7); attrito +1.5 (fusoliera +3.8, ala −1.7, coda −0.6); $C_M$ −0.0023 (ala −0.0091, coda +0.0071).
- $C_p$: scarto quadratico medio lontano dagli urti 0.007–0.018 sul dorso, 0.005–0.006 sul ventre; urto più a valle di 2–2.5% della corda fino a η 0.603 e del 4.4% a 0.846; a 0.950 stessa posizione, aspirazione −0.74 contro −0.70.
- Convergenza: $C_L$ costante entro circa 1e-4 nelle ultime 5000 iterazioni; resistenza di pressione oscillante con scarto quadratico 0.44 counts e periodo circa 2500 iterazioni; attrito fermo. Nel run di settembre le medie di parete sono sulle ultime 100 iterazioni; nel run nuovo saranno su circa 5000.

## Figure e tabella
- Prodotte su daitarn in `~/PERTUSIO/WBT_MEDIA_27mln/post_2_9/` (versione di settembre): `fig_cp_streams.pdf` (approvata), `fig_streams_conv.pdf` (rigenerata senza `--res`: solo $C_L$ e $C_D$), `tab_streams.tex` (formato approvato, didascalia in bozza, label `tab:val_streams`).
- Per compilare la bozza, dal Mac:
  ```
  scp melissa@daitarn:~/PERTUSIO/WBT_MEDIA_27mln/post_2_9/fig_cp_streams.pdf melissa@daitarn:~/PERTUSIO/WBT_MEDIA_27mln/post_2_9/fig_streams_conv.pdf ~/Desktop/progetto_tesi_latex/figure/
  mkdir -p ~/Desktop/progetto_tesi_latex/claude/script_streams/settembre
  scp melissa@daitarn:~/PERTUSIO/WBT_MEDIA_27mln/post_2_9/tab_streams.tex ~/Desktop/progetto_tesi_latex/claude/script_streams/settembre/
  ```
  Le due figure sono la versione di settembre: verranno sovrascritte da quelle del run nuovo (meglio non farne commit finché non sono definitive).
- Label proposte: `fig:val_streams_conv`, `fig:val_streams_cp`, `tab:val_streams`.
- Didascalie: dire che le due soluzioni usano il modello di Spalart–Allmaras sulla stessa griglia, alla stessa α; che i $C_p$ di STREAmS sono presi ai centri delle facce di parete entro ±25 mm dalla stazione, quelli di Fluent da un taglio con un piano; ETW come nella 2.7 ($\alpha = \SI{2.88}{\degree}$, $C_L = 0.498$).

## Cose che possono mancare (da valutare scrivendo)
- Piani di Mach di STREAmS a η 0.502 e 0.846 (dal job finale del run nuovo, se si attivano le slice).
- Contour del $C_p$ di STREAmS sulla superficie (non previsto finora).
- Eventuale run a pari $C_L$.
