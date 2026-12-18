# Script di post-processing STREAmS per la sezione 2.9

Scritti il 10 dicembre 2026 e provati su dati sintetici. **Non ancora provati sui file veri.**
Si lanciano su daitarn (servono solo python3 e numpy; matplotlib per le figure; pandas è facoltativo).
Tutti gli script stanno nella stessa cartella, perché importano `streams_lib.py`.

| Script | Cosa fa | Uscite |
|---|---|---|
| `streams_lib.py` | costanti (riferimenti, estremi delle sezioni Fluent, Fluent SA), lettura di csv e patch, stile delle figure | — |
| `coeff_streams.py` | $C_L$, $C_D$ (p, f), $C_M$ (p, v), totali, per patch e per componente | `coeff_streams.json` |
| `tab_streams.py` | tabella STREAmS / Fluent SA / differenza, formato di `tab:val_turb` | `tab_streams.tex` (bozza) |
| `cp_streams.py` | $C_p$ dell'ala alle sei stazioni, x/c locale | `cp_streams.csv` |
| `plot_cp_streams.py` | figura dei $C_p$ (STREAmS, Fluent SA, ETW) oppure `--urti` | `fig_cp_streams.pdf` + png |
| `plot_conv_streams.py` | storia di $C_L$ e $C_D$ da `progress.out`, statistiche finali | `fig_streams_conv.pdf` + png |

## Scelte da controllare sui dati veri
- **Patch:** il componente si ricava dal nome della patch in `boundaries_00000X.dat` (`fus`/`body` → fuselage, `ala`/`wing` → wing, `coda`/`tail` → tail, `te`/`base` → bases). Se un nome non viene riconosciuto: `--group nome_patch=componente`.
- **Indice delle facce:** lo script prova la numerazione delle facce della partizione (offset 0, −1, +1 rispetto alla prima faccia della patch) e, se non va, il numero d'ordine fra le facce di parete. Stampa il modo usato e il numero di facce per patch, da confrontare con `boundaries`.
- **Forze:** se la somma è maggiore di 1 sono in N e si dividono per q S, con q da p, T, U della sezione 3 di `stato_tesi.md` (2032.99 Pa).
- **$C_p$:** x/c con bordo d'attacco e d'uscita locali (estremi delle sezioni Fluent spostati lungo la freccia per la y di ogni faccia); dorso e ventre dal segno di $n_z$, con il verso delle normali riconosciuto dalla quota; solo facce della patch dell'ala (niente basi del bordo d'uscita, niente coda).
- **Convergenza:** in tesi solo $C_L$ e $C_D$, tutta la storia con la linea a 100,100 (decisione del 10 dicembre). Le colonne 4 e 5 di `progress.out` (forse residui, non verificato nel sorgente) si vedono solo con `--res`, non per la tesi.

## Comandi (run di settembre da 27 M)
Copia dal Mac a daitarn (adattare utente e nome della macchina):
```
scp -r ~/Desktop/progetto_tesi_latex/claude/script_streams melissa@daitarn:~/PERTUSIO/
```
Su daitarn:
```
S=~/PERTUSIO/script_streams
cd ~/PERTUSIO/WBT_MEDIA_27mln && mkdir -p post_2_9 && cd post_2_9
python3 $S/coeff_streams.py ..
python3 $S/tab_streams.py coeff_streams.json
python3 $S/cp_streams.py ..
python3 $S/plot_cp_streams.py cp_streams.csv ../cp_eta_diversi --urti
python3 $S/plot_cp_streams.py cp_streams.csv ../cp_eta_diversi fig_cp_streams.pdf
python3 $S/plot_cp_streams.py cp_streams.csv ../cp_eta_diversi fig_cp_streams_punti.pdf --punti
python3 $S/plot_conv_streams.py ../progress.out --out fig_streams_conv.pdf
```
Sul run nuovo: stessi comandi nella cartella del run nuovo (dopo `postprocess_wall.py`), con
`--mark 100100` in `plot_conv_streams.py` se si disegnano insieme la storia di settembre e quella nuova.
