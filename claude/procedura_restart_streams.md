# Procedura: restart del run STREAmS WBT con la viscosità corretta

*Scritta il 10 dicembre 2026 a partire dagli output di Space; da verificare passo per passo. [D] = dedotto dai file, non verificato nel sorgente. Aggiornata il 10 dicembre pomeriggio: passo 6 (medie su circa 5000 iterazioni) e passo 7 (script nuovi).*

## 1. Cosa si sa del codice e di una cartella di run

**Catena:** Fluent Meshing → CGNS → `cgns2streams.py` → `mesh_*.bin` + `boundaries_*.dat` (8 partizioni) → `walldist.exe` (`walldist_*.bin`) → `streams_2.exe` → post-processing (`postprocess_wall.py`, poi gli script di `claude/script_streams/`).

**File letti dal run del flusso:**
- `singleideal.ini`: tutte le impostazioni;
- `mesh_00000X.bin`, `boundaries_00000X.dat`: mesh in 8 partizioni, dalla conversione (3 settembre);
- `gridgeo_00000X.bin`: geometria calcolata dal codice. Con `skipgrid = 0` la calcola e la scrive ("Writing gridgeo" nel log); con `skipgrid = 1` la rilegge [D];
- `walldist_00000X.bin`: distanza dalla parete, da `walldist.exe` (3 settembre, troncata a 2.729 m);
- `rst0_00000X.bin` + `field_info0.dat`: campo di restart e contatori (iterazione, tempo, numero di uscite). Il codice legge `rst0` e scrive `rst1_*` e `field_info1.dat` [D];
- `slice.dat`: piani di slice;
- `streams_2.exe`, `submit_8.sh` (PBS, 1 nodo, 8 H100, `mpirun -np 8`, output aggiunto a `out.log`; lo script fa solo questo).

**Dopo ogni job va lanciato a mano `rinomina.sh`:** rinomina `rst1_*` → `rst0_*` e `field_info1.dat` → `field_info0.dat`, e mette `restart_type = 2` nell'ini. Senza, il job successivo riparte dal restart vecchio e il lavoro dell'ultimo job si perde. Dopo l'ultimo job di settembre non è stato lanciato (in cartella ci sono sia `rst0` sia `rst1`).

**File scritti a ogni lancio:** `out.log` (aggiunto in coda), `progress.out`, `mesh_info_*`, `halo_info_*`, `wallinfo_*`, `wall_var_mean*`, `WALL_VAR/`, `WALL_VAR_MEAN/`, `WALLBIN/`, `SLICE/`, `MESH/` (pvtu, quando calcola la geometria [D]), `gpu_usage.log`.

**`restart_type`** (1 e 2 confermati da Francesco il 10 dicembre):
- 0: partenza da zero;
- 1: ripartenza dal restart azzerando le statistiche; il contatore delle iterazioni continua (nell'ultimo job: iterazioni 100,001–100,100, `itav = 14`);
- 2: ripartenza proseguendo le statistiche; è quello che imposta `rinomina.sh`. Per un caso stazionario la differenza conta solo per le medie del job finale.
- Il `sed` di `rinomina.sh` cambia **tutte** le righe che iniziano con `restart_type =`, anche quella della sezione `[walldist]`: prima di lanciare `walldist.exe` controllare quella riga (nel run da 47 M era rimasta a 2, probabilmente per questo).

**Uscite a "tempo":** con il local time stepping il tempo non è fisico (circa 1.58e-8 s per iterazione). Gli intervalli `dtsave_*` vanno ragionati in iterazioni: 5e-6 s ≈ 317 iterazioni; 5e-4 s ≈ 31,700.

**Altre note di Francesco (10 dicembre):** le slice le prende di solito con un run a parte, breve, e le apre in ParaView copiando la cartella `SLICE`; le due partenze da zero di settembre prima del run buono erano state scartate per errori nel codice; `field_info0.dat` non è stato modificato a mano; significato delle colonne 4–5 di `progress.out` e di "averaged timing" non noto; spazio su scratch sufficiente.

**Punti incerti:** se la distanza dalla parete è riletta da `walldist_*.bin` o salvata in `gridgeo`; se `mesh_info`/`halo_info` servono anche in ingresso; formato delle uscite SLICE. La prova da 10 iterazioni (punto 4) serve a controllarli.

## 2. Nuova cartella e copie (su Space)

```
cd /lustre/scratch/1042/PERTUSIO
mkdir WBT_MEDIA_2BOI_mu
cd WBT_MEDIA_2BOI_mu && pwd
V=../WBT_MEDIA_2BOI

cp -p $V/mesh_0*.bin $V/boundaries_*.dat $V/mesh_info_*.dat $V/halo_info_*.dat .
cp -p $V/gridgeo_*.bin $V/walldist_*.bin .
for f in $V/rst1_*.bin; do b=$(basename "$f"); cp -p "$f" "rst0_${b#rst1_}"; done
cp -p $V/field_info1.dat field_info0.dat
cp -p $V/streams_2.exe $V/singleideal.ini $V/slice.dat $V/submit_8.sh $V/rinomina.sh .
mkdir -p MESH SLICE WALLBIN WALL_VAR WALL_VAR_MEAN
du -sh .
```
- Si riparte dal campo più recente (100,100 iterazioni: `rst1` e `field_info1` della cartella vecchia, rinominati).
- Circa 29 GB (gridgeo 20 GB). Se lo spazio è un problema, `gridgeo_*.bin` si può collegare con `ln -s` invece di copiarlo.
- `progress.out` non si copia: quello nuovo conterrà solo il nuovo tratto (per la figura di convergenza si uniscono i due file).
- Le cartelle di uscita si creano vuote per prudenza: non si sa se il codice le crea da solo.
- Verificato il 10 dicembre: `field_info0.dat` della cartella vecchia ha `icyc0 = 100000`, `field_info1.dat` ha `icyc0 = 100100`.

## 3. Modifiche

```
sed -i 's/^sutherland = .*/sutherland = 0.00001716, 273.11, 110.56/' singleideal.ini
sed -i 's/^num_iter = .*/num_iter = 10/' singleideal.ini
sed -i 's/^enable_slice = .*/enable_slice = 0/' singleideal.ini
sed -i 's/^enable_wall_vtu = .*/enable_wall_vtu = 0/; s/^enable_wall_bin = .*/enable_wall_bin = 0/' singleideal.ini
sed -i 's/^#PBS -N .*/#PBS -N WBTmu/; s/^#PBS -l walltime=.*/#PBS -l walltime=03:00:00/' submit_8.sh
grep -n -E "^(sutherland|restart_type|num_iter|enable_slice|skipgrid) " singleideal.ini
grep -n -E "PBS -N|walltime" submit_8.sh
```
- `restart_type` resta 1, come nell'ultimo job di settembre: il primo job riparte dal campo copiato e azzera le statistiche del run vecchio.
- `skipgrid` resta 1: si rilegge la geometria copiata.
- Slice disattivate nel run lungo: nel run vecchio ogni uscita del piano y = 10 m pesava circa 150 MB (49 GB in tutto).
- Uscite di parete (`enable_wall_vtu`, `enable_wall_bin`) spente nella prova e nel run lungo, come fa di solito Francesco quando non raccoglie statistiche; gli altri `dtsave_*` sono già grandi, `dtsave_restart` resta 5e-4.

## 4. Prova da 10 iterazioni

```
qsub submit_8.sh
```
A fine job:
```
grep -n -E "Mixture viscosity|Global number|Total volume|Writing gridgeo" out.log
head -3 progress.out; tail -3 progress.out
ls -l --time-style=long-iso rst*_000000.bin field_info*.dat
```
Da controllare:
- "Mixture viscosity" = 1.897e-5;
- nessun "Writing gridgeo" (geometria riletta);
- `progress.out` comincia a 100101, con colonna 8 vicina a 0.5225 (il restart è stato letto);
- c'è un `rst1` nuovo.

Se è tutto a posto: `bash rinomina.sh`, come dopo ogni job.

## 5. Run lungo

```
sed -i 's/^num_iter = .*/num_iter = 30000/' singleideal.ini
qsub submit_8.sh
```
A fine job: `bash rinomina.sh`.
Circa 37 minuti di calcolo a 0.074 s per iterazione. Poi si guarda la storia di $C_L$ e $C_D$ con `plot_conv_streams.py ... --solo-stat` (copiando `progress.out` su daitarn, o su Space con `export OPENBLAS_NUM_THREADS=1`): deriva, ampiezza e periodo dell'oscillazione del $C_D$ di pressione. Si decide se servono altre iterazioni.

## 6. Job finale per le medie

- `restart_type = 1`, da rimettere a mano perché `rinomina.sh` l'ha portato a 2: le statistiche partono dall'inizio del job.
- `num_iter = 5000` (decisione del 10 dicembre, al posto delle 100 di settembre). Sul run di settembre la resistenza di pressione oscilla con un periodo di circa 2500 iterazioni (scarto quadratico 0.44 counts): con medie su 100 iterazioni il valore dipendeva dalla fase (293.5 contro 293.9 counts mediando su 5000). 5000 iterazioni sono circa due periodi e circa 6 minuti di calcolo. Se il run lungo mostra un periodo diverso, scegliere un multiplo intero del periodo.
- Riaccendere `enable_wall_vtu = 1` e `enable_wall_bin = 1`, come nel job finale di settembre, per avere `wall_var_mean*.bin` e `WALL_VAR_MEAN/`. Controllare che `dtsave_wall*` non produca troppe uscite in 5000 iterazioni (5000 × 1.58e-8 ≈ 7.9e-5 s).
- Piani di Mach: copiare `../WBT_47mln/slice.dat` (piani a η 0.201, 0.502, 0.603, 0.846, 0.950 e y = 10 m) e `enable_slice = 1`, con `dtsave_slice` scelto per avere una sola uscita (o poche) nei 7.9e-5 s del job: ogni uscita pesa circa 150 MB per piano. In alternativa, come fa di solito Francesco, un job breve a parte solo per le slice. Da preparare quando ci si arriva.

## 7. Post-processing

Su Space `numpy` va in crash sul nodo di login (troppi thread OpenBLAS): prima `export OPENBLAS_NUM_THREADS=1`, oppure copiare su daitarn `wall_var_mean*.bin`, `wallinfo_*.bin`, `boundaries_*.dat`, `singleideal.ini`, `progress.out`.

```
python3 postprocess_wall.py . --drag-dir 0.999137,0,0.041527 --lift-dir 0,0,1 --area-ref 191.845 --no-cp-plot
```
Poi gli script di `claude/script_streams/` (comandi nel `README.md`): `coeff_streams.py` ($C_M$ e componenti), `tab_streams.py` (tabella), `cp_streams.py` e `plot_cp_streams.py` ($C_p$), `plot_conv_streams.py` con il `progress.out` di settembre e quello nuovo e `--mark 100100` (convergenza).
