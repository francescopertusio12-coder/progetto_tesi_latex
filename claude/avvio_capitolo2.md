# Avvio della chat di scrittura del capitolo 2 (Turbulence modelling)

*Scritto il 22 dicembre 2026. Da leggere insieme a `stato_tesi.md` (sezioni 1, 2, 3, 8 e 12) e a `claude/avvio_introduzione.md` (regole di stile e fatti già verificati, per esempio su Choi e Moin).*

## Situazione
- Introduzione completa in bozza (1.1, 1.2, 1.3), su GitHub dal 21 dicembre (commit `cc8bf5f`).
- Il capitolo RANS è oggi il capitolo 2 (`capitoli/02_metodologia_setup.tex`, label `ch:rans_validation`), quasi completo; diventerà il 4.
- Il capitolo 2 della struttura finale (Turbulence modelling) non ha ancora un file. La struttura in sei capitoli è stata approvata il 14 dicembre (stato, sezione 2).

## Scopo e criterio
- Criterio deciso con Francesco: ogni sezione serve a un capitolo successivo, e si approfondisce solo ciò che si usa. Niente teoria che Francesco non saprebbe difendere all'esame: nel dubbio, chiedere.
- Il capitolo dice come funzionano i metodi; l'introduzione ha già detto perché servono (1.1, paragrafo 3: costo della LES risolta a parete, WMLES con numero di punti lineare nel Reynolds, metodi ibridi come alternativa). Le frasi della 1.1 non vanno riscritte: si riprendono con un rimando all'indietro.

## Aggiornamento del 24 dicembre 2026 (vale su quello che segue; versione estesa nella knowledge del progetto)
- **Struttura approvata:** 2.1 Governing equations; 2.2 Turbulence and its scales; 2.3 Turbulent boundary layers; 2.4 From direct simulation to turbulence modelling; 2.5 RANS modelling; 2.6 Large-eddy simulation; 2.7 Wall-modelled LES. Obiettivo circa 13 pagine, in 2-3 giorni.
- **Stato (26 dicembre):** premessa, 2.1, 2.2 e 2.3 inserite in `capitoli/02_turbulence.tex` (fonti in `capitoli/bozza_02_turbolenza.tex`), voci `schlichting2017` e `pope2000` nel .bib, tesi compilata in una copia senza errori (61 pagine). 2.4 accorciata su richiesta di Francesco (26 dicembre): solo DNS, costo e passaggio ai modelli, versione 2 inserita il 27 dicembre (label `sec:turb_modelling`, voce `moin1998`; tesi compilata in una copia, 63 pagine, nessun errore). Media, sforzi di Reynolds e chiusura vanno nella 2.5; filtro, sforzi di sottogriglia, confronto RANS-LES e `fig_energy_spectrum.pdf` nella 2.6 (voce `larsson2016`). Testo della versione 1, da riusare: `claude/backup/bozza_2_4_v1_20261226.tex`.
- **2.5 (27 dicembre, ore 15):** introduzione e 2.5.1 "Averaged equations" inserite (label `sec:turb_rans`, `sec:turb_rans_equations`; equazioni `eq:turb_favre`, `eq:turb_rans_mass`, `eq:turb_rans_momentum`, `eq:turb_rans_energy`, `eq:turb_reynolds_stress`; voce `wilcox2006`; tesi compilata in una copia, 63 pagine, nessun errore). Fonte delle equazioni: Wilcox 2006, p. 248, eq. (5.47)-(5.49), scelta da Francesco al posto del sito NASA. Sottosezioni diventate quattro: 2.5.1 equazioni mediate, 2.5.2 Boussinesq, 2.5.3 Spalart-Allmaras (fonte: articolo del 1994), 2.5.4 k-omega SST (fonte: Menter 1994, non Wilcox), che chiude con i limiti sui flussi separati.
- **2.5.2 "The Boussinesq hypothesis":** inserita il 27 dicembre (label `sec:turb_rans_boussinesq`); copia in `claude/backup/bozza_2_5_2_boussinesq_20261227.tex`. Equazioni `eq:turb_boussinesq` (Wilcox p. 250 eq. (5.53); k p. 245 eq. (5.34)) e `eq:turb_heat_flux` (p. 250 eq. (5.54)): quest'ultima resta numerata solo se richiamata nella 2.6.
- **2.5.3 "The Spalart--Allmaras model":** inserita il 27 dicembre (label `sec:turb_sa`, equazione `eq:turb_sa`, voce `spalart1994`). Francesco vuole testi asciutti: nella 2.5.2 ha fatto accorciare gli ultimi due paragrafi. Testo rivisto la sera del 27 dicembre dopo un controllo critico sulle fonti.
- **2.5.4 "The k--omega SST model":** scritta, rivista e inserita il 27 dicembre su richiesta di Francesco (label `sec:turb_sst`, equazioni `eq:turb_sst_k` e `eq:turb_sst_omega`, voce `menter1994`; tesi compilata in una copia, 67 pagine, nessun errore). Chiude con i limiti delle RANS sui flussi separati e introduce la LES. **2.5 completa: prossimo passo 2.6.** Da proporre: nella sezione "Numerical setup" del capitolo RANS sostituire il TODO con il rimando a `sec:turb_sst` e `sec:turb_sa`.
- **2.6 "Large-eddy simulation":** inserita il 28 dicembre (label `sec:turb_les`, `sec:turb_les_equations`, `sec:turb_sgs`, `sec:turb_les_wall`; equazioni `eq:turb_sgs`, `eq:turb_wale`; figura `fig:turb_spectrum`; voci `martin2000`, `nicoud1999`, `larsson2016`). Fonti in `capitoli/bozza_02_turbolenza.tex`. PDF di Martin et al. in `capitolo_2/example.pdf`. TODO della 2.2 risolto. Punto delicato per la 2.7: Larsson (p. 3) scrive che sotto Re_tau circa 600 la WMLES fa risparmiare al massimo meta' dei punti, e nel nostro caso Re_tau e' circa 130-280: una frase onesta nella 2.7; risposta per l'esame: Reynolds imposto dall'esperimento di Koike, stesso flusso calcolato con WMLES da Tamaki e Kawai. Costante C_w di WALE da trovare nel sorgente su JUPITER (capitolo 5).
- **2.7 "Wall-modelled LES":** inserita il 28 dicembre (label `sec:turb_wmles`, `sec:turb_wm`, `sec:turb_wm_height`, `sec:turb_wm_application`; equazioni `eq:turb_wm_momentum`, `eq:turb_wm_energy`, `eq:turb_wm_viscosity`; figura `fig:turb_wmles` = `figure/fig_wmles_schema.pdf`, script `claude/script_figure/plot_wmles_schema.py`; nessuna voce .bib nuova; tesi compilata in una copia, 73 pagine, nessun errore). Rimando della 2.3 risolto. Fonti pagina per pagina in `capitoli/bozza_02_turbolenza.tex`. Francesco ha chiesto: citazione subito dopo i nomi degli autori; finale prudente sul Reynolds, senza anticipare i risultati (i valori di Re_tau vanno nel capitolo 5); tolta la frase di Pope p. 635.
- **Capitolo 2 completo (28 dicembre).** Resta la rilettura finale; rimandi da 1.1 (`ch:turbulence`) e da "Numerical setup" del capitolo RANS (`sec:turb_sst`, `sec:turb_sa`) inseriti la sera del 28 dicembre. Revisione completa dei capitoli 1 e 2 fatta il 28 dicembre: 17 ritocchi approvati da Francesco e inseriti la sera stessa (elenco in `claude/backup/proposte_revisione_cap1_2_20261228.py`). Trovato: Koike p. 2 scrive che sulle ali a freccia lo Strouhal della gobba e' PIU' BASSO di quello dei profili (O(10^-1) contro O(10^0)), al contrario di Tamaki e Kawai p. 2489 e Giannelis p. 66: nella 1.2 le frequenze vanno citate da questi due. Viscous heating dichiarato nel capitolo RANS, sezione "Numerical setup" ("The work of the viscous stresses is not included in the energy equation."). Scelta di Francesco: il capitolo 2 e' una trattazione teorica basata sulle fonti e non deve coincidere con le varianti di Fluent (per esempio il limitatore della SST).
- **Per l'esame, WMLES a Reynolds basso:** Reynolds imposto da Koike; la stima di Larsson (p. 3) riguarda i punti risparmiati e vale per celle allungate (p. 2: Dx+ 40, Dz+ 20, Dy+ 1). Con celle cubiche, per passare da circa 13 a circa 2 unita' di parete servirebbero 12-24 volte le celle attuali e un passo temporale 8 volte piu' piccolo (stima nostra, ordine di grandezza, da 187 M celle L13 e 4-8 strati per livello).
- **Riassunto del setup WMLES arrivato** (`WMLES del CRM a α 4.84° setup e risultati.md`, cartella `capitolo_2/`): run di riferimento prod4; valori sul dorso prima dell'urto nella sezione 4 del riassunto. Dettagli nella versione della knowledge.
- **Per il capitolo 5:** Koike mette i trip al 10% della corda e riporta che sostituirli ha cambiato i risultati di una prova; prod3 ha il trip al 5%: da dichiarare e motivare.
- **Metodo:** per ogni sezione ragionamento in italiano e testo inglese insieme; inserimento dopo l'ok.
- **PDF** in `file_tesi_utili/paper_introduzione/capitolo_2/`: Moin e Mahesh 1998, Schlichting e Gersten 2017, Pope 2000, Nicoud e Ducros 1999, Larsson et al. 2016 (citare da `Larsson_review.pdf`).
- **Modelli delle WMLES:** WALE e modello di parete di equilibrio, raccordo a max(0.15 mm, seconda cella); costante di WALE da chiedere.
- **Re_tau stimato per prod3** (dorso, eta 0.5, transitorio): 137, 285, 487 a x/c 0.2, 0.3, 0.5; raccordo a y+ circa 45, cioe' 0.35, 0.16 e 0.09 di delta.
- **Viscous heating** disattivato nei run Fluent: la 2.1 presenta le equazioni generali e non dice che ogni simulazione le risolve per intero.

## Appunti sui contenuti (scaletta precedente)
1. Equazioni di Navier–Stokes compressibili; media di Reynolds e di Favre (per le RANS), filtro e filtro di Favre (per la LES). Solo quello che serve alle sezioni successive.
2. Il problema della turbolenza: gamma di scale, cascata di energia, costo della DNS con il Reynolds (stima del numero di punti). Serve a motivare RANS e LES.
3. RANS: ipotesi di Boussinesq; Spalart–Allmaras e k-ω SST nella forma usata. È il bersaglio del TODO della 2.4 (`capitoli/02_metodologia_setup.tex`, riga 329: "aggiungere il rimando al capitolo di teoria in cui sono descritti i modelli di turbolenza"). Dati del setup già noti:
   - Fluent: SST in formulazione standard; SA con produzione basata sulla vorticità, senza curvature correction né corner flow correction (stato, sezione 3);
   - STREAmS: SA (`rans_model = 0`), variante da verificare (stato, sezione 8.1).
4. LES: filtraggio e modello di sottogriglia usato nelle WMLES di STREAmS (ancora da sapere: stato, sezione 12, punto 19).
5. Il problema della parete: scale dello strato limite interno (unità di parete, sottostrato viscoso, zona logaritmica) e numero di punti per WRLES e WMLES. Qui vanno gli esponenti e i numeri di Choi e Moin (Re^13/7 per la WRLES, Re per la WMLES; Table I), che la 1.1 non riporta per scelta del 15 dicembre.
   - Attenzione (fatti verificati il 14–15 dicembre): i "da uno a tre ordini di grandezza" di Choi e Moin valgono per un profilo da Re_c = 10^7 in su; a Re_c = 10^6 i numeri sono vicini (3.6×10^7 contro 5.2×10^7). Possibile domanda all'esame: perché la WMLES al Reynolds di Koike (1.5×10^6)? Risposta da preparare, magari con il relatore.
6. WMLES: idea (risolvere lo strato esterno, modellare quello interno), modelli a sforzo di parete all'equilibrio, punto di raccordo, requisiti di griglia (celle per spessore di strato limite); poi il modello di parete di STREAmS.
7. Facoltativo: metodi ibridi RANS-LES (DES, DDES, ZDES), molto usati nella letteratura sul buffet del CRM. Da decidere con Francesco se serve: la 1.1 li nomina, la 1.2 non li cita più.

## Collegamenti con il resto della tesi
- 1.1, paragrafo 3: "These methods are described in the next chapter" ha un TODO e diventa un `\ref` alla label del capitolo 2 (proposta: `ch:turbulence`).
- 1.3, paragrafo 13 (provvisorio): descrive già il capitolo 2 ("after the compressible Navier--Stokes equations and the cost of resolving all the scales of turbulence, it describes the RANS approach with the Spalart--Allmaras and k--ω SST models, large-eddy simulation and the wall-modelled approach adopted in the WMLES"). Va tenuto coerente con la scaletta finale.
- 2.4 (capitolo RANS): TODO del rimando ai modelli di turbolenza.
- Capitolo 3 (STREAmS, da valutare): se c'è, lì vanno il metodo numerico e l'implementazione, e nel capitolo 2 solo i modelli. Se non c'è, decidere dove vanno modello di sottogriglia e modello di parete "come implementati".
- Capitolo 5: le scelte di griglia delle WMLES (celle per spessore di strato limite, punto di raccordo) si appoggeranno alla sezione 6.

## Domande da fare per prime
1. Modello di sottogriglia e modello di parete delle WMLES di STREAmS (chiesti il 12 e il 14 dicembre, senza risposta).
2. Il capitolo 3 su STREAmS si fa? Cambia cosa va nel capitolo 2.
3. Metodi ibridi RANS-LES: sì o no.
4. Livello di dettaglio delle equazioni: quali scrivere per intero.
5. Riorganizzazione dei file (sotto).

## Riorganizzazione dei file (stato, sezione 12, punto 20)
Proposta da decidere con Francesco all'inizio della chat:
- rinominare i file dei capitoli secondo i sei capitoli (`02_metodologia_setup.tex` → capitolo 4; file nuovi per i capitoli 2, 3 e 5; `04_conclusioni.tex` → 6; `03_risultati_discussione.tex`, vuoto, sostituito dal capitolo WMLES), con `git mv` per non perdere la storia;
- aggiornare gli `\include` di `MAIN_TESI.tex`;
- lasciare invariate tutte le label.

Dopo la riorganizzazione i numeri scritti a mano nel paragrafo 13 della 1.3 diventano `\ref`, e il rimando del paragrafo 8 della 1.2 dà "Chapter 4". I `git mv` li lancia Francesco (la VM di `device_bash` non cancella file senza permesso e git lascerebbe file `.lock`).

## Fonti
- Già nel .bib: `choi2012` (Choi e Moin), `goc2021`, `spalart2016`, `slotnick2014`, `fluent2024` (manuale di Fluent, per le formulazioni di SA e SST come implementate).
- Candidate, da scaricare e verificare nei PDF (riferimenti presi dalla bibliografia di Tamaki e Kawai 2024 o molto noti, non ancora letti):
  - Pope, *Turbulent Flows*, Cambridge University Press, 2000 (scale della turbolenza, costo della DNS, strato limite di parete);
  - Spalart e Allmaras, "A one-equation turbulence model for aerodynamic flows" (AIAA Paper 92-0439, 1992; versione su La Recherche Aérospatiale, 1994): dati da verificare;
  - Menter, "Two-equation eddy-viscosity turbulence models for engineering applications", AIAA Journal 32(8), 1994: dati da verificare;
  - Piomelli e Balaras, "Wall-layer models for large-eddy simulations", Annu. Rev. Fluid Mech. 34, 2002 (rif. [23] di Tamaki e Kawai);
  - Larsson, Kawai, Bodart e Bermejo-Moreno, "Large eddy simulation with modeled wall-stress: recent progress and future directions", Mech. Eng. Rev. 3(1), 2016 (rif. [24]);
  - Bose e Park, "Wall-modeled large-eddy simulation for complex turbulent flows", Annu. Rev. Fluid Mech. 50, 2018 (rif. [25]);
  - Kawai e Larsson, "Wall-modeling in large eddy simulation: length scales, grid resolution, and accuracy", Phys. Fluids 24, 2012 (rif. [38]; Tamaki e Kawai lo citano per il requisito di più di 25 celle nello strato limite);
  - modello di sottogriglia e modello di parete: dalla fonte originale, quando si sa quali sono.
- Come per l'introduzione: leggere nel PDF ogni affermazione prima di citarla.

## Come lavorare (regole emerse con l'introduzione)
- Prima la scaletta del capitolo; poi un paragrafo alla volta: struttura frase per frase con le fonti, bozza, inserimento dopo l'ok (backup, sostituzioni esatte, compilazione).
- Bozza proposta: `capitoli/bozza_02_turbolenza.tex`, con le fonti frase per frase nei commenti.
- Stile: discorso semplice e lineare; transizioni esplicite fra i paragrafi; poche citazioni, testo leggibile anche senza; niente dettagli superflui; numeri solo dove servono; ortografia britannica; un paragrafo per riga; equazioni numerate solo se richiamate.
- Dentro ogni `\cite` le chiavi vanno in ordine alfabetico (sapthesis numera la bibliografia in ordine alfabetico).
- Compilazione di prova nel workspace cloud (la VM sul Mac non ha siunitx), con `\includeonly` e gli .aux degli altri capitoli.
- Git lo gestisce Francesco: comandi alla fine. I backup in `claude/backup/` sono esclusi da git; `MAIN_TESI.bbl` non è più tracciato dal 21 dicembre.
