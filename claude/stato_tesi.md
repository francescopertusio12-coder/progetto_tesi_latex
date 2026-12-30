# Stato della tesi: documento di riferimento

*Ultimo aggiornamento: 30 dicembre 2026 (**5.3 rivista sui recap di `ricostruzione_mesh`**, punto 28; prima, il 29 dicembre: capitolo 5: scaletta approvata, **sezione 5.2 completa** (5.2.1, 5.2.2 e 5.2.3 inserite in `capitoli/03_risultati_discussione.tex`), **5.3 Computational grid inserita**, prossima la 5.4 sul setup numerico, sezione 12, punti 26 e 28; **revisione di tutta la tesi** applicata in gran parte (elenco ed esito in `claude/revisione_tesi_20261229.md`), sezione 12, punto 27; capitolo 2, Turbulence modelling: **testo completo**, sezioni 2.1-2.7 inserite in `capitoli/02_turbulence.tex`; resta la rilettura finale di Francesco, con `claude/avvio_capitolo2.md`; arrivato il riassunto del setup delle WMLES, sezione 12, punto 19; tempi: circa 10 giorni per finire tutta la tesi; incidenza delle WMLES 4.84°). Da aggiornare a fine di ogni sessione di lavoro.*

## 1. Dati generali
- **Autore:** Francesco Pertusio, matricola 1985385, LM in Ingegneria Aeronautica, Sapienza Università di Roma, a.a. 2025/2026.
- **Relatore:** Prof. Matteo Bernardini.
- **Titolo scelto** (concordato con il relatore): *GPU-Accelerated Wall-Modeled Large-Eddy Simulations of the NASA Common Research Model*.
  - Indicazioni del relatore: usare "WMLES" invece di "high fidelity"; non serve nominare STREAmS; no ad "Assessment".
  - **Da fare:** in `MAIN_TESI.tex` c'è ancora il vecchio titolo in italiano ("Analisi CFD multi-fedeltà del NASA Common Research Model: …"), anche in `pdftitle`.
  - **Decisione aperta:** il titolo usa "Modeled" (americano), mentre il testo è in inglese britannico.
- **Obiettivo:** validare STREAmS, il solutore GPU in uso alla Sapienza.
  1. **Capitolo RANS** (oggi capitolo 2, diventerà il 4; struttura nella sezione 2): RANS stazionarie del CRM in crociera, con Fluent e con STREAmS.
  2. **Capitolo WMLES** (capitolo 5): WMLES del buffet a M = 0.85, α = 4.84° (confermato da Francesco il 20 dicembre; prima qui c'era 4.87°, che è il valore di Tamaki e Kawai), confrontate con le misure instazionarie di Koike et al. (2016, chiave `koike2016`) e con un lavoro WMLES di letteratura (da definire nel .bib).
     - Le WMLES sono ancora in corso e l'esito non è garantito.

## 2. Struttura del documento e avanzamento
- **Classe e preambolo:**
  - classe `sapthesis`; file principale `MAIN_TESI.tex`, capitoli in `capitoli/`;
  - pacchetti: siunitx, subcaption, tikz, graphicx (`\graphicspath{{figure/}}`), hyperref, microtype, array; `\raggedbottom`.
- **Titoli dei capitoli:** mescolati fra italiano e inglese ("Introduzione", "Conclusioni"), da uniformare in inglese. L'abstract è da scrivere.
- **Struttura della tesi in sei capitoli** (decisa da Francesco con il relatore; discussa con Claude il 12 e il 14 dicembre, schema approvato da Francesco il 14):
  1. **Introduction** (`01_introduzione.tex`, oggi segnaposto in italiano). Percorso: utilità crescente della CFD nel settore aerospaziale e crescita della potenza di calcolo → simulazioni scale-resolving su configurazioni complete (il costo vicino alla parete in una frase, con fonte e rimando al capitolo 2) → codici su GPU, solo citati, STREAmS compreso → il CRM e la sua utilità (solo il ruolo: geometria e condizioni restano nella 2.2) → il buffet come fenomeno (cos'è, perché limita l'inviluppo di volo, perché chiede un calcolo instazionario) e le misure di Koike → obiettivi e struttura della tesi, da scrivere per ultimi.
     - Volontà di Francesco: introduzione breve, su cui abbia il controllo, senza approfondire cose che non conosce. Lunghezza non fissata (stima di Claude: circa 4–5 pagine). Le affermazioni impegnative (costo della LES, crescita del calcolo) si appoggiano a fonti.
     - Termini: "WMLES" e "scale-resolving" invece di "high fidelity" (indicazione del relatore per il titolo, estesa al testo).
     - Istruzioni per la chat dedicata: `claude/avvio_introduzione.md`.
     - 14 dicembre pomeriggio: struttura (sezioni 1.1–1.3, circa 11 paragrafi) e piano del paragrafo 1 approvati da Francesco. PDF delle fonti in `~/Desktop/file_tesi_utili/paper_introduzione/`; fatti verificati, chiavi .bib proposte e fonti consigliate non ancora scaricate in `claude/avvio_introduzione.md`. Si scrive in una chat nuova, cominciando dal paragrafo 1.
     - 14–15 dicembre: sezione 1.1 (Context and motivation, cinque paragrafi) scritta con Francesco e inserita in `01_introduzione.tex`, che ora ha titolo "Introduction" e label `ch:intro`, `sec:intro_context`; sette voci nuove nel .bib. Stato, regole di stile emerse e piano della 1.2 in `claude/avvio_introduzione.md`; la 1.2 si scrive in una chat nuova.
     - 19–20 dicembre: sezione 1.2 ("Transonic buffet and the NASA Common Research Model", `sec:intro_buffet`) scritta con Francesco e inserita: sei paragrafi (buffet in tre, riscritti il 21 dicembre con aggancio alla 1.1 e descrizione più completa; CRM, misure di Koike, WMLES di Tamaki e Kawai), fonti `giannelis2017`, `tamaki2024`, `vassberg2008`, `tinoco2023`, `koike2016`. Dettagli, scelte e materiale per i capitoli 4 e 5 in `claude/avvio_introduzione.md`. Il 21 dicembre inserita anche la 1.3 (`sec:intro_objectives`): obiettivo e collocazione in due paragrafi, struttura dei capitoli in versione provvisoria.
  2. **Turbulence modelling** (`capitoli/02_turbulence.tex`, label `ch:turbulence`; fonti in `capitoli/bozza_02_turbolenza.tex`). **Struttura approvata da Francesco il 22 dicembre:** 2.1 Governing equations (inserita il 24 dicembre); 2.2 Turbulence and its scales (inserita il 24 dicembre); 2.3 Laminar and turbulent boundary layers (inserita il 26 dicembre, con `fig_law_of_wall.pdf`; titolo e strato limite laminare su richiesta di Francesco); 2.4 From direct simulation to turbulence modelling (inserita il 27 dicembre: solo DNS, costo e passaggio ai modelli); 2.5 RANS modelling (introduzione e 2.5.1 Averaged equations, 2.5.2 The Boussinesq hypothesis, fonte Wilcox 2006, 2.5.3 The Spalart-Allmaras model, fonte Spalart e Allmaras 1994, e 2.5.4 The k-omega SST model, fonte Menter 1994, tutte inserite il 27 dicembre); 2.6 Large-eddy simulation (inserita il 28 dicembre: equazioni filtrate, fonte Martin et al. 2000; WALE, fonte Nicoud e Ducros 1999; risoluzione vicino a parete; figura `fig_energy_spectrum.pdf`); 2.7 Wall-modelled LES (inserita il 28 dicembre, `sec:turb_wmles`: idea e costo, 2.7.1 The equilibrium wall model, 2.7.2 Matching height, 2.7.3 Application to the present flow; fonte Larsson et al. 2016; figura `fig_wmles_schema.pdf`; dettagli in `claude/avvio_capitolo2.md`). **Capitolo completo il 28 dicembre: 73 pagine in tutto, nessun errore.** Criterio: ogni sezione serve a un capitolo successivo e si approfondisce solo ciò che si usa. Contenuti: equazioni di Navier–Stokes compressibili (medie e filtri di Favre); il problema della turbolenza e il costo della DNS con il Reynolds; RANS con Spalart–Allmaras e k-ω SST (è il bersaglio del rimando della 2.4); LES con il modello di sottogriglia usato; il problema della parete (scale dello strato limite interno, numero di punti per WRLES e WMLES); WMLES (panoramica breve, poi il modello di STREAmS); facoltativo un paragrafo sui metodi ibridi RANS-LES (DES/DDES), molto usati nella letteratura sul buffet del CRM.
     - **Prossimo passo (22 dicembre):** si scrive in una chat nuova con `claude/avvio_capitolo2.md` (scaletta proposta, collegamenti con 1.1, 1.3, 2.4 e capitolo 5, domande da fare per prime, fonti candidate da verificare, proposta di riorganizzazione dei file).
  3. **STREAmS** (da valutare in corso d'opera; file da creare): volumi finiti su griglie non strutturate, flussi convettivi (AEC più HLLC con sensore), Runge–Kutta di Wray (local time stepping per le RANS, passo globale per le WMLES), GPU e MPI, catena della mesh da Fluent. È coerente con la v2 della 2.9, che tiene i dettagli del solutore fuori dalla 2.9.1. Dipende dalle informazioni sul codice da chiedere al relatore o a chi sviluppa STREAmS (sezione 8.3, "Per chiudere la 2.9"), più modello di sottogriglia e modello di parete.
  4. **Steady RANS Validation at Cruise Conditions**: l'attuale capitolo 2 (`02_metodologia_setup.tex`, `ch:rans_validation`), quasi completo. Le label restano. La 2.10 fa da passaggio verso il capitolo WMLES.
  5. **Capitolo WMLES del buffet** (titolo da definire): un capitolo solo, da dividere in setup e risultati solo se diventa lungo. **Scaletta approvata da Francesco il 29 dicembre:** 5.1 Introduzione (si scrive per ultima); 5.2 caso di prova e riferimenti; 5.3 griglia (preliminare prod3, suo limite, finale prod4); 5.4 setup numerico; 5.5 transitorio e finestra delle medie (qui entra prod3, come fase iniziale del calcolo); 5.6 campo medio; 5.7 strato limite e modello di parete; 5.8 parte non stazionaria; 5.9 costi; 5.10 discussione. RANS sulla mesh prod4 fuori dal capitolo (al massimo poche righe nella discussione). Incidenza 4.84° (4.87° è di Tamaki e Kawai). Guida e dati: `~/Desktop/file_tesi_utili/capitolo_5/` (`avvio_capitolo5.md`, `INDICE.md`). Prende il posto di "Discussion of Results" (`03_risultati_discussione.tex`, vuoto).
  6. **Conclusions** (`04_conclusioni.tex`): sintesi delle due validazioni, limiti, sviluppi futuri. Da scrivere per ultime, con l'abstract e il paragrafo finale dell'introduzione.
- **Numerazione:** nel resto di questo documento "capitolo 2", "2.6.4", "2.9" e simili restano la vecchia numerazione del capitolo RANS, che diventerà il capitolo 4. `capitoli/` e `MAIN_TESI.tex` non sono ancora riorganizzati (sezione 12).
- **Fonti candidate per i capitoli 1–3** (proposte da Claude a memoria il 12 dicembre; il 14 dicembre verificate in rete e in parte nei PDF: elenco aggiornato, con file e chiavi .bib, in `claude/avvio_introduzione.md`): NASA CFD Vision 2030 Study (Slotnick et al., 2014); Pope, *Turbulent Flows* (2000); Choi e Moin (2012), numero di punti per la LES vicino a parete; Larsson et al. (2016) e Bose e Park (2018), WMLES; Bernardini et al. (2021), STREAmS (per la versione non strutturata chiedere al relatore cosa citare); una rassegna sul buffet (per esempio Giannelis et al., 2017). Koike et al. (2016) è nel .bib; il PDF è in `~/Desktop/file_tesi_utili/paper_introduzione/` (riletto il 18–20 dicembre).

| Capitolo / sezione | Stato |
|---|---|
| 01 Introduction | 1.1 scritta e inserita (14–15 dicembre, cinque paragrafi); 1.2 scritta e inserita (19–21 dicembre, sei paragrafi); fonti frase per frase nei commenti di `capitoli/bozza_01_intro.tex`; 1.3 scritta e inserita il 21 dicembre (obiettivo in due paragrafi; struttura dei capitoli provvisoria, numeri finali da trasformare in `\ref`); istruzioni in `claude/avvio_introduzione.md` |
| **02 Steady RANS Validation at Cruise Conditions** (diventerà il capitolo 4) | in gran parte scritto |
| 2.1 Introduction and objectives | fatto |
| 2.2 Test case description (geometria, condizioni, dati di riferimento) | fatto; il 4 dicembre tolti frase e riga di tabella su Sclafani et al. ("three" → "two" references) e il rimando a `sec:val_turb` nella riga di Du di `tab:val_refdata` (la chiave `sclafani2010` resta nel .bib, non citata) |
| 2.3 Grid generation strategy | fatto, con figure |
| 2.4 Numerical setup | fatto; TODO rimando al capitolo di teoria sui modelli di turbolenza |
| 2.5 Mesh sensitivity analysis | fatto su $C_L$ e $C_D$; TODO confronto dei $C_p$ fra le mesh; test con la mesh da 47 M in sospeso |
| 2.6 Validation at cruise conditions (2.6.1 coefficienti, 2.6.2 $C_p$, 2.6.3 campo di moto, 2.6.4 fonti di discrepanza con gli esperimenti) | riorganizzata e inserita il 2 dicembre. Scelta: in 2.6.1 e 2.6.2 solo presentazione dei risultati e confronto, tutte le spiegazioni degli scarti nella 2.6.4. 2.6.1, 2.6.2, 2.6.3 e 2.6.4 riviste con Francesco e inserite il 3 dicembre (2.6.4: introduzione, supporto, transizione, deformazione, sintesi; il blocco sulle pareti è stato tolto e assorbito nell'introduzione); TODO rilettura finale della 2.6; TODO facoltativo: contour della separazione side-of-body |
| 2.7 Turbulence model sensitivity | inserita il 4 dicembre (approvata da Francesco): cinque paragrafi, `tab:val_turb` (Table 2.8), `fig:val_turb_cp` = `fig_cp_turb.pdf` (Figure 2.12). Scelta: solo confronto SST–SA dei propri run a pari α, niente paper, niente regioni separate; l'unico rimando all'ETW è la frase finale sull'urto esterno. Compilata in una copia: nessun errore, riferimento indefinito o overfull |
| 2.8 Angle-of-attack sweep | **inserita il 5 dicembre** (approvata da Francesco così com'era nella bozza `capitoli/bozza_2_8_alpha.tex`); compilata senza errori, riferimenti indefiniti o overfull. Nella stessa modifica, nella 2.5, "about 0.15 per degree" → "about 0.14 per degree" (pendenza dello sweep 0.144). Il 9 dicembre paragrafo d'apertura riscritto con Francesco (un punto solo può tornare per compensazione di errori; si controllano pendenza della portanza e crescita della resistenza; la pendenza è confrontabile con le gallerie nonostante lo spostamento in α; sviluppo dell'urto con α). Tolto per scelta di Francesco il rimando al buffet nell'apertura (resta nel paragrafo finale della 2.8.3). Tre sottosezioni: Lift, Drag, Pressure distributions (label `sec:val_alpha_lift`, `_drag`, `_cp`); `tab:val_alpha`, `fig:val_alpha_coeffs` = `fig_alpha_coeffs.pdf` (a CL–α, b CD–α, c polare, legenda nel quarto riquadro), `fig:val_cp_alpha` = `fig_cp_alpha.pdf` (η 0.283, 0.502, 0.846). Dettagli nella sezione 9 |
| 2.9 Validation of STREAmS | **inserita nel capitolo il 10 dicembre alle 17:15 (bozza v2, approvata da Francesco per l'inserimento, da ricontrollare nel PDF), con i numeri del run di settembre come provvisori** (commenti `% PROVVISORI` nel .tex). Storia: 9 dicembre: ricognizione del run STREAmS (sezione 8.1; viscosità sbagliata e distanza dalla parete troncata a 2.7 m, entrambe confermate). 10 dicembre: script, tabella e figure pronti e provati sul run di settembre (sezione 8.2); run con la viscosità corretta in preparazione su Space. **Decisione del 10 dicembre:** si scrive subito una bozza con i numeri di settembre come segnaposto ben marcati, da sostituire con quelli del run nuovo (e da rileggere per intero, perché anche le frasi qualitative possono cambiare). Chat dedicata, istruzioni in `claude/avvio_scrittura_2_9.md`. Nel .tex esiste già lo scheletro: `\section{Validation of STREAmS}` con `\label{sec:val_streams}`, sottosezioni "Solver and setup" e "Comparison with Fluent and experimental data" vuote. **10 dicembre sera: bozza scritta in `capitoli/bozza_2_9_streams.tex`, non inserita, da rivedere con Francesco** (sezione 8.3) |
| 2.10 Summary and implications for the unsteady analysis | da scrivere (`sec:val_summary`, vuota) |
| 03 Discussion of Results | vuoto; nella nuova struttura il suo posto lo prende il capitolo WMLES (5) |
| 04 Conclusioni | segnaposto; diventerà il capitolo 6 (Conclusions) |

- **Label principali del capitolo 2:**
  - sezioni: `sec:val_alpha`, `sec:val_alpha_lift`, `sec:val_alpha_drag`, `sec:val_alpha_cp`, `sec:val_turb`, `sec:val_intro`, `sec:val_testcase`, `sec:val_geometry`, `sec:val_flow`, `sec:val_refdata`, `sec:val_grid`, `sec:val_domain`, `sec:val_surfmesh`, `sec:val_volmesh`, `sec:val_gridquality`, `sec:val_setup`, `sec:val_mesh`, `sec:val_cruise`, `sec:val_cruise_coeffs`, `sec:val_cruise_cp`, `sec:val_cruise_flow`, `sec:val_cruise_exp`, `sec:val_streams`, `sec:val_summary`;
  - tabelle: `tab:val_refquantities`, `tab:val_flowconditions`, `tab:val_refdata`, `tab:val_meshparams`, `tab:val_setup`, `tab:val_gridfamily`, `tab:val_cruise`, `tab:val_turb`, `tab:val_alpha`; `tab:val_streams` (2.9, Table 2.10). Sezioni della 2.9: `sec:val_streams_setup`, `sec:val_streams_comp`.
- **Figure del capitolo 2, nell'ordine:**

| Figura | Label | File |
|---|---|---|
| Vista isometrica del CRM | `fig:val_crm_iso` | `fig_crm_iso.png` |
| Stazioni η | `fig:val_crm_eta` | `fig_crm_eta_stazioni.png`, con etichette tikz |
| Dominio | `fig:val_domain` | `fig_dominio.png` |
| Mesh di superficie | `fig:val_surfmesh` | `fig_mesh_radice_te`, `fig_mesh_base_te` |
| Sezione di mesh a η = 0.502 | `fig:val_section` | `fig_sez_intera`, `fig_sez_strato`, `fig_sez_te` |
| Bodies of influence | `fig:val_boi` | `fig_boi_dominio`, `fig_boi_ala` |
| $y^+$ | `fig:val_yplus` | `fig_yplus_alto` |
| Convergenza della mesh | `fig:val_meshconv` | `fig_mesh_conv.pdf` |
| Contour del $C_p$ | `fig:val_cp_contour`, (a) `_up`, (b) `_low` | `fig_cp_contour_alto.png` + `fig_cbar_cp.pdf`, `fig_cp_contour_basso.png` |
| $C_p$ alle sei stazioni | `fig:val_cp_cruise` | `fig_cp_cruise.pdf`, tre righe da due pannelli |
| Mach sulle sezioni η = 0.502 e 0.846 | `fig:val_mach` | `fig_mach_eta0502.png`, `fig_mach_eta0846.png`, `fig_cbar_mach.pdf` |
| $C_p$ SST contro SA (2.7) | `fig:val_turb_cp` | `fig_cp_turb.pdf` |
| Sweep: CL–α, CD–α, polare (2.8) | `fig:val_alpha_coeffs` | `fig_alpha_coeffs.pdf` |
| Sweep: $C_p$ a η 0.283, 0.502, 0.846 (2.8) | `fig:val_cp_alpha` | `fig_cp_alpha.pdf` |
| 2.9: convergenza (Figure 2.15) e $C_p$ STREAmS / Fluent SA / ETW (Figure 2.16) | `fig:val_streams_conv`, `fig:val_streams_cp` | `fig_streams_conv.pdf` (convergenza), `fig_cp_streams.pdf` ($C_p$ STREAmS / Fluent SA / ETW); versioni di settembre copiate in `figure/` il 10 dicembre (da Francesco in chat): **non farne commit** finché non sono quelle del run nuovo |

## 3. Caso di prova e setup
- **Configurazione:** CRM WBT0 (ala, fusoliera, piano di coda a 0°), geometria rigida (CAD del DPW-VI, ala indeformata), scala reale, semimodello con piano di simmetria.
- **Condizione:** caso principale del DPW-IV: M = 0.85, $C_L$ = 0.5, Re = 5×10⁶ su $c_\mathrm{ref}$, $T_\infty$ = 310.83 K (100 °F). Calcolo di crociera a **α = 2.38°**. Flusso completamente turbolento.
- **Grandezze di riferimento** (Vassberg 2008):
  - $S_\mathrm{ref}$ = 594720 in² = 383.69 m² (semimodello 191.845 m²);
  - $c_\mathrm{ref}$ = 275.8 in = 7.005 m;
  - b = 2313.5 in = 58.76 m; AR = 9.0;
  - b/2 = 1156.75 in = 29.3815 m, quindi la stazione η è a y = η · 29.3815 m (es. η = 0.502 → y = 14.749 m; η = 0.846 → y = 24.856 m).
- **Centro dei momenti** (Vassberg 2008, Table 1; al 25% della MAC): x = 1325.90 in = 33.678 m, y = 468.75 in = 11.906 m, z = 177.95 in = 4.520 m.
- **Verifica della terna di riferimento:** a η = 0.502 il bordo d'attacco è a x = 34.0894 m, con corda locale 6.309 m (Vassberg 2008, Table 2).
- **Corrente asintotica:**
  - μ = 1.897e-5 kg/(m s) (Sutherland con μ₀ = 1.716e-5, T₀ = 273.11 K, S = 110.56 K);
  - U = 300.3 m/s, ρ = 0.0451 kg/m³, p = 4022 Pa.
- **Fluent 2024 R2:**
  - pressure-based, coupled, pseudo-transient, doppia precisione;
  - gas perfetto, $c_p$ = 1006.43 J/(kg K), conducibilità termica 0.0242 W/(m K);
  - SST k-ω (SA nella 2.7), formulazione standard; SA con produzione vorticity-based, senza curvature correction né corner flow correction;
  - viscous heating **disattivato** in entrambi i run (SST e SA); dichiarato nella sezione "Numerical setup" dal 28 dicembre;
  - discretizzazione del second'ordine; inizializzazione ibrida;
  - circa 800 iterazioni, residui scesi di almeno 8 ordini; 12–30 core.
- **Condizioni al contorno:**
  - far field con direzione (cos α, 0, sin α), Tu 5%, rapporto di viscosità 10;
  - outlet a p∞; simmetria su y = 0;
  - pareti adiabatiche no-slip; operating pressure 0.
- **Momento:** Reports → Forces → Moments, centro (33.678, 11.906, 4.520) m, asse (0, 1, 0); positivo = cabrante.
- **Dominio:** semicilindro più calotta emisferica, R = 350 m, lunghezza 850 m (circa 47 $c_\mathrm{ref}$ a monte, 74 a valle, 50 in direzione radiale).

## 4. Mesh
- **Baseline:** 27,558,305 celle. Fluent Meshing 2024 R2, Watertight Geometry, prismi e poliedri.
  - Superficie:
    - globale 2 mm – 18 m;
    - curvature sizing: fusoliera 6–60 mm, ala e coda 6–50 mm (normal angle 10°, growth rate 1.2);
    - basi del bordo d'uscita 2–4 mm (8°), circa 4 facce sullo spessore (spessore medio circa 13 mm).
  - Bodies of influence:
    - ala: 28.5 × 27.7 × 11.2 m a 200 mm;
    - scia: 250.3 × 40.0 × 28.3 m a 500 mm.
  - Prismi:
    - last-ratio, prima cella 0.074 mm, 30 strati, transition ratio 0.272;
    - la stima di Schlichting per y⁺ = 1 dava 0.037 mm, raddoppiata dopo prove preliminari.
  - Volume: poliedri, growth rate 1.2, dimensione massima 24 m.
- **Qualità:**
  - orthogonal quality minima 0.025, media 0.92; 534 celle sotto 0.075, il minimo a poppa della fusoliera;
  - skewness di superficie media 0.008, massimo 0.96;
  - aspect ratio massimo circa 2500.
- **y⁺:**
  - medie: ala 0.89, fusoliera 0.82, coda 0.95, basi del bordo d'uscita 0.45;
  - più del 99.9% delle facce sotto 2, massimo 2.4;
  - una sola faccia a circa 20, a poppa.
- **Famiglia di griglie:** dimensioni moltiplicate per 1.25 a ogni livello. Controllo del bordo d'uscita e prismi invariati. Una mesh più fine non si generava (vincoli di curvatura).

| Mesh | Celle (10⁶) | Fattore | Ala e coda (mm) | BOI ala (mm) | BOI scia (mm) | $C_L$ | $C_D$ (counts) |
|---|---|---|---|---|---|---|---|
| Very coarse | 13.0 | 1.95 | 11.7–97.5 | 400 | 1000 | 0.50046788 | 279.72 |
| Coarse | 16.0 | 1.56 | 9.36–78 | 320 | 800 | 0.50088068 | 279.09 |
| Medium | 20.0 | 1.25 | 7.5–62.5 | 250 | 640 | 0.50063914 | 278.51 |
| Baseline | 27.56 | 1 | 6–50 | 200 | 500 | 0.49931053 | 277.57 |

- Il $C_L$ non è monotono ma resta entro lo 0.3% (circa 0.01° di α).
- **Da fare:**
  - verificare il numero esatto di celle delle mesh rade (13.0, 16.0 e 20.0 sono valori arrotondati);
  - esiste una mesh da 47 M con soli BOI raffinati, da girare come test separato;
  - mancano le esportazioni dei $C_p$ per mesh (η = 0.283, 0.502, 0.846) e la scomposizione del $C_D$ per mesh.

## 5. Risultati Fluent SST, baseline, α = 2.38°
- **Coefficienti globali:**
  - $C_L$ = 0.49931053;
  - $C_D$ = 0.027756646, cioè 277.6 counts: pressione 151.1, attrito 126.5.
  - Il force report dà 0.027758142: lo scarto di 0.015 counts viene dal vettore di direzione arrotondato (0.99914, 0, 0.04153). Usare i valori delle report definitions.
- **$C_D$ per componente (counts):**
  - fusoliera 103.9 (p 42.6, f 61.3);
  - ala 166.7 (p 114.1, f 52.6);
  - coda 9.4 (p −3.2, f 12.6);
  - basi del bordo d'uscita −1.22 e −1.13.
- **$C_M$** = −0.038988527:
  - pressione −0.040857, viscoso +0.001868;
  - per componente: fusoliera +0.0490, coda +0.0664, ala −0.1543.
- **Pressioni (testo della 2.6.2):**
  - η = 0.201: picco di aspirazione −0.96 contro −1.02 misurato; urto debole intorno al 60%;
  - η = 0.502: urto al 53% (prese fra 50 e 60%);
  - η = 0.603: urto appena a valle del 50% (misurato fra 40 e 50%);
  - η = 0.846: urto al 45% (misurato fra 20 e 40%), con un plateau o secondo picco intorno a x/c ≈ 0.6, presente anche in Du;
  - η = 0.950: aspirazione misurata molto più bassa;
  - ventre: accordo molto buono ovunque.
- **Contour del $C_p$ (letto dai colori dell'immagine, entro circa 0.02):**
  - dorso:
    - urto graduale all'interno del cambio di freccia del bordo d'uscita (η ≈ 0.37), intorno al 60%;
    - più netto fra η 0.4 e 0.6 (52–57%), poi più debole e più avanzato verso l'estremità;
    - seconda compressione sull'ala esterna;
  - ventre:
    - minimi circa −0.4 all'interno e −0.15 all'esterno;
    - carico posteriore positivo fino a +0.3;
    - coda con aspirazione massima, −0.6 o −0.7, vicino al bordo d'attacco del ventre (deportanza).
- **Mach (letto dalle immagini, entro circa ±0.02):**
  - η = 0.502:
    - zona supersonica fino al 50–55% della corda, alta circa 0.74 c;
    - M circa 1.3 vicino a parete, 1.35 prima dell'urto quasi normale al 53%;
    - dopo l'urto flusso circa sonico;
    - ventre subsonico, massimo circa 0.95;
  - η = 0.846:
    - zona alta circa 0.55 c, M circa 1.25;
    - primo urto al 45%, dopo il quale M resta circa 1.1;
    - ritorno al subsonico verso l'80% con una seconda compressione: è questo il plateau del $C_p$ fra 50 e 70%.
- **Nota:** $C_p^*$ = −0.30 a M = 0.85 (non usato nel testo).

## 6. Dati di riferimento
- **DPW-IV** (Morrison 2010, Tabelle 2 e 3): mediana e σ delle soluzioni "core" (le 24 complete, tolti 3 outlier), calcolate separatamente per ogni livello di griglia, **senza** estrapolazione di Richardson.
  - **In tabella e nel testo si usano le mesh fine** (da 25.7 a 58.1 M punti; la nostra baseline ha 27.6 M celle, e Fluent è cell-centered). Decisione del 2 dicembre: solo la fine, specificando che sono le soluzioni sottomesse al workshop.
  - Fine: α 2.343° (0.24), $C_D$ 272 (6.1), pressione 148 (4.6), attrito 125 (3.9), $C_M$ −0.0398 (0.0068). Il σ di α è gonfiato da una sola soluzione fuori dai limiti (la n. 9, segnalata da Morrison).
  - Medium (non più usati): α 2.324 (0.084), $C_D$ 274 (6.1), pressione 151 (4.8), attrito 125 (4.5), $C_M$ −0.0408 (0.0060).
  - Stime estrapolate al continuo con Richardson (Vassberg 2010, Tabella IV, media e σ): α 2.340 (0.097), $C_D$ 270.1 (8.1), pressione 147.1 (8.3), attrito 123.3 (4.7), $C_M$ −0.0403 (0.0161). Non usate: confrontarle con un risultato su una sola mesh non sarebbe omogeneo.
  - Fluent SA rispetto alla mediana fine (calcolo del 10 dicembre): $C_D$ +5 counts, pressione +5, attrito −1, tutti entro circa una σ; $C_M$ −0.011, circa 1.7 σ.
- **Du e Agarwal 2017** (Fluent SST, griglia strutturata da circa 11 M nodi):
  - α 2.377, $C_L$ 0.4987, $C_D$ 0.027189 (272 counts);
  - $C_p$ a η = 0.502 e 0.846 praticamente coincidenti con i nostri;
  - Table 2: dimensioni della separazione side-of-body (ΔBL/$c_\mathrm{ref}$ 1.78%, da ricontrollare nel PDF).
- **Rivers et al. 2015** (stesso modello in NTF, Ames 11-ft ed ETW):
  - $C_p$: ETW run 153 punto 345, α = 2.88°, $C_L$ = 0.498, sei stazioni, incertezza ±0.0026;
  - coefficienti a $C_L$ = 0.5 dalla Fig. 12, digitalizzata:
    - NTF: interpolazione fra (2.975, 0.4937) e (3.209, 0.5266), α 3.02, $C_D$ 267.2, $C_M$ +0.040;
    - Ames: fra (2.908, 0.4869) e (3.143, 0.5241), α 2.99, $C_D$ 259.6, $C_M$ +0.045;
    - ETW: punto della Fig. 20, $C_D$ 269.3, $C_M$ +0.036 (in Fig. 12 non c'è la curva CL–α dell'ETW);
  - NTF fino a 16 counts sotto l'ETW a pari α (17 a 3°); a pari $C_L$ le gallerie differiscono di circa 10 counts;
  - dati corretti per le pareti ma **non** per il supporto;
  - twist aeroelastico: Fig. 27 di Rivers 2015 (M 0.85, Re 5×10⁶; NTF Test 197 run 92, $C_L$ 0.494, rombi pieni; ETW run 182, $C_L$ 0.514, rombi vuoti). **Non è mai stata digitalizzata**: i valori sono letti a occhio sull'immagine del PDF (±0.03°), riverificati il 3 dicembre. η 0.5: ETW −0.38, NTF circa −0.45 (interpolato fra −0.31 a 0.43 e −0.56 a 0.55); η 0.6: −0.56; η 0.8: NTF −0.99, ETW −0.92; η 0.9: −1.01 / −1.05; estremità (solo ETW) −1.10 / −1.11. Nel testo: "about −0.4°, −1.0°, −1.1°".
    - I valori di Rivers 2010 (Fig. 5) sono stati scartati perché le etichette delle serie sembravano incoerenti.

## 7. Letteratura su supporto e twist (verificata sui PDF)
- **`rivers2012support`** (Rivers & Hunter, AIAA 2012-0707): WBT0, USM3D SA, α 0 / 2.5 / 5°.
  - Effetti del supporto: ΔCm da +0.041 a +0.047 (+0.0467 a 2.5°); ΔCL −0.027; resistenza del velivolo ridotta di 26–60 counts (42 a 2.5°).
  - La Tabella 1 ha un refuso nel $C_D$ con supporto: usare i valori del testo.
  - In Fig. 12 il supporto non chiude lo scarto sul $C_M$.
- **`keye2013`** (DLR, AIAA 2013-2509): WB senza coda, TAU SA, confronti a **pari α** con l'NTF.
  - Con l'accoppiamento fluido-struttura lo scarto di $C_L$ a 3° passa da 0.0574 a 0.0118.
  - Scarto sul $C_M$ ridotto, ma "considerable differences remain".
  - Pressioni e urto migliori a η 0.502 e 0.727; a 0.95 l'urto si sposta a valle.
  - "From η ≈ 0.40 outward the c/4-line lies behind the model reference center".
  - Dettagli riletti il 3 dicembre: autori Keye, Togiti, Eisfeld, Brodersen, Rivers. FSC con TAU + NASTRAN sul modello agli elementi finiti NASA del modello di galleria; griglia common L3 (5.1 M), SA-noft; DPW-5 case 2, α 0–4.5°, confronto con NTF Test 197 run 44.
  - Meccanismo: la flessione verso l'alto dell'ala a freccia produce un twist a picchiare ("bending-torsion coupling of the backward-swept wing"), quindi meno portanza a pari α; la differenza FSC–rigido cresce con α.
  - Scarto di $C_L$ (Table 4): 0°: 0.0456 → 0.0260; 3°: 0.0574 → 0.0118. Il residuo è "very similar" all'effetto del supporto di Rivers et al.
  - **Resistenza:** differenze fra rigido e FSC "very small" fino a 2.5° (fonte diretta, migliore dell'affermazione indiretta di Cartieri); oltre, l'FSC ritarda la separazione d'urto sull'ala esterna.
  - Pressioni a α = 3°: η 0.502 aspirazione più bassa e urto più vicino ai dati; η 0.727 (twist calcolato −1.09°) solo l'FSC concorda con plateau **e posizione dell'urto**; η 0.950 (twist −1.41°) urto spostato a valle con doppio urto, ma le prese di pressione non bastano a localizzare l'urto misurato. Nota: a pari α Keye trova l'urto migliorato a 0.502 e 0.727, mentre Eberhardt a pari $C_L$ lo trova ancora troppo a valle.
  - All'epoca non c'erano misure di deformazione da confrontare con quelle calcolate.
  - Introduzione (p. 2, Fig. 2 e 3, η 0.501 e 0.95): i risultati DLR di DPW-4 e DPW-5 differiscono dalle pressioni NTF soprattutto alle sezioni più esterne, "nearly independent" dalla griglia (L2 coarse – L6 ultra fine). Citato così nella 2.6.2.
- **`eberhardt2014`** (AIAA 2014-0251): WBT, CFD++, griglie da circa 10 M (modello di turbolenza non dichiarato).
  - A α 2.90°: $C_L$ NTF 0.494, con twist 0.535, rigido 0.596; il supporto vale circa −0.025 di $C_L$.
  - Con il twist torna l'aspirazione sull'ala esterna; a η 0.95 resta un eccesso.
  - Urto esterno troppo a valle anche con il twist, con più carico posteriore: "one of the primary reasons" dell'eccesso di portanza, "reason not known", "similar to most solutions submitted to the 5th DPW". **Detto per i confronti a pari α (Fig. 19–21), non a pari $C_L$**; la soluzione a pari $C_L$ (α 2.67°) della Fig. 14 a η 0.727 mostra a occhio lo stesso comportamento, ma non è scritto nel testo.
  - Riletto per intero il 3 dicembre. Autori Eberhardt, Benedict, Hedges, Robinson, Tinoco. Twist misurato in NTF run 92, distribuzione diversa per ogni α ("Aero Twist") contro "Rigid As-Built"; usano anche VSAERO (pannelli, non usato da noi). Gli incrementi del supporto vengono dal loro rif. 17 = **Rivers, Hunter & Campbell 2012** (AIAA 2012-3209), non da `rivers2012support`.
  - Il twist riduce la pendenza della retta di portanza e la stabilità ($dC_M/dC_L$); la frase sulla stabilità è stata tolta dal testo.
- **`cartieri2017`** (ONERA S1MA, AIAA 2017-0964), configurazione WBH = WBT0:
  - stesso supporto in NTF, Ames ed ETW;
  - correzione far-field del supporto in ETW 25–30 counts;
  - dati completamente corretti 20–25 counts sopra la media DPW-IV; l'accordo con i dati non corretti è "purely coincidental";
  - kω-SST QCR il più vicino ai dati corretti;
  - ΔCM del supporto 0.036 a $C_L$ ≈ 0.4 (citato dal riassunto del DPW-IV);
  - sulle geometrie deformate del DPW-6, a $C_L$ 0.5, buon accordo tranne il carico posteriore sull'ala esterna; a $C_L$ 0.6 urto troppo a valle da η 0.502 in fuori (utile per il buffet);
  - separazione side-of-body con olio (scala reale): larga 21–26 cm, lunga 120–205 cm; SST circa 24 × 90–100 cm, SA 26 × 120–140 cm.
  - Riletto per intero il 3 dicembre. Modello: ONERA Large Reference Model, stessa geometria del CRM in scala 220% (1/16.835), progettato per avere in crociera la stessa deformazione del modello NTF; in S1MA montato su **sting a Z** (diverso dal blade sting di NTF, Ames ed ETW).
  - Calcoli elsA in aria libera (senza supporto) sulle geometrie DPW-6; nella Fig. 35 SA e k-ω SST **entrambi con QCR**. La media DPW-4 della Fig. 35 è quella estrapolata con Richardson (Table IV di Vassberg 2010), non la mediana fine.
  - Dati ETW presi da ESWIRP (rif. [10]); la correzione far-field del supporto ETW è riportata al passivo ("from ETW"): **non** l'hanno calcolata loro. Le correzioni di supporto calcolate da ONERA (RANS con e senza sting, rif. [14] Cartieri & Mouton 2012) sono solo quelle di S1MA, fatte su WBVH e geometria DPW-5 e dichiarate da rifare sulle geometrie DPW-6.
  - La correzione far-field ETW non include il $C_M$. A $C_L$ = 0.1 dati corretti solo per pareti e CFD differiscono di almeno 20 counts (prova che l'accordo al punto di progetto è casuale).
  - Il ΔCM 0.036 del supporto è attribuito a [25] = riassunto DPW-IV, che però dice che lo studio del supporto non faceva parte del workshop: probabile errore di citazione, non usarlo.
  - L'effetto piccolo del twist sulla polare lo riportano da [7] (Hue, Chanzy, Landier, DPW-6).
- **Altri fatti verificati il 2 dicembre (per la 2.6.4):**
  - `vassberg2010`: l'α sperimentale è "a derived quantity", influenzato da supporto, pareti e aeroelasticità (fino a 0.3–0.4° per un modello come il CRM; numero non usato nel testo). NTF α 3.02°, cioè 0.68° sopra il continuo CFD. $C_M$ NTF +0.03785, "a good part" dovuta al supporto. $C_{L\alpha}$ ≈ 0.149/° (WBH), 0.139/° (WB).
  - `rivers2012support`: a 2.5° il supporto dà uno "stronger shock loading" sul dorso dell'ala; le variazioni più forti sono su fusoliera posteriore e coda. TWICS (NTF e Ames): wall signature, potenziale linearizzato con Prandtl–Glauert, ipotesi violata vicino a M = 1; parete omogenea in NTF, discreta in Ames; con la formulazione discreta la correzione d'incidenza dell'NTF potrebbe ridursi.
  - `rivers2015`: blade sting in tutte e tre le gallerie, nessuna correzione. NTF corretto per blockage del modello e della scia, buoyancy, lift interference; Ames per buoyancy e lift interference; ETW con la propria procedura. Upflow 0.092–0.173° (NTF), 0.013–0.067° (Ames). L'NTF ha sempre portanza più bassa di Ames ed ETW.
  - Trip dots (`rivers2015`): NTF Evercoat, diametro 0.05 in, passo 0.1 in, altezza 0.0035 in fino allo Yehudi break e 0.003 in oltre, al 10% della corda; coda al 10%; naso con dots in vinile. Ames: stessa disposizione con dots in vinile. ETW: banda di transizione applicata con gli esperti NTF. Nel testo in mm (1.27, 0.089, 0.076: conversione nostra).
  - `cartieri2017`: dati NASA ed ETW simili prima della correzione del supporto, quindi "wall corrections are well taken into account"; correzioni di parete a potenziale linearizzato meno valide vicino a M = 1; zona laminare fino al 10% (meno resistenza) e trip non modellati (più resistenza); la differenza di twist ha "very little effect on the drag polar"; a $C_L$ 0.5 l'urto a η 0.727 e 0.846 è più a valle in ETW e S1MA che in NTF e Ames.
  - `eberhardt2014`: il supporto riduce la portanza a pari α e rende il $C_M$ più positivo; il twist riduce la pendenza della retta di portanza e la stabilità.
  - Stime nostre nel testo (non dalle fonti): supporto 0.027 / 0.149 ≈ 0.2° di α; twist più supporto (0.596 − 0.535 + 0.025) / 0.149 ≈ 0.6°.
- **Nel testo della 2.6.4** (versione del 3 dicembre). Introduzione: i dati sono corretti solo per le pareti (`rivers2015`), quindi si trattano gli effetti non corretti. Poi blocchi `\paragraph` nell'ordine supporto, transizione, deformazione, e una sintesi finale.
  - Supporto, quattro paragrafi: problema (con il DPW-IV), cosa dice Rivers & Hunter, cosa dice Cartieri, implicazioni per il nostro confronto (stima 0.2° e conclusioni su $C_M$, $C_D$, $C_p$).
  - Deformazione, cinque paragrafi: introduzione (twist misurato, geometria rigida nei nostri calcoli, geometrie DPW-6), Keye, Eberhardt, Cartieri, conclusione per il nostro confronto (stima 0.6°, aspirazione esterna, $C_M$, $C_D$ piccolo da Keye, **disaccordo fra le fonti sulla posizione dell'urto**).
  - scarto di α: supporto (circa 0.2°) più twist, insieme circa 0.6°;
  - $C_M$: soprattutto supporto, più twist, senza chiudere lo scarto;
  - resistenza misurata dominata dal supporto, con un'ulteriore incertezza dalla transizione;
  - pareti coerenti fra le gallerie (α entro 0.15°, $C_D$ entro circa 10 counts): contribuiscono alla dispersione, non agli scarti sistematici;
  - il twist spiega il livello di aspirazione e l'eccesso a 0.95; **non** spiega posizione dell'urto e carico posteriore sull'ala esterna (causa non identificata).
- **Altri lavori sul supporto trovati il 3 dicembre (PDF non nel progetto, numeri da verificare prima di usarli):**
  - Rivers, Hunter & Campbell 2012 (AIAA 2012-3209): seguito di `rivers2012support`, griglie con twist corretto; secondo un riassunto automatico, a 2° ΔCm +0.0435, ΔCL −0.0243, ΔCD −33.6 counts. Per ora non citato.
  - Cartieri & Hue, NATO STO-MP-AVT-284: calcolo RANS dell'interferenza dei supporti sul CRM (PDF non aperto).
  - Kohzai et al. 2013 (AIAA 2013-963): correzioni di parete e supporto per il CRM in scala 80% nella galleria JAXA. **Utile per i capitoli WMLES** (le misure di Koike sono JAXA).
- **Non necessari per il capitolo 2:** König & Fares 2016 (Lattice-Boltzmann, numeri non verificati).
  - Per il buffet serviranno il riassunto del DPW-6 (Tinoco et al.) e i dati JAXA.
- **Errori dell'analisi NotebookLM:** anno di Eberhardt (2014, non 2012) e di Rivers-Hunter-Campbell (2012, non 2013).
- **Chiavi del .bib:** `vassberg2008`, `rivers2015`, `rivers2010` (non citata), `koike2016`, `du2017`, `vassberg2010`, `morrison2010`, `sclafani2010` (provvisoria), `schlichting1979`, `fluent2024`, `rivers2012support`, `keye2013`, `eberhardt2014`, `cartieri2017`, più quelle dell'introduzione (14–15 dicembre): `spalart2016`, `drikakis2016`, `slotnick2014`, `goc2021`, `choi2012`, `bernardini2021` (versione CPC), `bernardini2023`; dal 20 dicembre anche `giannelis2017`, `tamaki2024`, `tinoco2023`.

## 8. STREAmS e run Spalart–Allmaras
- Run Fluent SA sulla stessa baseline, α = 2.38°, inizializzazione ibrida, circa 3200 iterazioni; $C_L$ e $C_D$ costanti entro circa 200 iterazioni (monitor `cl-rfile`, `cd-rfile`).
  - $C_L$ = 0.50523427 (SST 0.49931053, Δ +0.0059, circa 0.04° di α con 0.15/°); $C_D$ = 0.02769584 = 276.96 counts (Δ −0.6).
  - Ripartizione (force report, vettore (0.99914, 0, 0.04153)): pressione 153.03, attrito 123.95 counts (SST ricalcolati dallo stesso output: 151.13 e 126.46; Δ +1.90 e −2.51). In `tab:val_turb` l'attrito SA è scritto 123.9.
  - Per componente, SA (p / f): fusoliera 43.69 / 57.35, ala 114.34 / 53.49, coda −2.72 / 13.10, basi −1.23 e −1.05. Δ rispetto a SST: fusoliera +1.06 / −3.90, ala +0.24 / +0.93, coda +0.51 / +0.46.
  - $C_L$ per componente: SST fusoliera 0.06118, ala 0.45538, coda −0.01726; SA 0.06092, 0.46000, −0.01569.
  - $C_M$ = −0.051173 (p −0.052896, v +0.001723); fusoliera +0.04899, coda +0.06035, ala −0.16047. Δ rispetto a SST −0.0122 (ala −0.0062, coda −0.0061, fusoliera 0). Nel report del momento la y del centro era 33.678 invece di 11.906: irrilevante per il momento attorno a y.
  - $C_p$ SA: `RANS/cp_eta_diversi/dati_digitalizzati/M085_Re6mln_experimental_comparison/cp/spalart_almaras/cp_eta_XXX_sa`. Urto sul dorso (gradiente massimo, script `plot_cp_turb.py --urti`): SST 0.539, 0.508, 0.450, 0.498 a η 0.502, 0.603, 0.846, 0.950; SA 0.545, 0.524, 0.472, 0.485. A 0.950 la SA ha urto più netto e aspirazione −0.70 contro −0.65. Ventre e stazioni interne identici.
  - Servono per la 2.9 (STREAmS contro Fluent SA sulla stessa griglia).

### 8.1 Run STREAmS: ricognizione del 9 dicembre
Fonte: output dei comandi lanciati da Francesco su Space e due riepiloghi di altre chat (uno di Claude del 17–18 novembre, uno di Gemini). Dove non è indicato altro, i dati sono letti sugli output.
- **Dove:**
  - Space: `/lustre/scratch/1042/PERTUSIO/WBT_MEDIA_2BOI`. Il nome dice "MEDIA", ma è la baseline (27,558,305 celle).
  - Backup su ninja03: `/home/cfd/PERTUSIO/backup_WBT_MEDIA_2BOI/` (dal riepilogo di Claude).
  - Post-processati di settembre su daitarn, `~/PERTUSIO/`: `WBT_MEDIA_27mln/` (oggi con i file del run copiati da Space il 10 dicembre e i vecchi `wall_mean_*` in `post_settembre/`); `WBT_47mln/` con `CRM_slices_processed.csv`, `comando_post_process.txt`, `postprocess_wall.py`, `estrazione_cp_eta_diversi_CRM.py`.
- **Eseguibile:** `streams_2.exe` (93,612,072 B), copiato da `~/BERNARDESCHI/code_unstructured_with_chemistry/` (riga 59 di `~/.bash_history`).
  - Lì oggi non c'è un eseguibile identico (cercato per dimensione): il sorgente può essere cambiato dopo. Commit di inizio settembre da identificare.
  - Codice in Fortran per GPU (NVHPC 25.1), versione non strutturata `code_unstructured_with_chemistry`, modulo `singleideal`.
  - L'account `u10420003` sembra di gruppo: nella home ci sono molte versioni del codice di persone diverse. Le cartelle `UPSTREAMS_PAPER` fanno pensare a un articolo in preparazione sulla versione non strutturata: chiedere al relatore.
  - **Decisione di Francesco (9 dicembre): il nuovo run si fa con lo stesso `streams_2.exe`.**
- **Mesh:** Fluent → CGNS → `cgns2streams.py` → formato del codice, in 8 partizioni da circa 3.44 M celle. I file `boundaries_*.dat` e i nomi `procBoundary0to1` seguono le convenzioni delle mesh decomposte di OpenFOAM (formato esatto nella sezione 8.2). Su Space ci sono sei copie di `cgns2streams.py`: quale sia stata usata e come è stata fatta la partizione è da capire.
- **Hardware:**
  - PBS, coda `gpu8_std`, 1 nodo con 8 H100 da 80 GB, 8 processi MPI (uno per GPU);
  - "averaged timing" 0.0738: se sono secondi per iterazione, circa 2 h per 100,000 iterazioni. Da verificare con `gpu_usage.log`, che registra `nvidia-smi` ogni 50 s.
- **Setup** (`singleideal.ini` e `out.log`):
  - aria come gas ideale a una specie: R 287, γ 1.4 ($c_p$ 1004.5), Pr 0.72, Sutherland con μ_ref a T_ref = 273 K e S = 111 K;
  - T 310.83 K, p 4022 Pa, U 300.3059 m/s, quindi ρ 0.04509 kg/m³ e M 0.850; α 2.38°, arearef 191.845 m²;
  - Runge–Kutta di Wray a tre stadi (low-storage), esplicito, local time stepping, CFL 1.2, residual smoothing disattivato;
  - flusso convettivo: parte centrale "AEC(1)" più flusso dissipativo HLLC, sensore "shock-gated" (`sens_bg` 1, `sens_min` 0.2, `sens_max` 0.8: significato da verificare, con `sens_bg` 1 potrebbe essere HLLC ovunque); limitatore di Venkatakrishnan K = 5; gradienti ai minimi quadrati;
  - contorni: pareti tipo 8 (fusoliera, ala, coda, basi del bordo d'uscita; confermato da `bc_type` in `wall_mean_faces.csv`), tipo 9 per ingresso, uscita e superficie laterale, tipo 5 per la simmetria. Da verificare che il tipo 8 sia adiabatico e cosa sia il 9 (in Fluent l'uscita era un pressure outlet);
  - `rans_model = 0` = SA (confermato da Francesco; il commento "; IDDES" nell'ini è sbagliato). Variante della SA da verificare.
  - ν̃ di riferimento: nel sorgente di oggi `nutref = 5 μref/ρref` se `rans_model >= 0`, cioè ν̃/ν = 5 (da verificare che valga anche per l'eseguibile di settembre). In Fluent c'era rapporto di viscosità 10 al far field (da verificare per il run SA).
  - Le differenze con Fluent su $c_p$ e Pr sono trascurabili per le forze.
- **Errore di viscosità (in tutti i 12 lanci):**
  - nell'ini `sutherland = 0.00001897007, 273., 111.`: il μ voluto a 310.83 K è stato messo come μ_ref a 273 K;
  - risultato: μ∞ = 2.098e-5 invece di 1.897e-5, quindi Re ≈ 4.52×10⁶ invece di 5×10⁶ (−10%);
  - correzione: `sutherland = 0.00001716, 273.11, 110.56`, cioè la legge di Fluent, che dà 1.897e-5 a 310.83 K;
  - confermato dal sorgente di oggi (`~/BERNARDESCHI/code_unstructured_with_chemistry/src/singleideal/singleideal.F90`, righe 1266–1310 e 3365–3368): i tre valori sono μ_ref, T_ref, S; `muref = mu_suth(tref, ...)`. Senza la riga `sutherland` il codice di oggi usa 1.716e-5 a 273.15 K con S = 110.4 K (default cambiato il 10 luglio 2026; il vecchio default era 1.765e-5, 273, 111, che è la riga commentata nell'ini).
  - Francesco pensava di aver copiato i valori da Fluent: 1.897007e-5 è il μ di Fluent a 310.83 K, non il μ₀ a 273.11 K.
- **Distanza dalla parete troncata a 2.729 m (confermato il 9 dicembre leggendo `walldist_*.bin`):**
  - `walld_output.log` del 3 settembre: fermata a 500,000 passi (= `maxiter`, tolleranza 5e-11 non raggiunta); il codice stesso chiama "residual" il valore finale 0.4366; la quarta colonna cresce esattamente di 5.458e-6 per passo fino a 2.729;
  - file `walldist_*.bin`: record Fortran, un valore per cella (interne + halo + contorno). Massimo 2.729 m in sei partizioni su otto; nella partizione 0 (quasi tutta campo lontano) la mediana è 2.729 e 2,793,227 celle su 3,550,205 stanno a 2.729; partizione 4 mediana 2.515 e 1,672,129 celle a 2.729; partizione 3 688,832 celle;
  - quindi la distanza è corretta solo entro circa 2.7 m dalle pareti (strati limite compresi) e sottostimata oltre (scia lontana, campo lontano), dove la SA distrugge più viscosità turbolenta del dovuto. Effetto sulle forze non noto, probabilmente piccolo;
  - minimi negativi in tutte le partizioni (fino a −0.005 m nella 1): probabilmente celle fantasma, da controllare sul nuovo calcolo;
  - nel log `lts2 = 0` e `cfl2 = 0.3` sono valori di default: da provare `lts2 = 1` (con il passo globale per arrivare a 100 m servirebbero circa 18 M passi);
  - il calcolo ha riorientato 8 normali di faccia; i file scritti si chiamano `walldistance_*.bin`, in cartella ci sono `walldist_*.bin`;
  - il backup su ninja03 **non** contiene `walldist_*.bin`: prima di rifare la distanza, copiare quelli vecchi in una sottocartella.
- **Scala della mesh:** solo il primo lancio era in km (volume 0.141). Dal secondo in poi è in metri (ala 344.0 m², uscita 192,201 m², volume 1.409×10⁸ m³). In metri: 0 volumi negativi, 0 facce ad area nulla, non-ortogonalità massima 87.06°, skewness (definizione del codice) massima 3.986.
- **Storia del run:**
  - 12 lanci in `out.log`. Quello buono è l'11° (riga 221858): parte da zero e fa 100,000 iterazioni; segue un restart di 100 (`restart_type = 1`, `num_iter = 100`);
  - `progress.out` contiene esattamente questi due tratti (1–100,100, senza salti);
  - prima ci sono due partenze da zero da circa 100,000 iterazioni con un'altra versione del codice (righe a 14 colonne invece di 16), scartate per errori nel codice (Francesco, 10 dicembre);
  - l'ultimo job non ha rinominato `rst1` in `rst0` (ci sono entrambi);
  - dopo ogni job Francesco lancia a mano `rinomina.sh`: rinomina `rst1` → `rst0` e `field_info1` → `field_info0` e mette `restart_type = 2` in tutte le righe dell'ini, anche in `[walldist]`. Dopo l'ultimo job non è stato lanciato. `submit_8.sh` contiene solo `mpirun` (la lettura iniziale, che gli attribuiva anche la rinomina, era sbagliata: i due file erano stati stampati insieme).
- **Colonne di `progress.out`:** 6–8 forza di pressione (x, y, z, assi corpo), 9–11 forza viscosa; $C_L$ = Fz cos α − Fx sin α, $C_D$ = Fx cos α + Fz sin α. Confermato dal post-processing di parete, che dà gli stessi numeri. Colonne 4–5: scendono di 3.26 e 3.13 decadi e sono piatte da circa 60,000 iterazioni; si era supposto che fossero residui, ma **non è verificato nel sorgente** e non sono mai state usate per giudicare la convergenza (Francesco la valutava su $C_L$ e $C_D$). Non vanno in tesi finché non si sa cosa sono. La forza laterale di pressione (−3.38) è la pressione assoluta integrata su un semimodello aperto (circa 330 m²).
- **Medie di parete:** `itav = 14` con `dtstat` 1e-7 e dt 1.58e-8: sono la media delle ultime 100 iterazioni, non di tutto il run. Per il run nuovo si media su circa 5000 iterazioni (sezione 8.2, oscillazione del $C_D$).
- **Risultati del run di settembre (viscosità sbagliata: non definitivi):** dettagli e ripartizione per componente nella sezione 8.2.
  - $C_L$ 0.5220 (pressione 0.52229, viscoso −0.00032); $C_D$ 293.5 counts (pressione 168.0, attrito 125.5);
  - contro Fluent SA: $C_L$ +0.0167 (circa 0.12° di α); $C_D$ +16.5 (pressione +15.0, attrito +1.5). La resistenza di pressione in più è in gran parte quella dovuta al $C_L$ più alto (circa 12–13 counts sulla polare SST, stima nostra);
  - run da 47 M (stessa superficie, BOI raffinati, stessa viscosità sbagliata): $C_L$ 0.5223, $C_D$ 290.8–291.2. Lo scarto con Fluent non dipende dalla risoluzione del volume.
  - Il $C_L$ viscoso negativo viene dalla rotazione dell'attrito in assi vento (−0.01255 × sin α = −0.00052); in assi corpo la forza viscosa verticale è +0.0002. La spiegazione del riepilogo Gemini (sforzi verso il basso sul dorso) è sbagliata. Non usare neanche le sue "tre ragioni" dello scarto all'estremità né la frase sulla "convergenza molto solida" fra 27 e 47 M.
  - Stima nostra (10 dicembre): con la viscosità corretta l'attrito dovrebbe scendere del 2% circa (2–2.5 counts, con $C_f \propto Re^{-1/5}$); lo scarto di pressione non dovrebbe chiudersi. Probabilmente il risultato andrà presentato com'è.
- **$C_p$:**
  - `cp_eta_diversi/CRM_slices_processed.csv` (184,482 B, 8 settembre) **non** è quello del 47 M (198,182 B, 11 settembre): probabilmente viene dal 27 M (non verificato). Comunque sostituito da `cp_streams.py` (sezione 8.2);
  - differenza da dichiarare in tesi: i $C_p$ di Fluent vengono da tagli con un piano, quelli di STREAmS dai centri delle facce di parete in una fascia di ±25 mm attorno alla stazione.
- **Catena di post-processing** (ricostruita da Francesco il 9 dicembre; daitarn `~/PERTUSIO/WBT_47mln/`, file del 10–11 settembre):
  - `postprocess_wall.py` (versione "2026.07.23-ini-ref-v6-cp-exp") legge `wall_var_mean<rank>.bin` (medie di parete: pressione in colonna 5, sforzo d'attrito in colonne 8–10, in Pa) e `wallinfo_<rank>.bin` (centri e vettori area delle facce). Scrive `wall_mean_faces.csv`, `wall_mean_coefficients.csv`, `wall_mean_summary.txt/.json`, `wall_mean_Cp.*`;
  - comando usato a settembre: `python3 postprocess_wall.py . --drag-dir 0.9991,0.0,0.0415 --lift-dir 0.0,0.0,1.0 --area-ref 191.84` (la portanza viene resa ortogonale alla resistenza; arrotondamenti irrilevanti, circa 0.1 counts);
  - comando per il run nuovo: `python3 postprocess_wall.py . --drag-dir 0.999137,0,0.041527 --lift-dir 0,0,1 --area-ref 191.845 --no-cp-plot` (pressione relativa, "gauge", per default; q_ref 2032.989 Pa);
  - $C_M$, ripartizione per componente e $C_p$: script nuovi della sezione 8.2 (al posto di `estrazione_cp_eta_diversi_CRM.py`);
  - `progress.out`: ruotando le colonne 6–11 di α si ottengono gli stessi $C_L$ e $C_D$ del post-processing (27 M: 0.52196 contro 0.52197), quindi è usabile per la storia di convergenza. La colonna 8 è la forza verticale in assi corpo, non il $C_L$;
  - SLICE: nel 47 M (dal riepilogo di Claude) piani a y = 10, 5.9057, 14.7495, 17.717, 24.8567, 27.9124 m, cioè η 0.340, 0.201, 0.502, 0.603, 0.846, 0.950; nel 27 M solo y = 10 m. Nel nuovo run copiare il `slice.dat` del 47 M prima del job finale, per avere i piani di Mach a η 0.502 e 0.846. Formato delle uscite da capire.
- **Impostazione della 2.9 (concordata con Francesco il 10 dicembre):**
  - nucleo = confronto STREAmS SA – Fluent SA (stessa mesh, stesso modello, stessa α): è il confronto importante. ETW e DPW-IV sullo sfondo, con rimando alla 2.6.4 per le cause, come nella 2.7. Il DPW-IV è a $C_L$ 0.5: con uno scarto di $C_L$ il $C_D$ non si confronta direttamente;
  - tabella `tab:val_streams` nel formato di `tab:val_turb` (STREAmS, Fluent, differenza, differenze per componente): approvata;
  - figura dei $C_p$ alle sei stazioni (STREAmS blu continuo, Fluent SA rosso tratteggiato come in `fig_cp_turb.pdf`, ETW grigio): approvata;
  - figura di convergenza: tutta la storia di $C_L$ e $C_D$ (settembre + run nuovo) con una linea a 100,100, **senza** le colonne 4–5. Nel testo serve una frase: le prime 100,000 iterazioni con viscosità più alta (Re ≈ 4.5×10⁶), poi il calcolo è proseguito con quella corretta;
  - nel testo una frase sull'oscillazione del $C_D$ di pressione e sulla media usata, **senza indicarne la causa**;
  - nessuna causa dello scarto STREAmS–Fluent: solo le differenze di setup note (schema numerico, variante della SA, ν̃ al far field 5 contro rapporto di viscosità 10 in Fluent, distanza dalla parete troncata);
  - costi di calcolo: rimandati a dopo la stesura dei risultati (tempo per job da PBS o "averaged timing", per 8 GPU);
  - eventuale run STREAmS a pari $C_L$ (α ≈ 2.27°, circa 40 minuti) per separare l'effetto della portanza sulla resistenza: da decidere dopo il run nuovo.
- **Decisione del 10 dicembre:** Francesco rilancia con la sola viscosità corretta, in una cartella nuova (`/lustre/scratch/1042/PERTUSIO/WBT_MEDIA_2BOI_mu`), ripartendo dal campo a 100,100 iterazioni; la distanza dalla parete per ora resta quella di settembre. Procedura passo per passo in `claude/procedura_restart_streams.md`. La prova da 10 iterazioni (passo 4) era in coda il 10 dicembre: i controlli non sono ancora arrivati.
- **Piano concordato:**
  1. **fatto il 10 dicembre: la troncatura a 2.73 m è stata confermata adeguata da chi sviluppa il codice; la distanza non si rifà e non è una fonte di scarto STREAmS–Fluent.** Testo originale del punto: chiedere a chi ha sviluppato il calcolo se la troncatura a 2.73 m va bene per la SA (a settembre aveva detto a Francesco che bastava farlo andare un po'). Se no, rifarla con il `walldist.exe` della cartella (provare `lts2 = 1`; controllare che la distanza massima smetta di crescere). Il nuovo run serve comunque per la viscosità;
  2. restart del flusso con la viscosità corretta: circa 30,000 iterazioni, poi il job finale per le medie su circa 5000 iterazioni. Primo job con `skipgrid = 0` se la distanza è stata rifatta; nel log "Mixture viscosity" deve valere 1.897e-5;
  3. post-processing con `postprocess_wall.py` e gli script della sezione 8.2;
  4. confronto con Fluent SA, poi con ETW e DPW-IV.
- **Da recuperare:**
  - commit del sorgente in `~/BERNARDESCHI/code_unstructured_with_chemistry/` (per esempio `git log --until="2026-09-04 12:00"`);
  - dal relatore o da chi sviluppa il codice: descrizione breve dello schema (AEC, HLLC, sensore), significato di `restart_type` 1 e 2 (1 e 2 confermati da Francesco), variante della SA, tipo 8 adiabatico e tipo 9, eventuale articolo da citare. Servono per scrivere la 2.9.1;
  - facoltativo: significato delle colonne 4–5 di `progress.out` (su Space: `grep -rn -i "progress" src/` nel sorgente).

### 8.2 Post-processing del 10 dicembre (run di settembre da 27 M; numeri **non** per la tesi)
- **Script:** `progetto_tesi_latex/claude/script_streams/` (con `README.md` e i comandi), copia su daitarn in `~/PERTUSIO/script_streams/`. Uscite del run di settembre su daitarn in `~/PERTUSIO/WBT_MEDIA_27mln/post_2_9/`.
  - `streams_lib.py`: costanti (riferimenti, estremi delle sezioni Fluent, valori Fluent SA), lettura del csv e delle patch, stile delle figure;
  - `coeff_streams.py <run>`: $C_L$, $C_D$ (p, f), $C_M$ (p, v) totali, per patch e per componente → `coeff_streams.json`;
  - `tab_streams.py coeff_streams.json` → `tab_streams.tex` (riga di Fluent scritta come in `tab:val_turb`; didascalia in bozza);
  - `cp_streams.py <run>` → `cp_streams.csv`; `plot_cp_streams.py cp_streams.csv <cp_eta_diversi> fig_cp_streams.pdf` (oppure `--urti`, `--punti`);
  - `plot_conv_streams.py <progress.out ...> --out fig_streams_conv.pdf [--mark 100100]` (statistiche finali; `--res` solo per controllo).
- **Formati verificati:**
  - daitarn: Python 3.12.3, numpy 1.26.4, matplotlib 3.6.3, niente pandas;
  - `wall_mean_faces.csv`: colonne rank, local_face_index, bc_type, x, y, z, area, nx, ny, nz, Sx, Sy, Sz, medie (rho, u, v, w, p, T, mu, tau_x/y/z, heat_flux, dn_or_yplus), rms delle fluttuazioni, Cp, Fp_x/y/z, Fv_x/y/z, Ft_x/y/z. Forze in N; Fp = (p − p∞) A n con n **entrante** nel corpo; pressione relativa;
  - `boundaries_00000X.dat`: riga di commento, "Number of boundaries:", 12, poi per ogni patch tre righe (nome, numero di facce, prima faccia). Patch: `tail-Pg`, `wing-Pg`, `body-Pg`, `te_tail-Pg`, `te_ala-Pg`, `outlet-Pg`, `lat-1-Pg`, `inlet-Pg`, `symmetry-Pg`, `procBoundaryXtoY`; le patch vuote in una partizione hanno la stessa prima faccia della successiva. `local_face_index` usa la numerazione delle facce della partizione (da 1, offset 0);
  - facce di parete: body 177,047, wing 308,202, tail 91,652, te_ala 35,977, te_tail 13,505 (626,383 in tutto).
- **Controllo:** `postprocess_wall.py` ridà $C_L$ 0.52196, $C_D$ 0.029348 (p 0.016799, f 0.012548); `coeff_streams.py` dà gli stessi totali e la somma dei componenti li ridà.
- **Coefficienti STREAmS (settembre, Re ≈ 4.52×10⁶):** $C_L$ 0.52196, $C_D$ 293.48 (p 167.99, f 125.48), $C_M$ −0.05345 (p −0.05536, v +0.00191).

| Componente | $C_L$ | $C_{D,p}$ | $C_{D,f}$ | $C_M$ | Δ rispetto a Fluent SA ($C_L$, $C_{D,p}$, $C_{D,f}$, $C_M$) |
|---|---|---|---|---|---|
| fusoliera | 0.06322 | 44.25 | 61.19 | +0.04870 | +0.0023, +0.56, +3.84, −0.0003 |
| ala | 0.47624 | 127.06 | 51.82 | −0.16957 | +0.0162, +12.72, −1.67, −0.0091 |
| coda | −0.01751 | −2.27 | 12.46 | +0.06744 | −0.0018, +0.45, −0.64, +0.0071 |
| basi | 0.00000 | −1.06 | 0.01 | −0.00002 | — |
| totale | 0.52196 | 167.99 | 125.48 | −0.05345 | +0.0167, +14.96, +1.53, −0.0023 |

  - Da riguardare sul run nuovo, senza interpretarlo ora: l'attrito della fusoliera (61.2) è al livello di Fluent SST (61.3) e non di Fluent SA (57.4); su ala e coda l'attrito è più basso di Fluent SA nonostante il Reynolds più basso.
- **$C_p$:**
  - x/c con gli estremi delle sezioni Fluent spostati lungo la freccia per la y di ogni faccia: pendenze ricavate dalla tabella della sezione 10 (bordo d'attacco 0.7615, circa 37.3°; bordo d'uscita 0.1769 all'interno e 0.5167 all'esterno, cambio a η ≈ 0.370). Solo facce della patch `wing-Pg` (niente basi del bordo d'uscita); dorso e ventre dal segno di $n_z$ (normali entranti);
  - i punti della fascia stanno 15–19 mm davanti al bordo d'attacco Fluent e 3 mm (interno) / 11 mm (esterno) dietro al bordo d'uscita: è la freccia dentro la fascia, e spiega i "circa 2 cm" della versione di settembre; 245–332 facce per superficie e stazione;
  - urto sul dorso (gradiente massimo) STREAmS / Fluent SA: η 0.201 0.657 / 0.632; 0.283 0.630 / 0.605; 0.502 0.566 / 0.545; 0.603 0.549 / 0.524; 0.846 0.516 / 0.472; 0.950 0.479 / 0.485 (a 0.201 e 0.283 l'urto è debole);
  - $C_p$ minimo sul dorso STREAmS / SA: −0.962 / −0.962, −1.012 / −1.013, −0.930 / −0.939, −0.880 / −0.888, −0.823 / −0.813, −0.742 / −0.703;
  - scarto quadratico medio STREAmS − SA fra x/c 0.05 e 0.95, lontano dagli urti (±0.05): dorso 0.007–0.018, ventre 0.005–0.006.
- **Convergenza (`progress.out` 1–100,100):**
  - $C_L$ fermo da circa 60,000 iterazioni (min-max 0.00012 nelle ultime 5000);
  - la resistenza di pressione oscilla: periodo circa 2500 iterazioni (stima grossolana, due periodi nella finestra), scarto quadratico 0.44 counts, min-max 1.5; attrito fermo entro 0.02;
  - medie del $C_D$: ultime 100 iterazioni 293.48, ultime 1000 294.11, ultime 5000 293.87. Con medie su 100 iterazioni il valore dipende dalla fase (circa mezzo count): **decisione del 10 dicembre, nel job finale del run nuovo medie su circa 5000 iterazioni** (procedura, passo 6). Il periodo va ricontrollato sul run lungo.
- **Figure prodotte (versione di settembre, da rigenerare sul run nuovo):** `fig_cp_streams.pdf` (approvata), `fig_streams_conv.pdf` (solo $C_L$ e $C_D$, da rigenerare con i due `progress.out` e `--mark 100100`), `tab_streams.tex` (approvata nel formato).

### 8.3 Bozza della 2.9 (10 dicembre sera)
- **File:** `capitoli/bozza_2_9_streams.tex`, da mettere al posto delle due sottosezioni vuote dopo `\label{sec:val_streams}`. Compilata in una copia (con `\input` al posto dello scheletro): nessun errore, riferimento indefinito o overfull.
- **Marcatori:** `\sett{}` rosso = numeri del run di settembre o del run nuovo non ancora noti (35,000 iterazioni, medie su 5000, salto al cambio di viscosità); `\verif{}` blu = informazioni sul codice da confermare (volumi finiti, schema convettivo e sensore, ricostruzione, variante della SA, ν̃/ν = 5 al far field, pareti adiabatiche, condizione sui contorni esterni, metodo della distanza dalla parete, condizione iniziale). `\figstreams{}` mette un riquadro se il PDF della figura non è in `figure/`. All'inserimento si tolgono tutte e tre le macro.
- **Struttura:** apertura (STREAmS è il solutore delle WMLES; confronto con Fluent SA come nucleo, ETW e DPW-IV sullo sfondo). 2.9.1 Solver and setup (`sec:val_streams_setup`): solutore, mesh e partizioni, 8 H100, gas e Sutherland, Runge–Kutta di Wray con LTS e CFL 1.2, flussi convettivi, SA e contorni, distanza dalla parete troncata a circa 2.7 m (0.4 $c_\mathrm{ref}$), convergenza con la frase sulla viscosità (prime 100,100 iterazioni con μ circa 10% più alta, Re ≈ 4.5×10⁶) e `fig:val_streams_conv`. 2.9.2 Comparison (`sec:val_streams_comp`): `tab:val_streams`, coefficienti, resistenza e portanza, `fig:val_streams_cp`, $C_p$, coerenza con i coefficienti, collocazione rispetto a DPW-IV ed ETW, sintesi con l'elenco delle differenze di setup (nessuna causa attribuita).
- **Tabella nella bozza:** ricostruita a mano dalla 8.2, con una riga in più per le **basi del bordo d'uscita**: in STREAmS danno −1.06 counts contro −2.28 di Fluent SA (Δ +1.2 counts di pressione, non trascurabile, a differenza della 2.7). Se la riga resta, va aggiunta in `tab_streams.py` (e le basi in `FLUENT_SA` di `streams_lib.py`: $C_L$ 0, $C_{D,p}$ −2.28, $C_{D,f}$ 0.01, $C_M$ −0.00004). Arrotondamenti scelti per far tornare le somme (ala $C_D$ +11.1, coda $C_{D,p}$ +0.5).
- **Stime nostre usate nella bozza (da confermare con Francesco):** sulla polare SST della 2.8 (fit quadratico dei punti 2°, 2.38° baseline, 3°) un aumento di $C_L$ da 0.5052 a 0.5220 vale circa 11.5 counts di $C_D$ (11.8 di pressione), cioè buona parte dei +15 counts di pressione; con la pendenza 0.144/° STREAmS arriverebbe a $C_L$ = 0.5 a circa 2.23° (entro una σ della mediana DPW-IV, 2.34°). $C_M$: STREAmS − Fluent ≈ −0.002, molto meno della σ del DPW-IV (0.007).
- **Da decidere:** riga delle basi; frase sulla polare; se cambiare la frase della 2.1 "the differences between the two solutions can be attributed to the solver itself" (troppo forte ora che si elencano differenze di setup: ν̃ al far field, condizione sull'uscita, distanza dalla parete); piani di Mach di STREAmS (servirebbero anche quelli di Fluent SA, oggi ci sono solo gli SST; le slice vanno attivate nel job finale, passo 6 della procedura).
- **Revisione del 10 dicembre (dopo aver visto le figure di settembre):** la figura di convergenza mostra solo $C_L$ e $C_D$ totale, pannelli (a) e (b), con assi che tagliano il transitorio iniziale: testo e didascalia adeguati (l'oscillazione è descritta sul $C_D$ totale e attribuita alla sola resistenza di pressione; frase sul transitorio smorzato entro circa 60,000 iterazioni). Nei $C_p$ l'aspirazione sulla zona supersonica è uguale fino a η 0.846, dove STREAmS è appena più alta (la frase "meno di 0.01" veniva dal minimo al bordo d'attacco, non dalla zona prima dell'urto). Spostamento dell'urto rispetto alla 2.7: "larger" invece di "about twice" (rapporto da 1.6 a 3.5). Figure richieste a Francesco: nessuna in più; `fig_cp_streams_punti.pdf` solo per controllo.
- **Distanza dalla parete (10 dicembre, dopo la conferma):** nella 2.9.1 resta una sola frase fattuale (procedura iterativa portata fino a circa 2.7 m, 0.4 $c_\mathrm{ref}$, che contiene gli strati limite), senza "underestimated"; tolta dall'elenco finale delle differenze di setup, che ora sono schema convettivo, formulazione della SA, valore di ν̃ al far field e condizione sull'uscita. Alternativa da proporre a Francesco: togliere anche il 2.7 m. Nella frase della 2.1 da riformulare non va più citata la distanza dalla parete.
- **Inserimento (10 dicembre, 17:15):** la v2 è stata inserita nel capitolo al posto dello scheletro (backup `claude/backup/02_metodologia_setup_20261210_1715.tex`), senza l'intestazione della bozza e con i commenti `% PROVVISORI`, `% TODO`, `% DA VALUTARE`. L'11 dicembre Francesco ha tolto dall'apertura della 2.9 la frase "This comparison is the main part of the assessment, while the measurements and the DPW-IV solutions remain in the background, since the differences between computations and measurements have already been discussed in Section~\ref{sec:val_cruise_exp}." (modifica voluta, committata il 18 dicembre). Prima dell'inserimento, su richiesta di Francesco, tolta dalla 2.9.1 la differenza sul valore della variabile di turbolenza al far field ("which is lower in STREAmS"): ora l'unica differenza di setup dichiarata è la condizione sull'uscita. Tesi completa compilata in una copia: 50 pagine, nessun errore, riferimento indefinito, label doppia o overfull.
- **Bozza v2 (10 dicembre, 17:15), `capitoli/bozza_2_9_streams_v2.tex`** (la v1 resta per confronto). Richiesta di Francesco: dettagli del solutore nell'introduzione, quindi 2.9.1 ridotta a due paragrafi (setup in breve con le sole differenze rispetto a Fluent: metodo numerico, ν̃ al far field più basso in STREAmS, uscita con la stessa condizione di ingresso e superficie laterale contro pressure outlet; convergenza); niente marcatori colorati: i numeri provvisori sono nei commenti `% PROVVISORI` dopo ogni paragrafo, le verifiche in `% DA VERIFICARE`, i rimandi mancanti in `% TODO`. Tolti dal testo: volumi finiti, schema convettivo, ricostruzione, variante della SA, pareti adiabatiche, distanza dalla parete, condizione iniziale, $c_p$ e conducibilità. Scelte fatte nella v2 in attesa di conferma: riga delle basi tenuta, le due stime nostre tenute, niente 2.7 m. Compilata nel capitolo in una copia: nessun errore, riferimento indefinito o overfull. Unica affermazione non verificata rimasta nel testo: "which is lower in STREAmS" (ν̃ al far field).
- **Per chiudere la 2.9 (lista del 10 dicembre, 17:10).** Gli output `--urti` e `--solo-stat` incollati da Francesco coincidono con i numeri già nella bozza: nessuna correzione. Mancano:
  - da Francesco: (1) nel caso Fluent SA, come è data la turbolenza al far field (rapporto di viscosità 10 o altro: la bozza dice 10 senza marcatura); (2) come entra α nell'ini di STREAmS (direzione della velocità asintotica: dedotto, non visto); (3) se mettere i costi di calcolo e, se sì, il tempo reale del job da PBS (`resources_used.walltime`) per capire "averaged timing";
  - dal relatore o da chi sviluppa il codice: le parti in blu (volumi finiti, flusso centrale AEC e ruolo del sensore, ricostruzione, variante della SA, ν̃/ν = 5 anche nell'eseguibile di settembre, pareti adiabatiche, cosa impone il tipo 9, metodo della distanza dalla parete, condizione iniziale) e il PDF dell'articolo di riferimento di STREAmS da citare (se descrive lo schema, basta quello al posto di Wray, HLLC e Venkatakrishnan);
  - decisioni: riga delle basi, due stime nostre, frase della 2.1, frase sui 2.7 m;
  - dal run nuovo: iterazioni dopo il cambio di viscosità e salto dei coefficienti, figure e `tab_streams.tex` con medie su 5000 iterazioni (la tabella della bozza usa le medie sulle ultime 100: $C_D$ 293.5 invece di 293.9).
- **Ipotesi su "AEC(1)" (non verificata):** potrebbe essere la famiglia di flussi "asymptotically entropy-conservative" di De Michele e Coppola (gerarchia di flussi KEP e PEP, preprint arXiv 2307.10918). Solo come spunto per la domanda al relatore: non citarla senza conferma.

## 9. Sweep in α (sezione 2.8)
- **Run:** Fluent SST, mesh medium (20 M), α = 0, 1, 2, 3° (confermato SST da Francesco il 5 dicembre). Il punto a 2.38° nel testo è quello della **baseline** (decisione del 5 dicembre); Francesco sta rifacendo il 2.38° sulla medium: se arriva, valutare se sostituirlo.
- **Coefficienti** (dai vettori del blocco "Forces" dei force report, direzioni esatte; CD in counts):

| α | CL | CD | CDp | CDf | CD − CL²/(πAR) | CM |
|---|---|---|---|---|---|---|
| 0 | 0.15505 | 183.5 | 55.1 | 128.4 | 175.0 | +0.0740 |
| 1 | 0.29597 | 206.3 | 78.2 | 128.1 | 175.3 | +0.0236 |
| 2 | 0.44200 | 250.3 | 123.2 | 127.0 | 181.2 | −0.0216 |
| 2.38 (baseline) | 0.49931 | 277.6 | 151.1 | 126.5 | 189.4 | −0.0390 |
| 3 | 0.58484 | 348.5 | 224.2 | 124.3 | 227.5 | −0.0607 |

- **Numeri del testo:** pendenza ai minimi quadrati 0.144/° (scarti < 0.002), α a portanza nulla −1.1°. Du SST (digitalizzato): ΔCL −0.003, +0.005, +0.005, +0.010 a 0–3°; ΔCD +9.4, +5.8, +6.5, +6.9 counts (+5.8 alla crociera). Gallerie a pari CL (digitalizzate, Rivers 2015 Fig. 12 pannelli ingranditi, α 2–4°): offset di α NTF 0.61/0.64/0.77°, Ames 0.60/0.61/0.73° a CL 0.44/0.50/0.585; pendenza misurata 0.14–0.16/° fino a circa 3.2°, poi la curva piega (NTF 0.129 a 3.33°, 0.089 a 3.58°); ΔCD (CFD − galleria) a CL 0.44: NTF +16.5, Ames +24.6; ΔCM (galleria − CFD): NTF 0.079, 0.079, 0.089; Ames 0.084, 0.084, 0.094.
- **Cp** (urto = gradiente massimo, controllato a vista): 0° e 1° nessun urto netto; 2°: η 0.502 urto al 49% (−0.81 → −0.46) più seconda compressione, η 0.283 debole al 58%, η 0.846 compressione graduale in due tratti (circa 40% e oltre 60%); 3°: urto singolo al 64%, 57%, 51% (Cp a monte −0.72, −1.01, −0.93). Minimo del ventre: 0.283 da −0.60 a −0.34, 0.502 da −0.39 a −0.19, 0.846 da −0.34 a −0.11; carico posteriore invariato da circa il 70%.
- **Separazione dorso/ventre dei Cp a 0° e 1°:** il criterio sui valori di Cp fallisce (a 0° le curve si incrociano a 0.283 e 0.846); si usano le etichette dei nodi dei casi a 2° e 3° (stessa mesh, stessi nodi). È dentro `plot_alpha_sweep.py`.
- **Scelte concordate:** niente grafico CM–CL né studio di stabilità (CM solo in tabella e in una frase); CD–α incluso; polare CD–CL nella figura; CD − CL²/(πAR) solo in tabella e testo; non usati la serie "exp" di Du (dati NTF ripresi dal riassunto DPW-IV, a 3° circa 14 counts sopra l'NTF di Rivers 2015), la SA di Du (solo 0–2°), il polare corretto di Cartieri.
- **Fatti verificati sui PDF (5 dicembre):**
  - `vassberg2010`: caso 1b del DPW-IV = polari su griglie **medium**, α = 0, 1, 1.5, 2, 2.5, 3, 4°; CLα ≈ 0.149/° (WBH), 0.139/° (WB); "Unanimously, the data concur that the lift-curve break occurs between 3°-4°"; anche le curve di CM rompono fra 3° e 4°, "likely" per stallo dell'ala esterna (rottura instabile) o crescita della separazione side-of-body (stabile); NTF rompe instabile a CL ≈ 0.56; −dCM/dCL ≈ 0.271 (WBH) a CL 0.5 (non usato); polare di resistenza idealizzata CD − CL²/(πAR), eq. (2), banda di 35 counts a basso CL e 45 a CL 0.5.
  - `morrison2010`, Table 4: griglie DPW-IV medium da 9.9 a 21.3 M punti (linea guida 10 M); niente statistiche per il caso 1b.
  - `du2017`: "exp" = galleria dal riassunto DPW-IV [7]; "sst0" = Oswald (ANSYS, non digitalizzato); pendenza "about 0.146 deg⁻¹" a piccoli α; la pendenza cala oltre 2.5° "due to flow separation"; α WBT 0, 1, 2, 2.38, 2.5, 3, 4°; griglia circa 11 M nodi. I valori di Du nella Table 2.6 (α 2.38, CL 0.4987, CD 272) vengono dalla digitalizzazione: nel testo di Du c'è solo "CL = 0.5 at α = 2.38°".
  - `rivers2012support`: riduzione di resistenza del supporto 26 counts a 0°, 42 a 2.5°, 60 a 5° (testo); ΔCm 0.0414, 0.0467, 0.0450.
  - `rivers2015` Fig. 12: pannelli completi (α −3…12°, scala grossolana, solo NTF e Ames) e ingranditi (α 2–4°, quelli digitalizzati); l'ETW non ha la curva CL–α.

## 10. File e cartelle
- **Regola di lavoro (10 dicembre):** analisi dei risultati e lancio delle simulazioni su daitarn (utente `melissa`, `~/PERTUSIO/`) e su Space; sul Mac solo la scrittura della tesi. Claude prepara gli script, Francesco li lancia e incolla gli output.
- **Tesi:** `~/Desktop/progetto_tesi_latex`.
  - Repository git su `main`, remote `git@github.com:francescopertusio12-coder/progetto_tesi_latex.git`.
  - Commit e push li fa Francesco.
  - `*.pdf` è in `.git/info/exclude`: per le figure PDF serve `git add -f`.
  - Non tracciati (lasciarli così): `sapthesis/`, `prova.txt`, file di compilazione.
  - Backup fatti prima delle modifiche: `claude/backup/` (file con data e ora nel nome).
- **Altre cartelle:**
  - `~/Desktop/tesi_latex`: versione vecchia, non usarla.
  - `~/Documents/MATLAB/tesi/RANS/alpha_sweep/`: sweep SST sulla medium, una cartella per α (`alpha_0` … `alpha_3`) con `andamento_cp_eta_283/502/846` e i report di forze e momento, più `coefficienti_alpha_sweep.csv`.
  - `~/Desktop/file_tesi_utili/grafici_digitalizzati/`: copia di Francesco degli stessi dati (gallerie, Cp di Du, Cp SA di crociera, sweep in `fluent_SA_M085_Re6mln/alfa*`, che però è SST). Mancano lì le curve CL/CD di Du e i Cp ETW, che stanno in `RANS/`.
  - `~/Documents/MATLAB/tesi/RANS/cp_eta_diversi` (copia su daitarn in `~/PERTUSIO/WBT_MEDIA_27mln/cp_eta_diversi/`), che contiene:
    - `andamento_cp_eta_XXX`: esportazioni Fluent, baseline SST a 2.38°;
    - `andamento_cp_eta_XXX_exp.csv`: ETW;
    - `dati_digitalizzati/`: $C_p$ di Du, cl/cd/cm di NTF, Ames ed ETW, twist, $C_p$ Fluent SA. **Il file del twist viene da Rivers 2010 e non va usato** (etichette incoerenti); per il twist vale la lettura della Fig. 27 di Rivers 2015 (sezione 6). I file cl/cd/cm di NTF, Ames ed ETW vengono dai pannelli ingranditi della Fig. 12 di Rivers 2015 (α circa 2–4°);
    - `plot_cp_cruise.py`: genera `fig_cp_cruise.pdf`; si lancia con `python3 plot_cp_cruise.py . fig_cp_cruise.pdf`.
  - Run STREAmS e post-processati: sezioni 8.1 e 8.2. Script della 2.9 in `progetto_tesi_latex/claude/script_streams/`.
- **Estremi x delle sezioni Fluent** (m, per normalizzare x/c):

| η | x min | x max |
|---|---|---|
| 0.201 | 27.3544 | 37.5179 |
| 0.283 | 29.1898 | 37.9440 |
| 0.502 | 34.0894 | 40.3987 |
| 0.603 | 36.3492 | 41.9321 |
| 0.846 | 41.7857 | 45.6211 |
| 0.950 | 44.1125 | 47.2001 |

- **Script delle figure:** in `progetto_tesi_latex/claude/script_figure/`:
  - `conv_N.py`: genera `fig_mesh_conv.pdf`;
  - `cmap.py`: conversione colore → valore usando la barra di Fluent;
  - `make_cp.py`, `make_cp_basso.py`: contour del $C_p$;
  - `make_mach.py`: sezioni di Mach;
  - `make_cbar.py`: barre dei colori;
  - `plot_alpha_sweep.py`: genera `fig_alpha_coeffs.pdf` e `fig_cp_alpha.pdf` (più le anteprime png); si lancia con `python3 plot_alpha_sweep.py <cartella RANS> <cartella di uscita>`.
  - `plot_cp_turb.py`: genera `fig_cp_turb.pdf` (SST, SA, ETW in grigio); si lancia con `python3 plot_cp_turb.py <cartella SST> <cartella SA> <pdf>`, oppure con `--urti` al posto del pdf per stampare le posizioni d'urto. Separa dorso e ventre e disegna linee.
  - Lavorano sulle PNG originali di Fluent (2400×1800).
  - Script della 2.9 (STREAmS): `claude/script_streams/` (sezione 8.2); si lanciano su daitarn.

## 11. Procedure ricorrenti
- **Salvataggio immagini da Fluent (TUI):**
  ```
  /display/set/picture/driver/png
  /display/set/picture/use-window-resolution? no
  /display/set/picture/x-resolution 2400
  /display/set/picture/y-resolution 1800
  /display/save-picture nome.png
  ```
  - Preferenze: sfondo bianco, vista ortografica, niente terna.
  - Il logo Ansys non si può togliere con la licenza non commerciale: si taglia dopo.
  - Mesh su un taglio: usare un piano sul volume, non un'iso-superficie sull'ala. Le `piano_eta_*` sono sull'ala e servono per le esportazioni xy dei $C_p$.
- **Scala dei colori (Colormap Options):** Colormap Size e Skip determinano dove cadono le etichette.
  - $C_p$ da −1.0 a 0.6: Size 80, Skip 9 (etichette ogni 0.2).
  - Mach da 0.7 a 1.4: Size 70, Skip 9 (ogni 0.1).
  - Sempre Automatic Skip disattivato, Precision 1.
- **Lavorazione dei contour:**
  - si isola la sagoma (componente connessa più grande) e si taglia;
  - la luminosità del piano di Mach si corregge con un fattore uniforme (circa 0.69, l'illuminazione di Fluent);
  - le stazioni si posizionano con la scala ricavata dai bordi d'attacco e d'uscita: dorso 33.0494 px/m, col = 108.066 + 33.0494·x, riga = 1319.5 − 33.048·y;
  - il ventre è specchiato e riportato alla stessa scala.

## 12. Cose in sospeso
1. **Rilettura finale della 2.6** nel PDF. Metodo di lavoro concordato il 3 dicembre: Francesco incolla i testi nella bozza `capitoli/bozza_2_6_cruise.tex` e chiede di inserirli; il riferimento è il capitolo, la bozza contiene ancora il vecchio blocco sulla deformazione e non va reinserita così com'è. Facoltativi: "two shock systems" → "two shock structures" (2.6.3); frase sul twist calcolato da Keye maggiore di quello misurato (proposta, non inserita). Decidere `\paragraph` o `\subsubsection` nella 2.6.4.
2. Contour della separazione side-of-body (wall shear in x alla radice del bordo d'uscita), da confrontare con la Table 2 di Du e con l'olio di Cartieri. Facoltativo, nella 2.6.3.
3. Sezione 2.7: inserita il 4 dicembre. Il viscous heating disattivato è dichiarato nella 2.4 dal 28 dicembre. Dal 28 dicembre la 2.9.1 dichiara anche la differenza nell'equazione dell'energia: STREAmS include il lavoro degli sforzi viscosi e ricava la conducibilità dal Prandtl (0.72), Fluent no e la tiene costante. Il 22 dicembre: il manuale Fluent dice che nei flussi comprimibili di solito il numero di Brinkman è ≥ 1, cioè il termine può contare; proposto a Francesco un run di controllo con l'opzione attiva, da decidere. Riguarda anche la 2.9: STREAmS include il lavoro degli sforzi viscosi nell'equazione dell'energia, Fluent no, e questa differenza di setup oggi non è dichiarata nel confronto; meglio quindi fare il controllo sul caso SA.
4. Sezione 2.8: inserita il 5 dicembre. Resta solo l'eventuale sostituzione del punto a 2.38° (oggi baseline) con quello della medium, quando arriva il nuovo run di Francesco: cambierebbero una riga di `tab:val_alpha`, il punto vuoto di `fig_alpha_coeffs.pdf` (rigenerare con `plot_alpha_sweep.py`) e la frase sul punto di crociera nell'apertura della 2.8.
5. **Sezione 2.9, STREAmS:** inserita nel capitolo il 10 dicembre (8.3) con i numeri di settembre come provvisori; da ricontrollare nel PDF. Restano: verifiche e informazioni sul codice, decisioni (riga delle basi, due stime nostre, frase della 2.1, eventuale differenza su ν̃ al far field), numeri, figure e tabella del run nuovo. Script, tabella e figure pronti (8.2); per compilarla con le figure servono gli `scp` di `claude/avvio_scrittura_2_9.md`. In corso: prova da 10 iterazioni su Space (controlli da incollare, passo 4 della procedura), poi run lungo e job finale con medie su circa 5000 iterazioni; poi rilanciare gli script sul run nuovo. In parallelo: bozza del testo con i numeri di settembre come segnaposto (chat dedicata, `claude/avvio_scrittura_2_9.md`); quando arrivano i numeri nuovi, sostituirli e rileggere tutta la sezione.
6. Informazioni sul codice da chiedere al relatore o a chi sviluppa STREAmS (schema, variante della SA, contorni): servono per la 2.9.1. La distanza dalla parete troncata a 2.7 m è stata confermata adeguata il 10 dicembre.
7. Costi di calcolo della 2.9: rimandati a dopo la stesura dei risultati.
8. Eventuale run STREAmS a pari $C_L$ (α ≈ 2.27°): da decidere dopo il run nuovo.
9. Sezione 2.10, sintesi e implicazioni per le WMLES.
10. Sezione 2.5: $C_p$ per mesh, test da 47 M, numero esatto di celle delle mesh rade.
11. Rimando al capitolo di teoria sui modelli di turbolenza (2.4): nella nuova struttura è il capitolo 2 (Turbulence modelling); il rimando si mette quando quel capitolo ha la sua label.
12. Titolo in `MAIN_TESI.tex`, titoli dei capitoli in inglese (il capitolo 1 è già "Introduction" dal 14 dicembre; resta "Conclusioni"), abstract, coerenza "Modeled"/"Modelled".
13. Decidere se togliere `rivers2010` e `sclafani2010` dal .bib (Sclafani è già stato tolto dalla 2.2.3; nessuna delle due chiavi è citata).
14. Rinominare (Francesco) la cartella `Desktop/file_tesi_utili/grafici_digitalizzati/fluent_SA_M085_Re6mln/alfa*`: contiene lo sweep **SST**, non SA.
15. Facoltativo: dire nella didascalia della Table 2.6 che i valori di Du sono letti dalle figure.
16. Capitoli nuovi (sezione 2): Introduction, Turbulence modelling, STREAmS (da valutare), WMLES (Koike 2016, lavoro WMLES di riferimento, deformazione del modello JAXA), Conclusions.
17. Copia locale `progetto_tesi_latex/claude/stato_tesi.md` aggiornata il 14 dicembre (la precedente in `claude/backup/stato_tesi_20261214_1209.md`) e ricopiata per intero nella knowledge del progetto, che era ferma al 10 dicembre pomeriggio (senza la sezione 8.3). Creato `claude/avvio_introduzione.md`, anche nel progetto. Copiati in `claude/` anche `procedura_restart_streams.md`, `avvio_postprocessing_streams.md` e `avvio_scrittura_2_9.md`.
18. **Introduzione:** 1.1 completa (14–15 dicembre) e 1.2 completa (19–20 dicembre). 1.3 inserita il 21 dicembre (obiettivo e collocazione in due paragrafi; struttura dei capitoli provvisoria). Restano: rilettura finale di Francesco; numeri dei capitoli da trasformare in `\ref` dopo la riorganizzazione; frase sulle grandezze confrontate con Koike da rivedere a WMLES finite; capitolo 3 da confermare (dettagli in `claude/avvio_introduzione.md`). La 2.1 presenta già il CRM: evitare ripetizioni e decidere poi se snellirla. Il lavoro WMLES di riferimento è Tamaki e Kawai 2024 (`tamaki2024`, WMLES del CRM alle condizioni di Koike, caso B a 4.87°): così è scritto nella 1.2; da confermare con il relatore. La differenza fra il loro 4.87° e il 4.84° di Koike e delle nostre WMLES va spiegata nel capitolo 5. Da chiedere al relatore: se e come citare la versione non strutturata di STREAmS (articolo non ancora sottomesso). Il 15 dicembre il paragrafo 3 è stato accorciato: l'introduzione dice solo che la LES risolta a parete costa troppo e che la WMLES è praticabile (punti lineari con il Reynolds); esponenti e numeri di Choi e Moin vanno nel capitolo 2, senza riscrivere le frasi dell'introduzione (dettagli in `claude/avvio_introduzione.md`).
19. Modello di sottogriglia e modello di parete usati nelle WMLES: trovati il 22 dicembre negli ini di prod3 (novembre) e in `UPSTREAmS.pdf`: **WALE e modello di parete di equilibrio** (raccordo a max(0.15 mm, seconda cella)). Confermati per prod4 dal riassunto del 24 dicembre (`file_tesi_utili/paper_introduzione/capitolo_2/WMLES del CRM a α 4.84° setup e risultati.md`), che indica **prod4** come run di riferimento (536.9 M celle, medie 13.0–20.0 ms). Mancano ancora: costante di WALE, definizione del filtro nella LES, viscosità della ODE di parete (la bozza UPSTREAmS, sezione 5.4, usa le stesse equazioni e costanti di Larsson et al. 2016: κ 0.41, A+ 17, Pr_t 0.9; da confermare leggendo `compute_wall` nel sorgente su JUPITER). Da ricontrollare per il capitolo 5: il riassunto dà y+ circa 3 per il centro della prima cella, ma dai suoi stessi numeri a η 0.50 (lato 0.047 mm, h_m+ 42 a 0.15 mm) risulta circa 6.5; dopo x/c 0.45 il raccordo è a circa 1.5 celle, contro le circa 3 indicate da Larsson et al.; 9-16 celle in δ99 contro più di 25 raccomandate (Tamaki e Kawai, p. 2492). Dettagli in `claude/avvio_capitolo2.md`.
20. Dal 24 dicembre `MAIN_TESI.tex` include `capitoli/02_turbulence` dopo l'introduzione: finché manca il capitolo su STREAmS, il capitolo RANS è il 3 e la 1.3 (numeri a mano) dice ancora 4. Riorganizzare `capitoli/` e `MAIN_TESI.tex` per i sei capitoli (file nuovi per Turbulence modelling e STREAmS, rinumerazione dei file): non ancora fatto, da decidere con Francesco quando si comincia il capitolo 2. Proposta del 22 dicembre in `claude/avvio_capitolo2.md`: farla all'inizio del capitolo 2, con `git mv` lanciati da Francesco (risolve anche i numeri provvisori della 1.3).
21. **Ritocchi alla 2.1 dopo la 1.2:** togliere le due frasi che ora ripetono la 1.2 ("Since its introduction for the fourth AIAA CFD Drag Prediction Workshop (DPW-IV) … reference configurations …" e "The geometry is publicly available and, over the years, …") e mettere un rimando alla 1.2; sostituire i due "high-fidelity simulations" con WMLES o scale-resolving. Da fare con l'ok di Francesco.
22. **Tinoco 2023 (DPW-VII) nel capitolo RANS:** con la separazione indotta dall'urto le soluzioni si allargano a ventaglio al crescere di α e solo 4 su 34 seguono i dati (Re = 20 milioni, p. 42); possibile fonte per la 2.10 o per la frase della 2.1 sugli α più alti.
23. **Per il capitolo 5:** materiale su Koike (galleria, modello all'80% del modello NASA, cioè circa il 2.2% della scala reale, sensori, tre regimi, 100 m/s) nei commenti del paragrafo 9 di `capitoli/bozza_01_intro.tex`; su Tamaki e Kawai nei commenti del paragrafo 10 (la loro geometria NON ha le gondole: Figg. 4 e 6, viste il 29 dicembre; nel caso B la gobba a St ≈ 0.3 non compare a η = 0.6 e compare a η = 0.64, p. 2502). Fonti possibili, non scaricate: Ohmichi et al. 2018, Ehrle et al. 2020 (confronta con Koike), Ghate et al. 2021, Goc et al. (AIAA 2023-4338), Maeyama et al. 2026 (non trovato); Ueno 2013 (nella cartella) per la scala del modello JAXA.
24. `paper_introduzione/UPSTREAmS.pdf` è la bozza dell'articolo sulla versione non strutturata di STREAmS (Bernardeschi et al.), non pubblicata fino alla tesi (Francesco, 22 dicembre): si usa per capire il codice (schema, modelli, contorni; utile per il capitolo 3) ma non si cita.
25. **Capitolo 2 (Turbulence modelling):** testo completo il 28 dicembre. Restano: rilettura finale nel PDF; rimandi da 1.1 (`ch:turbulence`) e da "Numerical setup" del capitolo RANS (`sec:turb_sst`, `sec:turb_sa`) inseriti la sera del 28 dicembre. Revisione completa dei capitoli 1 e 2 fatta il 28 dicembre: 17 ritocchi approvati da Francesco e inseriti la sera stessa (elenco in `claude/backup/proposte_revisione_cap1_2_20261228.py`). Trovato: Koike p. 2 scrive che sulle ali a freccia lo Strouhal della gobba e' PIU' BASSO di quello dei profili (O(10^-1) contro O(10^0)), al contrario di Tamaki e Kawai p. 2489 e Giannelis p. 66: nella 1.2 le frequenze vanno citate da questi due. Viscous heating dichiarato nel capitolo RANS, sezione "Numerical setup" ("The work of the viscous stresses is not included in the energy equation."). Scelta di Francesco: il capitolo 2 e' una trattazione teorica basata sulle fonti e non deve coincidere con le varianti di Fluent (per esempio il limitatore della SST). Istruzioni e fonti in `claude/avvio_capitolo2.md` (anche nella knowledge del progetto).
26. **Capitolo 5, sezione 5.2 (29 dicembre):** bozza v1 in `capitoli/bozza_05_2_caso_di_prova.tex` (non inserita; fonti sotto ogni paragrafo, voci .bib `jaxa2024` e `dpw8buffet2025` in fondo), figura `figure/fig_jaxa_sensors.pdf` (script `claude/script_figure/plot_jaxa_sensors.py`; usa `mappa_les5.npz` e `trip_lines_wing.dat`). Provata in una copia della tesi: circa 4.5 pagine, nessun errore o riferimento indefinito.
    - **Metodo (richiesta di Francesco, 29 dicembre):** un paragrafo alla volta: prima il contenuto frase per frase deciso insieme, poi il testo, poi il controllo. La bozza v1 e' solo materiale di partenza.
    - **Scaletta della 5.2 approvata il 29 dicembre (sostituisce quella della bozza v1).** 5.2.1 Geometry and flow conditions: (1) che cosa si simula, condizioni di Koike = Test Case 2 del DPW-8; (2) geometria e CAD deformato; (3) condizioni del flusso, con tabella; (4) che cosa non e' riprodotto (pareti, supporto, vibrazioni). 5.2.2 The experiment of Koike et al.: (5) galleria e strumentazione, con figura; (6) trip della galleria; (7) tre regimi; (8) risultati a 4.84 gradi e definizione di Strouhal; (9) dati usati e correzioni. 5.2.3 The WMLES of Tamaki and Kawai: (10) caso B; (11) differenze; (12) dove si scostano dalla galleria. Il nostro trip va nel setup (5.4). Niente sezione finale sulle grandezze ne' tabella delle fonti.
    - **5.2.1 inserita il 29 dicembre** (4 paragrafi approvati e `tab:wmles_conditions`; fonti nei commenti; rivista lo stesso giorno: torsione "up to about 0.77" gradi, risultato di Keye attribuito ai calcoli RANS ala-fusoliera, effetto del supporto con citazione di Tamaki p. 2494). Titolo del capitolo: "Wall-Modelled LES of Transonic Buffet".
    - **5.2.2 The experiment of Koike et al. inserita il 29 dicembre** (5 paragrafi e `fig:wmles_sensors`; voce `jaxa2024` aggiunta a `references.bib`). Provata in una copia: 73 pagine, nessun errore o riferimento indefinito. Backup: `03_risultati_discussione_20261229_prima_5_2_2.tex` e `references_20261229_prima_jaxa2024.bib`. Il file precedente e' in `claude/backup/03_risultati_discussione_20261229_prima_5_2_1.tex`.
    - **5.2.3 The WMLES of Tamaki and Kawai inserita il 29 dicembre** (3 paragrafi; caso B, differenze, scostamenti dalla galleria). Tesi compilata in una copia: 73 pagine, nessun errore o riferimento indefinito. Posizioni dell'urto di Tamaki lette dalla Fig. 17: griglia fine 0.497 e 0.420 a η 0.50 e 0.60, rada 0.515 e 0.466; galleria 0.340 e 0.314-0.322. Backup: `03_risultati_discussione_20261229_prima_5_2_3.tex`.
    - **DPW-8 (decisione di Francesco):** non se ne parla nella 5.2.1; compare solo come origine dei dati sperimentali, scaricati da lui dal sito del DPW-8, che rimanda al database JAXA (`jaxa2024`). Niente citazione JAXA per i CAD.
    - Verifica sui PDF del 29 dicembre: 4.84 gradi e' il valore "Corrected data" del file JAXA (caso 31: 4.8366 gradi, M 0.8487, Re 1.517e6). Rumore della galleria: 7.5 kHz (pareti porose, St circa 4) presente anche a 4.84 gradi in quasi tutti i sensori; 280 Hz (ventola) solo a monte dell'urto. In Koike, Fig. 23, la correlazione fra le due stazioni a 4.84 gradi e' bassa (circa 0.1, letto dalla figura). Koike p. 2 inverte gli ordini di grandezza di St fra ali diritte e a freccia: non citarla per St.
    - Pagina del DPW-8: https://www.aiaa-dpw.org/TestCases/testcases.html (aperta da Francesco). Attenzione: la pagina indica 323 K come temperatura statica, ma e' quella totale (Koike p. 6, dati JAXA).
    - Label: `sec:wmles_case`, `_experiment`, `_conditions`, `_tk`, `_refdata`; `fig:wmles_sensors`; `tab:wmles_conditions`, `tab:wmles_refdata`. Label del capitolo proposta: `ch:wmles`.
    - Convenzione: St = f c_ref/U∞ (come Tamaki e Kawai); la gobba di Koike a 700 Hz vale 0.37 (0.33 e 0.30 con le corde locali a η 0.50 e 0.60).
    - Reynolds delle WMLES ricalcolato dall'ini: 1.5145×10⁶, cioè quello di Koike (1.515×10⁶): 1.51 e 1.515 non sono una discrepanza.
    - Da sapere: Koike p. 2 mette i sensori instazionari sull'ala destra accanto alle prese; il sito JAXA (upc.html) dice prese sull'ala destra e sensori sulla sinistra. La bozza v1 segue JAXA; nella 5.2.2 nuova non si indica l'ala.
    - Stesso caso del gruppo buffet DPW-8/AePW-4 (Test Case 2): il documento indica circa 30 tempi convettivi dopo l'assestamento; la finestra attuale 13.0–20.0 ms ne ha 13.2.
    - Conti del 29 dicembre da registrare nel progetto "CRM WMLES": sui Kulite JAXA divisi in 1408 finestre da 7 ms, Cp_rms a η 0.60 mai sotto 0.115 (WMLES 0.076), a η 0.50 circa il 7% sotto 0.073; costo di prod4 fino a 21.6 ms circa 7000 ore-GPU (235 per tempo convettivo), più 259 del segmento scartato; Tamaki e Kawai a x/c 0.3 hanno circa 16 celle nello strato limite sulla griglia fine (8 sulla rada), prod4 circa 12.
27. **Revisione di tutta la tesi (29 dicembre):** letti i capitoli 1, 2, RANS e la 5.2; controllati 271 richiami bibliografici (32 fonti). Correzioni proposte, con testo attuale e testo nuovo, in `claude/revisione_tesi_20261229.md` (sigle A-F, 36 sostituzioni piu' le grafie). **Applicate il 29 dicembre dopo le risposte di Francesco:** A1, A3-A6, B1, B2, B6-B8, C2-C10, D1-D8, E1-E4, F1-F4 (la A4 e la A5 con le sue parole). La tesi compila in una copia: 73 pagine, nessun errore o riferimento indefinito. Backup: `claude/backup/*_20261229_prima_revisione.tex` e `02_metodologia_setup_20261229_prima_D.tex`.
    - **Decisioni di Francesco:** per la resistenza NTF si segue Rivers 2015 (267 counts), senza citare i dati preliminari di Vassberg 2010; in `tab:val_cruise` non si scrive che i valori sono digitalizzati; nel capitolo RANS resta "high-fidelity" (due volte); l'inizio del capitolo RANS (C1) resta com'era, con la sola citazione spostata.
    - Corretto: `02_metodologia_setup.tex` riga 641 diceva 4.87 gradi per le nostre WMLES, ora 4.84.
    - Sweep fino a 3 gradi, "about the incidence at which shock-induced separation begins" (1.3): Keye 2013 p. 15 (pendenza in calo sopra 3.0 gradi per la separazione da urto) e Koike 2016 pp. 9 e 24.
    - Resistenza NTF a C_L 0.5: 267 counts da Rivers 2015 (Fig. 12, digitalizzata, lettura ricontrollata), circa 275 in Vassberg 2010 (Tabella II, p. 8, dati "preliminary", stesso Test 197).
    - Corretto: all'inizio del capitolo RANS Vassberg 2008 era citato per il ruolo del CRM dopo il DPW-IV, ma l'articolo e' precedente al workshop; ora sostiene la frase sulla geometria e sul punto di progetto (pp. 4-5).
    - Non verificabile per mancanza del PDF: `schlichting1979`.
    - Da decidere: sezione 3.10 vuota (solo TODO), simbolo η usato per due grandezze, numeri dei capitoli scritti a mano nella 1.3, frasi lunghe del capitolo RANS.
28. **Capitolo 5, sezione 5.3 sulla griglia: inserita il 29 dicembre** in `capitoli/03_risultati_discussione.tex` (`sec:wmles_grid`, `sec:wmles_grid_gen`, `sec:wmles_grid_dev`; 7 paragrafi, `fig:wmles_grid_bl`, `fig:wmles_grid_shock`, `tab:wmles_grids`; fonti nei commenti). Figure `figure/fig_wmles_grid_bl.pdf` e `fig_wmles_grid_shock.pdf`, script `claude/script_figure/plot_wmles_grid.py` (legge `griglie_daitarn.tar`). Provata in una copia: 77 pagine, nessun errore o riferimento indefinito. Backup: `03_risultati_discussione_20261229_prima_5_3.tex`. **Da completare con la 5.4 e la 5.5:** due TODO nel .tex (rimando "in the next section" per il trip e riferimento alla 5.5 per l'interpolazione). Regola di Francesco: niente numeri presi solo dai riassunti; se serve si controlla su daitarn.
    - **Percorso reale (Francesco, 29 dicembre):** tre griglie. (1) Griglia iniziale fatta dal professore, che gli diede anche un file di spiegazione: dai file e' **prod2, 254.8 M celle** (`WMLES/impostazione_run.txt`, 7 ottobre), non prod3; trip a x/c 0.10 con ampiezza 0.04. (2) prod3, 435.7 M: tre modifiche insieme, cioe' trip piu' forte (0.08), trip anticipato (0.05) e griglia piu' fitta nello strato limite. (3) prod4, 536.9 M: infittita la zona supersonica, perche' l'urto era risolto male. **Struttura approvata da Francesco:** le tre griglie raccontate per problema e modifica (Grid 1, 2, 3), non come diario, senza figure dei risultati delle prime due; 5.3.1 Grid generation (tipo e dominio; criterio a parete), 5.3.2 Development of the grid (Grid 1; Grid 2; limite di Grid 2 con figura; Grid 3; limite dichiarato), con tabella. **Decisione di Francesco:** non si dice che la prima griglia e' del professore; testo impersonale ("The first grid has..."), senza attribuirla a nessuno. **Motivo del trip a 0.05 (confermato da Francesco):** avere lo strato limite completamente turbolento a monte dell'urto.
    - **Prima griglia, controllata sui file originali:** `snappyHexMeshDict`, `bande.txt`, ini (0.05 mm sul dorso fino a x/c 0.25; zona da 0.4 mm da x/c 0.35, entro 12 mm). Sintomi (`cp_prod2_eta05`, `bl_prod2_eta05`, `transizione_R80`; 4 istanti a η 0.50 e uno a η 0.60): urto a 0.656 e 0.640 contro 0.337 e 0.304; H_k sotto 2 solo da x/c 0.25; 5-10 celle nello strato limite prima dell'urto.
    - **Dove hanno girato:** prod2 su Space, prod3 e prod4 su JUPITER. Francesco accede a tutto da daitarn con RustDesk: preparare un solo script per volta, con uscita in pochi file.
    - Fonti pronte: correlazione delta = 0.37 x Re_x^(-1/5) in larsson2016 (figura a p. 3 del PDF, attribuita a Chapman 1979); senza trip lo strato non diventa del tutto turbolento e l'urto e' troppo a valle: tamaki2024 p. 2495 (caso A, vicino alla crociera).
    - Le celle da 0.05 mm di Grid 2 si fermano a x/c 0.45, invece dello 0.75 del piano del 14 ottobre, per contenere il numero di celle (confermato da Francesco).
    - Attenzione: "13-20 celle" per prod3 vale per l'inizio del calcolo (1.8-2.2 ms); piu' tardi e in prod4 sono 9-16. Non usarlo come effetto della griglia.
    - **Controllato sui dati (Mac):** lato delle facce di parete a η 0.40, 0.50, 0.60 da `wall_les5.npz` (prod3): dorso 0.05 mm fino a x/c 0.45, 0.1 fino a 0.75, poi 0.2 (0.4 oltre 0.86 a η 0.40); ventre 0.05 fino a 0.20, 0.1 fino a 0.36-0.45, poi 0.2. Celle di prod3 per livello: la somma torna (435 748 512). Dominio -6.55/11.06, 0/6.96, -7.37/7.78 m: distanza minima dal velivolo 42 corde medie (lato), massima 64 (valle).
    - **Controllato sulle immagini dei tagli delle griglie** (`file_tesi_utili/screenshot_professore/nuova_mesh/`, η 0.50): prod3 ha celle da 0.4 mm solo fino a 0.20 c sopra il dorso, mentre la zona supersonica arriva a circa 1.2 c, dove le celle sono da 26 mm (0.19 c); prod4 ha 0.4 mm fino a 0.60 c e 0.8 mm fino a 1.55 c.
    - **Da controllare su daitarn/ninja01** (script `claude/raccogli_griglie.sh`: si lancia su daitarn e, via ssh da li', su ninja01 e Space; crea `griglie_*.txt` e `griglie_daitarn.tar`, da mettere in `file_tesi_utili/capitolo_5/`): log di snappyHexMesh e checkMesh di prod4 (celle per livello, qualita'), opzioni di `make_case_prod4.py`, dati e script delle immagini per rifare la figura.
    - Tamaki e Kawai: il testo (p. 2492) cita il "nacelle leading edge", ma le Figg. 3, 6 e 8 mostrano il modello senza gondole. La nota di `avvio_capitolo5.md` su una differenza di geometria non e' confermata; la 5.2.3 va bene com'e'.
    - **Dati arrivati (29 dicembre, `file_tesi_utili/capitolo_5/file_mesh_esportati/`), controllati sui log originali:** Grid 1 254 812 391 celle, Grid 2 435 748 512 (la run usa la versione a 16 domini, 435 749 101), Grid 3 536 905 605 (log del solutore). Stessa cella di fondo (27 047 celle) e stesso dominio per Grid 1 e 2; ricetta di Grid 3 in `LEGGIMI_prod4.txt` e `make_case_prod4.py`: zona supersonica da x/c -0.05 a 0.85, 0.4 mm fino a 0.60 c e 0.8 mm fino a 1.55 c sopra il dorso, costruita come inviluppo della zona M > 1 di Grid 2 (istanti R36, R41, R46, tre sezioni) con margine del 15% + 0.05 c.
    - **Misure nuove a η 0.50:** spessore dell'urto (salto di pressione / gradiente massimo, linee orizzontali, due istanti per griglia): su entrambe le griglie vale circa 2 celle; su Grid 2 passa da 0.7 mm (celle da 0.4) a circa 15 mm = 0.11 c a z/c 0.50 e 25-27 mm = 0.19 c a z/c 0.80; su Grid 3 resta sotto 1.5 mm = 0.011 c fino a z/c 0.80. Grid 1, 20 istanti (4.94-6.84 ms): urto a 0.62-0.65 a η 0.50 e 0.64-0.65 a η 0.60, circa 0.3 corde a valle della galleria (0.656 e 0.640 erano su 4 e 1 istanti).
    - Strato limite di Grid 2 a 3.5-4.6 ms (12 istanti): 10-15 celle fra x/c 0.20 e 0.45, H_k sotto 2 da x/c 0.20 a entrambe le sezioni (Grid 1: 5-10 celle, da 0.25 a η 0.50).
    - **Log di ninja01 arrivati e controllati** (nome ssh `ninja1`): celle per livello di Grid 2 (`prod3_16`) e Grid 3 (`prod4_V3`), somme esatte; esaedri 95.4, 96.2 e 96.8%; non-ortogonalita' massima 64.7, 64.7 e 64.9 gradi; facce con skewness oltre 4: 4, 8 e 11. Il taglio di Grid 1 a η 0.50 (`grid1_cut_s2_R80.npz`) c'e' ma non e' usato.
    - Paragrafi 1-3 della 5.3 approvati nel contenuto da Francesco; chiede una spiegazione piu' chiara dei livelli di raffinamento (par. 1) e una tabella riassuntiva alla fine della 5.3.2. **Figure (scelta di Francesco): due, una per passaggio, mai mescolate.** Grid 1 -> 2: strato limite (spessore stimato e calcolato, celle nello spessore; tabelle `bl_eta05` di prod2, 4 istanti, e `bl_les78` di prod3, 12 istanti). Grid 2 -> 3: urto (mappe delle celle con linea sonica, spessore dell'urto; tagli R46 e R144, spessore su R36, R46, R130, R144). Bozze PNG mandate in chat; i PDF in `figure/` si fanno dopo l'ok. Paragrafi 4-7 proposti in chat.
    - **Revisione del 30 dicembre** (recap del progetto CRM WMLES in `file_tesi_utili/capitolo_5/ricostruzione_mesh/`, controllati sui dati originali): numeri della 5.3 confermati. Modifiche approvate da Francesco e inserite: zona da 0.4 mm di Grid 1 "from about x/c 0.3" (imposta da 0.35, ma il taglio la mostra da 0.26-0.32); lo 0.45 "covers" la posizione misurata dell'urto, il motivo resta il numero di celle; flusso separato dietro il trip fra x/c 0.13 e 0.18; spessore a x/c 0.3 circa 40% sotto la stima e meno delle 25 celle raccomandate (Tamaki p. 2492); zona fine di Grid 3 da tre stazioni (η 0.40-0.60), +15% in quota e +0.05 c, per contenere tutto l'urto, in scala con la corda.
    - **Tabella `tab:wmles_grids`, celle da 0.05 mm di Grid 2: resta 187.1** (187 149 464, griglia della run a 16 domini; deciso da Francesco). Il 187.2 dei recap e' della versione a 32 domini.
    - **Figura nuova `fig:wmles_grid_le`** (`figure/fig_wmles_grid_le.pdf`, nella 5.3.1): celle vere di Grid 3 al bordo d'attacco, dal taglio R144 del solutore; script `script_figure/plot_wmles_grid.py`. Controllo: parete del taglio a 0.005 mm (mediana) dai centri delle facce di parete, nessun buco. La mappa delle celle vicino a parete proposta dal recap (figura A) e' scartata: non si capisce; resta `fig:wmles_grid_bl`.
    - **Per le sezioni seguenti.** 5.5: al passaggio a Grid 3 l'urto a η 0.50 era a circa 0.55 e si muoveva verso monte (0.59 fra 3.5 e 4.6 ms dai dati; lo 0.55 solo dalla figura `f3_urto_tempo.png`, da ricontrollare). 5.4 o 5.7: l'urto finale (0.444) cade dove le celle passano da 0.05 a 0.1 mm, quindi l'altezza di raccordo di 0.15 mm vale 1.5 celle invece di 3 (la 2.7 riporta il limite di circa un terzo).
    - **Rilettura paragrafo per paragrafo (30 dicembre, pomeriggio).** Inseriti: introduzione della 5.3 (tre passi, prima della 5.3.1); descrizione delle celle a parete (celle in gran parte dentro l'aereo rimosse, vertici spostati sulla superficie: **non** sono celle tagliate); `fig:wmles_grid_bl` con due stime dello spessore. Inseriti anche il paragrafo sulla stima dello strato limite nella 5.3.1 (prima stima dal bordo d'attacco, seconda da x/c 0.1) e le due frasi collegate nella 5.3.2 (tolto il "40% smaller"; Grid 2 a meno del 20% dalla seconda stima). 5.3.1 completa; paragrafi su Grid 1 e Grid 2 rivisti (vedi sotto); **5.3 completa**; prossima la 5.4 (setup numerico).
    - **Paragrafi su Grid 1 e Grid 2 riscritti (30 dicembre, approvati da Francesco):** i due riferimenti (esperimento di Koike, WMLES di Tamaki e Kawai) sono dichiarati nell'introduzione della 5.3 e usati nel testo. Urto (η 0.50 / 0.60): Grid 1 0.63 / 0.64, Grid 2 0.59 / 0.59 (3.5-4.6 ms), galleria 0.34 / 0.32, Tamaki 0.50 / 0.42. Strato limite: Koike p. 9 (dischetti del trip sostituiti, risultati diversi ad alta incidenza), Tamaki p. 2495 (caso A, α 2.94°: senza trip urto troppo a valle). Lo spessore non e' misurato in galleria: l'unico riferimento e' Tamaki p. 2492 (circa 2 pollici a x/c 0.3, 1.10 mm alla scala del modello, caso non specificato). "Correlation" sostituito con "empirical formula".
    - **Figura nuova `fig:wmles_grid_zones`** (`figure/fig_wmles_grid_zones.pdf`): zone di celle sopra il dorso di Grid 1 e Grid 2, misurate sui tagli veri, con strato limite e urto. Rifa' la Fig. 14 di `report_piano.pdf`, il cui riquadro (b) e' la griglia proposta, non quella costruita. Celle fini sul ventre di Grid 2 verificate sul taglio: 0.05 mm fra x/c 0.03 e 0.20 (Grid 1: 0.1 mm).
    - Spessore dell'urto anche su Grid 1 (R80, un istante): 3.5 mm a z/c 0.20 e 24 mm a 0.50, quindi il limite c'era gia' ed era piu' forte.
    - **Chiusura della 5.3 (30 dicembre, sera, approvata da Francesco):** paragrafo su Grid 3 reso piu' scorrevole (stessi contenuti); paragrafo finale accorciato, tolte le ripetizioni con introduzione, Grid 2, Grid 3 e 5.2.3. Il 96% delle celle aggiunte in Grid 3 e' da 0.4 o 0.8 mm.
    - **Due figure nuove.** `fig:wmles_grid_zoom` (`fig_wmles_grid_zoom.pdf`, al posto di `fig_wmles_grid_le`, ora in backup): celle vere di Grid 3 a η 0.50 in quattro ingrandimenti, dal dominio alla parete. `fig:wmles_grid_aircraft` (`fig_wmles_grid_aircraft.pdf`, script nuovo `script_figure/plot_wmles_aircraft.py`): lato delle celle prescritto su tutta la superficie, dorso e ventre, e zona fine sopra l'ala in 3D. Dati: `ricostruzione_mesh/walls_jaxa484.npz` (md5 abd7e77e...) e le regole di `make_case_prod4.py`; aree per livello e volumi della zona fine (0.01528 e 0.00656 m3) uguali a `bande.txt`.
    - Posizionamento `[!t]` per `fig:wmles_grid_zoom` e `fig:wmles_grid_zones`: senza, restano da sole in una pagina.
    - **Stima dello spessore, controllata negli script:** la regola che assegna le celle a parete (0.37 x Re_x^-0.2, x dal bordo d'attacco) e' la stessa nelle tre griglie. La stima con lo strato turbolento da x/c 0.1 (piano del 14 ottobre, prima di spostare il trip a 0.05) e' servita a scegliere le zone aggiunte sul dorso di Grid 2 e 3 (0.1 mm entro 1.5 mm). A η 0.50 e x/c 0.30: 1.14 mm dal bordo d'attacco, 0.83 da x/c 0.1, 0.99 da x/c 0.05. Lo spessore calcolato su Grid 2 dista meno del 20% dalla stima da x/c 0.1 fra x/c 0.15 e 0.45. In tesi lo 0.1 si motiva con il trip dell'esperimento (deciso da Francesco).
    - Non scrivere: "la zona da 0.4 mm di Grid 2 parte da x/c 0.15" (a 11 mm dal dorso c'e' gia' da x/c 0.02); la stima di 500 milioni di celle con lo 0.05 mm fino a 0.75 (Grid 3 ne ha 537).
