# Avvio della chat sul post-processing STREAmS (sezione 2.9)

*Scritto il 10 dicembre 2026. Da leggere insieme a `stato_tesi.md` (sezione 8.1) e a `claude/procedura_restart_streams.md`.*

**Stato al 10 dicembre pomeriggio:** i punti 1–5 di "Cosa preparare" sono fatti sul run di settembre (script in `claude/script_streams/`, risultati e decisioni nella sezione 8.2 di `stato_tesi.md`). Resta da rilanciare tutto sul run nuovo; la scrittura della 2.9 prosegue con `claude/avvio_scrittura_2_9.md`.

## Situazione
- Il run STREAmS di settembre sulla baseline (27,558,305 celle) ha la viscosità sbagliata (Re ≈ 4.52×10⁶) e la distanza dalla parete troncata a 2.73 m (sezione 8.1).
- Il 10 dicembre Francesco ha preparato su Space il nuovo run (`/lustre/scratch/1042/PERTUSIO/WBT_MEDIA_2BOI_mu`): viscosità corretta, restart dal campo a 100,100 iterazioni. La prova da 10 iterazioni era in coda. Dopo vengono il run lungo (circa 30,000 iterazioni) e il job finale da 100 iterazioni per medie di parete e slice.
- **Obiettivo di questa chat:** preparare script, tabelle e figure della 2.9 sui dati del run di settembre da 27 M, che hanno lo stesso formato e la stessa mesh del run nuovo. Quando il run nuovo finisce, basta rilanciare gli script sui file nuovi. I numeri del run di settembre **non** vanno in tesi.

## Come si lavora (decisione di Francesco del 10 dicembre)
- **Analisi dei risultati e lancio delle simulazioni: su daitarn** (workstation, utente `melissa`, cartella `~/PERTUSIO/`) e su Space. **Sul Mac si scrive solo la tesi.**
- Claude non raggiunge daitarn né Space: prepara gli script (testandoli, quando può, su file piccoli allegati in chat), Francesco li copia su daitarn, li lancia e incolla gli output.
- Le figure finali vanno poi copiate nella cartella della tesi sul Mac (`~/Desktop/progetto_tesi_latex/figure/`).
- Quando nella chat è collegata la cartella della tesi sul Mac: la copia di `stato_tesi.md` nella knowledge del progetto è più recente di quella locale (`claude/stato_tesi.md`), perché è stata aggiornata il 9 e 10 dicembre senza accesso alla cartella. Fare un backup della copia locale in `claude/backup/` e sostituirla; copiare lì anche `procedura_restart_streams.md` e questo file.

## Dati
**Su daitarn, cartella esistente `~/PERTUSIO/WBT_MEDIA_27mln/`** (scelta di Francesco). I risultati del post-processing di settembre che c'erano (`wall_mean_*`) sono stati spostati in `post_settembre/` per non sovrascriverli; poi sono stati copiati da Space (comando nella chat del 10 dicembre):
- `progress.out` (31 MB, una riga per iterazione, 1–100,100);
- `wall_var_mean00000X.bin` e `wallinfo_00000X.bin` (circa 155 MB in tutto): medie di parete delle ultime 100 iterazioni;
- `singleideal.ini` (letto da `postprocess_wall.py` per p, T, U, α, area);
- `boundaries_00000X.dat` e `mesh_info_00000X.dat` (patch e numero di facce per partizione);
- `field_info1.dat`;
- copie di `postprocess_wall.py` ed `estrazione_cp_eta_diversi_CRM.py` da `~/PERTUSIO/WBT_47mln/`;
- controllo del 10 dicembre: dimensioni identiche a quelle di Space; `wall_var_mean` e `wallinfo` coerenti fra loro (header di 24 B più 24 valori in doppia precisione per faccia; 4 B più 56 B per faccia), 626,383 facce di parete in tutto, 19,648 nella partizione 0 (= coda 17,781 + base del bordo d'uscita della coda 1,867 secondo `boundaries_000000.dat`).

**Già su daitarn:**
- `~/PERTUSIO/WBT_47mln/`: run da 47 M di settembre, post-processato l'11 settembre (`wall_mean_faces.csv` 465 MB, `wall_mean_coefficients.csv`, `CRM_slices_processed.csv`, script, `comando_post_process.txt`);
- `~/PERTUSIO/WBT_MEDIA_27mln/post_settembre/`: `wall_mean_coefficients.csv` e `wall_mean_faces.csv` del 27 M di settembre, per il controllo del punto 1.

**Riferimenti per i confronti:** copia della cartella del Mac `~/Documents/MATLAB/tesi/RANS/cp_eta_diversi/` su daitarn in `~/PERTUSIO/WBT_MEDIA_27mln/cp_eta_diversi/`, con:
- $C_p$ Fluent SA: `dati_digitalizzati/M085_Re6mln_experimental_comparison/cp/spalart_almaras/cp_eta_XXX_sa`;
- $C_p$ Fluent SST: `andamento_cp_eta_XXX`; ETW: `andamento_cp_eta_XXX_exp.csv`;
- `CRM_slices_processed.csv`: $C_p$ STREAmS usati finora, probabilmente del run da 47 M (il file di daitarn pesa 198,182 B: controllare la dimensione).

Gli script delle figure della tesi (stile e criteri da riusare) sono sul Mac in `~/Desktop/progetto_tesi_latex/claude/script_figure/`, in particolare `plot_cp_turb.py` (stile SST/SA, criterio dell'urto) e `plot_cp_cruise.py`.

## Cosa preparare
1. **Coefficienti globali:** `postprocess_wall.py` così com'è, sulla cartella del 27 M, con `--drag-dir 0.999137,0,0.041527 --lift-dir 0,0,1 --area-ref 191.845 --no-cp-plot`. Controllo: $C_L$ 0.52197, $C_D$ 0.02934 (pressione 0.01679, attrito 0.01255), valori del post-processing di settembre.
2. **$C_M$ e ripartizione per componente** (script nuovo, senza toccare quello di settembre): da `wall_mean_faces.csv` (colonne rank, local_face_index, x, y, z, Fp_*, Fv_*) e `boundaries_*.dat`.
   - $C_M$ attorno a (33.678, 11.906, 4.520) m, asse y, positivo cabrante, $c_\mathrm{ref}$ 7.005 m, area 191.845 m²: $M_y = \sum[(z-z_r)F_x - (x-x_r)F_z]$.
   - Patch: `boundaries_*.dat` dà per ogni partizione nome, numero di facce e prima faccia. Nella partizione 0 le facce interne sono 22,039,399 e la prima di contorno è 22,039,400: numerazione probabilmente da 1. Verificare che `local_face_index` di `wallinfo` usi la stessa numerazione.
   - Controllo: la somma delle componenti deve ridare i totali del punto 1. Confronto con Fluent SA per componente (sezione 8 di `stato_tesi.md`).
3. **$C_p$ alle sei stazioni** (versione rivista dell'estrazione): fascia attorno a y = η·29.3815 m; x/c con gli estremi delle sezioni Fluent (tabella nella sezione 10 di `stato_tesi.md`) invece che con minimo e massimo dei punti; esclusione delle basi del bordo d'uscita (meglio con la patch `te_ala` che con la normale); dorso e ventre con il segno di $n_z$. Posizioni d'urto con lo stesso criterio di `plot_cp_turb.py --urti`.
4. **Storia di convergenza** da `progress.out`: $C_L = F_z\cos\alpha - F_x\sin\alpha$, $C_D = F_x\cos\alpha + F_z\sin\alpha$ con F = colonne 6–8 (pressione) + 9–11 (viscosa), assi corpo, già adimensionali. Le colonne 4–5 sembrano residui (circa 3 decadi), significato da verificare nel sorgente (`~/BERNARDESCHI/code_unstructured_with_chemistry/` su Space, è il sorgente di oggi: può differire da quello di settembre).
5. **Figure**, con lo stile delle istruzioni del progetto (cmr10, larghezza 5.48 in, soluzione presente `#1f4e8c`, ETW `#1a1a1a`):
   - convergenza ($C_L$ e $C_D$ in funzione delle iterazioni);
   - $C_p$ alle sei stazioni: STREAmS, Fluent SA, ETW, stesso formato di `fig_cp_cruise.pdf`;
   - tabella STREAmS / Fluent SA / differenza.
6. **Più avanti:** piani di Mach a η 0.502 e 0.846 dalle slice del job finale (formato da capire; Francesco le apre in ParaView).

## Cose note che servono
- Su Space `numpy` va in crash sul nodo di login (OpenBLAS apre troppi thread): prima di Python, `export OPENBLAS_NUM_THREADS=1`. A settembre il post-processing era stato fatto su daitarn.
- `postprocess_wall.py` importa matplotlib e imposta `text.usetex`: con `--no-cp-plot` non serve LaTeX.
- Fluent SA sulla stessa mesh: $C_L$ 0.50523, $C_D$ 276.96 counts (pressione 153.03, attrito 123.95), $C_M$ −0.051173 (sezione 8 di `stato_tesi.md`).

## Decisioni da chiedere a Francesco
- Figura di convergenza: solo il tratto del run nuovo (dopo il cambio di viscosità) o anche la storia di settembre?
- Colori e stili di STREAmS e Fluent SA nella figura dei $C_p$ (proposta: lo stesso stile di SST e SA in `fig_cp_turb.pdf`).
- Tabella per componente in tesi o solo totali?
- Costi di calcolo in tesi?
