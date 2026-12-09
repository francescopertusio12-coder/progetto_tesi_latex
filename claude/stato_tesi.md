# Stato della tesi: documento di riferimento

*Ultimo aggiornamento: 9 dicembre 2026. Da aggiornare a fine di ogni sessione di lavoro.*

## 1. Dati generali
- **Autore:** Francesco Pertusio, matricola 1985385, LM in Ingegneria Aeronautica, Sapienza Università di Roma, a.a. 2025/2026.
- **Relatore:** Prof. Matteo Bernardini.
- **Titolo scelto** (concordato con il relatore): *GPU-Accelerated Wall-Modeled Large-Eddy Simulations of the NASA Common Research Model*.
  - Indicazioni del relatore: usare "WMLES" invece di "high fidelity"; non serve nominare STREAmS; no ad "Assessment".
  - **Da fare:** in `MAIN_TESI.tex` c'è ancora il vecchio titolo in italiano ("Analisi CFD multi-fedeltà del NASA Common Research Model: …"), anche in `pdftitle`.
  - **Decisione aperta:** il titolo usa "Modeled" (americano), mentre il testo è in inglese britannico.
- **Obiettivo:** validare STREAmS, il solutore GPU in uso alla Sapienza.
  1. **Capitolo 2:** RANS stazionarie del CRM in crociera, con Fluent e con STREAmS.
  2. **Capitoli successivi:** WMLES del buffet a M = 0.85, α = 4.87°, confrontate con le misure instazionarie di Koike et al. (2016, chiave `koike2016`) e con un lavoro WMLES di letteratura (da definire nel .bib).
     - Le WMLES sono ancora in corso e l'esito non è garantito.

## 2. Struttura del documento e avanzamento
- **Classe e preambolo:**
  - classe `sapthesis`; file principale `MAIN_TESI.tex`, capitoli in `capitoli/`;
  - pacchetti: siunitx, subcaption, tikz, graphicx (`\graphicspath{{figure/}}`), hyperref, microtype, array; `\raggedbottom`.
- **Titoli dei capitoli:** mescolati fra italiano e inglese ("Introduzione", "Conclusioni"), da uniformare in inglese. L'abstract è da scrivere.

| Capitolo / sezione | Stato |
|---|---|
| 01 Introduzione | solo segnaposto (in italiano) |
| **02 Steady RANS Validation at Cruise Conditions** | in gran parte scritto |
| 2.1 Introduction and objectives | fatto |
| 2.2 Test case description (geometria, condizioni, dati di riferimento) | fatto; il 4 dicembre tolti frase e riga di tabella su Sclafani et al. ("three" → "two" references) e il rimando a `sec:val_turb` nella riga di Du di `tab:val_refdata` (la chiave `sclafani2010` resta nel .bib, non citata) |
| 2.3 Grid generation strategy | fatto, con figure |
| 2.4 Numerical setup | fatto; TODO rimando al capitolo di teoria sui modelli di turbolenza |
| 2.5 Mesh sensitivity analysis | fatto su $C_L$ e $C_D$; TODO confronto dei $C_p$ fra le mesh; test con la mesh da 47 M in sospeso |
| 2.6 Validation at cruise conditions (2.6.1 coefficienti, 2.6.2 $C_p$, 2.6.3 campo di moto, 2.6.4 fonti di discrepanza con gli esperimenti) | riorganizzata e inserita il 2 dicembre. Scelta: in 2.6.1 e 2.6.2 solo presentazione dei risultati e confronto, tutte le spiegazioni degli scarti nella 2.6.4. 2.6.1, 2.6.2, 2.6.3 e 2.6.4 riviste con Francesco e inserite il 3 dicembre (2.6.4: introduzione, supporto, transizione, deformazione, sintesi; il blocco sulle pareti è stato tolto e assorbito nell'introduzione); TODO rilettura finale della 2.6; TODO facoltativo: contour della separazione side-of-body |
| 2.7 Turbulence model sensitivity | inserita il 4 dicembre (approvata da Francesco): cinque paragrafi, `tab:val_turb` (Table 2.8), `fig:val_turb_cp` = `fig_cp_turb.pdf` (Figure 2.12). Scelta: solo confronto SST–SA dei propri run a pari α, niente paper, niente regioni separate; l'unico rimando all'ETW è la frase finale sull'urto esterno. Compilata in una copia: nessun errore, riferimento indefinito o overfull |
| 2.8 Angle-of-attack sweep | **inserita il 5 dicembre** (approvata da Francesco così com'era nella bozza `capitoli/bozza_2_8_alpha.tex`); compilata senza errori, riferimenti indefiniti o overfull. Nella stessa modifica, nella 2.5, "about 0.15 per degree" → "about 0.14 per degree" (pendenza dello sweep 0.144). Il 9 dicembre paragrafo d'apertura riscritto con Francesco (un punto solo può tornare per compensazione di errori; si controllano pendenza della portanza e crescita della resistenza; la pendenza è confrontabile con le gallerie nonostante lo spostamento in α; sviluppo dell'urto con α). Tolto per scelta di Francesco il rimando al buffet nell'apertura (resta nel paragrafo finale della 2.8.3). Tre sottosezioni: Lift, Drag, Pressure distributions (label `sec:val_alpha_lift`, `_drag`, `_cp`); `tab:val_alpha`, `fig:val_alpha_coeffs` = `fig_alpha_coeffs.pdf` (a CL–α, b CD–α, c polare, legenda nel quarto riquadro), `fig:val_cp_alpha` = `fig_cp_alpha.pdf` (η 0.283, 0.502, 0.846). Dettagli nella sezione 9 |
| 2.9 Validation of STREAmS | da scrivere |
| 2.10 Summary and implications for the unsteady analysis | da scrivere |
| 03 Discussion of Results | vuoto |
| 04 Conclusioni | segnaposto |

- **Label principali del capitolo 2:**
  - sezioni: `sec:val_alpha`, `sec:val_alpha_lift`, `sec:val_alpha_drag`, `sec:val_alpha_cp`, `sec:val_turb`, `sec:val_intro`, `sec:val_testcase`, `sec:val_geometry`, `sec:val_flow`, `sec:val_refdata`, `sec:val_grid`, `sec:val_domain`, `sec:val_surfmesh`, `sec:val_volmesh`, `sec:val_gridquality`, `sec:val_setup`, `sec:val_mesh`, `sec:val_cruise`, `sec:val_cruise_coeffs`, `sec:val_cruise_cp`, `sec:val_cruise_flow`, `sec:val_cruise_exp`;
  - sezioni citate ma ancora da scrivere: `sec:val_streams`;
  - tabelle: `tab:val_refquantities`, `tab:val_flowconditions`, `tab:val_refdata`, `tab:val_meshparams`, `tab:val_setup`, `tab:val_gridfamily`, `tab:val_cruise`, `tab:val_turb`, `tab:val_alpha`.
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
  - viscous heating **disattivato** in entrambi i run (SST e SA); nella 2.4 non è scritto: decisione aperta se dichiararlo;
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
- **Chiavi del .bib:** `vassberg2008`, `rivers2015`, `rivers2010` (non citata), `koike2016`, `du2017`, `vassberg2010`, `morrison2010`, `sclafani2010` (provvisoria), `schlichting1979`, `fluent2024`, `rivers2012support`, `keye2013`, `eberhardt2014`, `cartieri2017`.

## 8. STREAmS e run Spalart–Allmaras
- STREAmS (SA) è stato girato sulla **mesh baseline** da 27,558,305 celle, confermato dal log del codice. Risultati: `cp_eta_diversi/CRM_slices_processed.csv` (colonne eta, x_c, Cp, surface).
- Run Fluent SA sulla stessa baseline, α = 2.38°, inizializzazione ibrida, circa 3200 iterazioni; $C_L$ e $C_D$ costanti entro circa 200 iterazioni (monitor `cl-rfile`, `cd-rfile`).
  - $C_L$ = 0.50523427 (SST 0.49931053, Δ +0.0059, circa 0.04° di α con 0.15/°); $C_D$ = 0.02769584 = 276.96 counts (Δ −0.6).
  - Ripartizione (force report, vettore (0.99914, 0, 0.04153)): pressione 153.03, attrito 123.95 counts (SST ricalcolati dallo stesso output: 151.13 e 126.46; Δ +1.90 e −2.51).
  - Per componente, SA (p / f): fusoliera 43.69 / 57.35, ala 114.34 / 53.49, coda −2.72 / 13.10, basi −1.23 e −1.05. Δ rispetto a SST: fusoliera +1.06 / −3.90, ala +0.24 / +0.93, coda +0.51 / +0.46.
  - $C_L$ per componente: SST fusoliera 0.06118, ala 0.45538, coda −0.01726; SA 0.06092, 0.46000, −0.01569.
  - $C_M$ = −0.051173 (p −0.052896, v +0.001723); fusoliera +0.04899, coda +0.06035, ala −0.16047. Δ rispetto a SST −0.0122 (ala −0.0062, coda −0.0061, fusoliera 0). Nel report del momento la y del centro era 33.678 invece di 11.906: irrilevante per il momento attorno a y.
  - $C_p$ SA: `RANS/cp_eta_diversi/dati_digitalizzati/M085_Re6mln_experimental_comparison/cp/spalart_almaras/cp_eta_XXX_sa`. Urto sul dorso (gradiente massimo, script `plot_cp_turb.py --urti`): SST 0.539, 0.508, 0.450, 0.498 a η 0.502, 0.603, 0.846, 0.950; SA 0.545, 0.524, 0.472, 0.485. A 0.950 la SA ha urto più netto e aspirazione −0.70 contro −0.65. Ventre e stazioni interne identici.
  - Servono anche per la 2.9 (STREAmS contro Fluent SA sulla stessa griglia). STREAmS: $C_L$ 0.522 in `wall_mean_coefficients_27mln.csv` (α da confermare).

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
  - `~/Documents/MATLAB/tesi/RANS/cp_eta_diversi`, che contiene:
    - `andamento_cp_eta_XXX`: esportazioni Fluent, baseline SST a 2.38°;
    - `andamento_cp_eta_XXX_exp.csv`: ETW;
    - `dati_digitalizzati/`: $C_p$ di Du, cl/cd/cm di NTF, Ames ed ETW, twist. **Il file del twist viene da Rivers 2010 e non va usato** (etichette incoerenti); per il twist vale la lettura della Fig. 27 di Rivers 2015 (sezione 6). I file cl/cd/cm di NTF, Ames ed ETW vengono dai pannelli ingranditi della Fig. 12 di Rivers 2015 (α circa 2–4°);
    - `plot_cp_cruise.py`: genera `fig_cp_cruise.pdf`; si lancia con `python3 plot_cp_cruise.py . fig_cp_cruise.pdf`.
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
3. Sezione 2.7: inserita il 4 dicembre. Resta aperto solo se dichiarare nella 2.4 che il viscous heating è disattivato.
4. Sezione 2.8: inserita il 5 dicembre. Resta solo l'eventuale sostituzione del punto a 2.38° (oggi baseline) con quello della medium, quando arriva il nuovo run di Francesco: cambierebbero una riga di `tab:val_alpha`, il punto vuoto di `fig_alpha_coeffs.pdf` (rigenerare con `plot_alpha_sweep.py`) e la frase sul punto di crociera nell'apertura della 2.8.
5. Sezione 2.9, STREAmS: setup, trasferimento della mesh, confronto con Fluent SA e con le misure.
6. Sezione 2.10, sintesi e implicazioni per le WMLES.
7. Sezione 2.5: $C_p$ per mesh, test da 47 M, numero esatto di celle delle mesh rade.
8. Rimando al capitolo di teoria sui modelli di turbolenza (2.4).
9. Titolo in `MAIN_TESI.tex`, titoli dei capitoli in inglese, abstract, coerenza "Modeled"/"Modelled".
10. Decidere se togliere `rivers2010` e `sclafani2010` dal .bib (Sclafani è già stato tolto dalla 2.2.3; nessuna delle due chiavi è citata).
11. Rinominare (Francesco) la cartella `Desktop/file_tesi_utili/grafici_digitalizzati/fluent_SA_M085_Re6mln/alfa*`: contiene lo sweep **SST**, non SA.
12. Facoltativo: dire nella didascalia della Table 2.6 che i valori di Du sono letti dalle figure.
13. Da qui in poi: capitoli WMLES (Koike 2016, lavoro WMLES di riferimento, deformazione del modello JAXA).
