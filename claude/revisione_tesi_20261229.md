# Revisione della tesi, 29 dicembre 2026

Letti tutti i capitoli presenti: 1, 2, RANS e 5.2. Ogni voce ha una sigla.

**Esito (29 dicembre, decisioni di Francesco):**

- **Applicate:** A1, A3, A6, B1, B2, B6, B7, B8, C2–C10, D1–D8, E1–E4, F1–F4.
- **Applicate con testo diverso:** A4 ("can be attributed mostly to the solver itself"); A5 ("up to 3°, about the incidence at which shock-induced separation begins").
- **Non applicate:** A2 (per la resistenza NTF si segue Rivers 2015), B3 (non si scrive che i valori sono digitalizzati), B4 e B5 (resta "high-fidelity"), C1 (resta il testo vecchio; corretta solo la citazione di Vassberg 2008, spostata nella frase su allungamento, freccia e C_L di progetto).
- La parte G è ancora da decidere.

Le sostituzioni A–F sono state provate insieme in una copia: ogni testo si trova una sola volta, la tesi compila senza errori né riferimenti indefiniti e resta di 73 pagine. I numeri di riga sono quelli dei file prima delle modifiche.

## Citazioni: esito

- Controllati i 271 richiami (32 fonti) sui PDF o, per i dati JAXA, sul sito. Le fonti dicono quello che la tesi attribuisce loro, con un'eccezione: **Vassberg 2008 all'inizio del capitolo RANS** (riga 12) è citato per dire che il CRM "è diventato" un riferimento dopo il DPW-IV, ma l'articolo è precedente al workshop. Si risolve con C1.
- **Resistenza NTF:** il valore in tabella (267 counts) è letto bene da Rivers 2015, ma Vassberg 2010 dà circa 275 counts per la stessa prova. Si risolve con A2.
- **Non verificabile:** `schlichting1979` (stima di y⁺ sulla mesh). Non ho il PDF; la formula è quella nota.
- Voci del .bib mai citate, quindi assenti dalla bibliografia: `rivers2010`, `sclafani2010`. A `rivers2012support` manca il DOI.

## A. Da correggere (errori e affermazioni troppo forti)

### A1 · `02_metodologia_setup.tex`, riga 641

4.87° è l'incidenza di Tamaki e Kawai; la nostra è 4.84° (come in 1.3 e 5.2).

Ora:
```latex
The buffet condition investigated with WMLES in the following chapters, $\alpha = \SI{4.87}{\degree}$, lies beyond this break.
```
Proposta:
```latex
The buffet condition investigated with WMLES in Chapter~\ref{ch:wmles}, $\alpha = \SI{4.84}{\degree}$, lies beyond this break.
```

### A2 · `02_metodologia_setup.tex`, riga 427

Vassberg 2010, Tabella II, p. 8 (NTF Test 197, WBH, Re 5 milioni, C_L 0.5): 274.0, 276.1 e 275.3 counts, media 275.1, dati detti "preliminary". In tabella abbiamo 267, letto da Rivers 2015, Fig. 12. Ho ricontrollato la lettura: è giusta, sono le due fonti a non coincidere. Incidenza (3.02°) e C_M (+0.038 contro +0.040) invece tornano.

Ora:
```latex
is 8 to 18 counts lower than the computed value, and the measured pitching moment is positive, between $+0.036$ and $+0.045$, about 0.08 higher than the computed one.
```
Proposta:
```latex
is 8 to 18 counts lower than the computed value. The preliminary NTF data reported in the summary of DPW-IV give a higher drag at the same lift, about 275 counts~\cite{vassberg2010}. The measured pitching moment is positive, between $+0.036$ and $+0.045$, about 0.08 higher than the computed one.
```

### A3 · `02_metodologia_setup.tex`, riga 23

Il modello usato è l'SST, non il k-omega di Wilcox.

Ora:
```latex
compare the $k$--$\omega$ and Spalart--Allmaras turbulence models
```
Proposta:
```latex
compare the SST $k$--$\omega$ and Spalart--Allmaras turbulence models
```

### A4 · `02_metodologia_setup.tex`, riga 25

Più avanti (3.9.1, riga 651) il testo dice che cambiano anche la condizione all'uscita, il lavoro degli sforzi viscosi e la conducibilità: "solver itself" era troppo forte.

Ora:
```latex
the differences between the two solutions can be attributed to the solver itself.
```
Proposta:
```latex
the differences between the two solutions are due to the solver and to the few differences in the setup described in Section~\ref{sec:val_streams_setup}.
```

### A5 · `01_introduzione.tex`, riga 44

Lo sweep si ferma a 3°, dove la portanza è ancora lineare; il capitolo RANS non mostra l'inizio della separazione.

Ora:
```latex
to compute an angle-of-attack sweep up to the incidences at which shock-induced separation begins.
```
Proposta:
```latex
to compute an angle-of-attack sweep from \SI{0}{\degree} to \SI{3}{\degree}.
```

### A6 · `01_introduzione.tex`, riga 29

In crociera l'ala è indeformata e in scala reale, nel buffet è deformata e in scala del modello JAXA: stessa configurazione, non stessa geometria.

Ora:
```latex
On the same geometry, a solver can therefore be validated
```
Proposta:
```latex
On the same configuration, a solver can therefore be validated
```

## B. Coerenza di numeri, didascalie e termini

### B1 · `02_metodologia_setup.tex`, riga 427

2.88, 2.99 e 3.02 meno 2.38 = 0.50, 0.61, 0.64. Alla riga 616 si dice "about 0.6°, the same offset".

Ora:
```latex
about half a degree more than the computation. The measured drag
```
Proposta:
```latex
\SI{0.5}{\degree} to \SI{0.6}{\degree} more than the computation. The measured drag
```

### B2 · `02_metodologia_setup.tex`, riga 523

Come B1.

Ora:
```latex
part of the offset of about half a degree observed in
```
Proposta:
```latex
part of the offset of \SI{0.5}{\degree} to \SI{0.6}{\degree} observed in
```

### B3 · `02_metodologia_setup.tex`, riga 407

Che i valori siano digitalizzati oggi è scritto solo nella didascalia della figura dello sweep.

Ora:
```latex
for the ETW the measured point closest to the design lift is used.}
```
Proposta:
```latex
for the ETW the measured point closest to the design lift is used. The values of Du and Agarwal and of the wind tunnels are digitised from the figures of the respective papers.}
```

### B4 · `02_metodologia_setup.tex`, riga 21

Indicazione del relatore: "WMLES", non "high fidelity".

Ora:
```latex
Before turning to high-fidelity simulations of buffet, however,
```
Proposta:
```latex
Before turning to the WMLES of buffet, however,
```

### B5 · `02_metodologia_setup.tex`, riga 25

Come B4.

Ora:
```latex
that is also employed for the high-fidelity simulations presented later in this thesis.
```
Proposta:
```latex
that is also employed for the WMLES presented later in this thesis.
```

### B6 · `02_metodologia_setup.tex`, riga 21

L'acronimo RANS è già definito nei capitoli 1 e 2; trattini uniformati a "wing--body--tail".

Ora:
```latex
steady Reynolds-Averaged Navier-Stokes (RANS) simulations of the CRM in the wing-body-tail configuration (WBT0)
```
Proposta:
```latex
steady RANS simulations of the CRM in the wing--body--tail configuration (WBT0)
```

### B7 · `02_metodologia_setup.tex`, riga 229

Regola di stile: niente "default".

Ora:
```latex
with the default transition ratio of 0.272.
```
Proposta:
```latex
with a transition ratio of 0.272.
```

### B8 · `02_metodologia_setup.tex`, riga 326

Come B7.

Ora:
```latex
is kept constant at the default value of \SI{0.0242}{W/(m.K)}.
```
Proposta:
```latex
is kept constant at \SI{0.0242}{W/(m.K)}.
```

## C. Ripetizioni

### C1 · `02_metodologia_setup.tex`, riga 12

La storia del CRM e del DPW è già nella 1.2: qui restano solo le informazioni nuove (allungamento, freccia, C_L di progetto). Toglie anche la citazione di Vassberg 2008 dalla frase sul CRM "diventato" un riferimento: l'articolo è del 2008 e non può dirlo.

Ora:
```latex
Since its introduction for the fourth AIAA CFD Drag Prediction Workshop (DPW-IV), the NASA Common Research Model (CRM), shown in Figure~\ref{fig:val_crm_iso}, has become one of the reference configurations for the validation of CFD methods applied to transonic transport aircraft~\cite{vassberg2008}. It combines a contemporary supercritical wing, with an aspect ratio of 9 and a quarter-chord sweep angle of \SI{35}{\degree}, with a fuselage representative of a wide-body airliner, and it was designed to cruise at $M_\infty = 0.85$ with a lift coefficient $C_L = 0.5$. The geometry is publicly available and, over the years, the model has been tested in several transonic wind tunnels and simulated with a wide variety of solvers, grids and turbulence models, many of them within the DPW series. The resulting body of experimental and numerical data makes the CRM a natural starting point for this work, which moves from the steady cruise condition to the unsteady buffet regime.
```
Proposta:
```latex
The CRM, introduced in Section~\ref{sec:intro_buffet} and shown in Figure~\ref{fig:val_crm_iso}, combines a supercritical wing, with an aspect ratio of 9 and a quarter-chord sweep angle of \SI{35}{\degree}, with a wide-body fuselage, and is designed to cruise at $M_\infty = 0.85$ with a lift coefficient $C_L = 0.5$~\cite{vassberg2008}. Over the years it has been tested in several transonic wind tunnels and simulated with a wide variety of solvers, grids and turbulence models, many of them within the DPW series. The resulting body of experimental and numerical data makes it a natural starting point for this work, which moves from the steady cruise condition to the unsteady buffet regime.
```

### C2 · `02_metodologia_setup.tex`, riga 21

"Reference data are abundant" compare tre volte (1.2, 1.3 e qui). Resta nella 1.2.

Ora:
```latex
since the flow is steady and largely attached and reference data are abundant.
```
Proposta:
```latex
since the flow is steady and largely attached.
```

### C3 · `01_introduzione.tex`, riga 44

Come C2.

Ora:
```latex
where the boundary layers are largely attached and reference data are abundant.
```
Proposta:
```latex
where the boundary layers are largely attached.
```

### C4 · `02_metodologia_setup.tex`, riga 427

Stessa frase in chiusura di due sottosezioni consecutive (righe 427 e 480). Resta nella seconda (C5).

Ora:
```latex
where the workshop results are compared with the NTF data~\cite{vassberg2010}. The causes of these differences are discussed in Section~\ref{sec:val_cruise_exp}.
```
Proposta:
```latex
where the workshop results are compared with the NTF data~\cite{vassberg2010}.
```

### C5 · `02_metodologia_setup.tex`, riga 480

Una frase sola per coefficienti e pressioni.

Ora:
```latex
nearly independent of the grid refinement~\cite{keye2013}. The causes of these differences are discussed in Section~\ref{sec:val_cruise_exp}.
```
Proposta:
```latex
nearly independent of the grid refinement~\cite{keye2013}. The causes of the differences from the measurements, in the coefficients as well as in the pressures, are discussed in Section~\ref{sec:val_cruise_exp}.
```

### C6 · `02_metodologia_setup.tex`, riga 523

"Not used for a quantitative assessment" compare tre volte (523, 538, 625). Resta nella sintesi (C8).

Ora:
```latex
between the present computation and the uncorrected measurements, so that the measured drag is not used for a quantitative assessment. Finally,
```
Proposta:
```latex
between the present computation and the uncorrected measurements. Finally,
```

### C7 · `02_metodologia_setup.tex`, riga 625

Come C6; divide anche una frase di 68 parole.

Ora:
```latex
As at the cruise point, the measured drag is not used for a quantitative assessment: it is not corrected for the support, whose effect is larger than these differences and changes with incidence, from 26 counts at \SI{0}{\degree} to 42 counts at \SI{2.5}{\degree} and 60 counts at \SI{5}{\degree} in the computations of Rivers and Hunter~\cite{rivers2012support}, and it is further affected by transition (Section~\ref{sec:val_cruise_exp}).
```
Proposta:
```latex
As discussed in Section~\ref{sec:val_cruise_exp}, the measured drag is affected by transition and is not corrected for the support. The effect of the support is larger than these differences and changes with incidence: in the computations of Rivers and Hunter it grows from 26 counts at \SI{0}{\degree} to 42 counts at \SI{2.5}{\degree} and 60 counts at \SI{5}{\degree}~\cite{rivers2012support}.
```

### C8 · `02_metodologia_setup.tex`, riga 538

Ripeteva quasi per intero il paragrafo precedente (riga 536).

Ora:
```latex
Taken together, the effects that are absent from the computations explain most of the differences found in Sections~\ref{sec:val_cruise_coeffs} and~\ref{sec:val_cruise_cp}. The incidence offset is consistent with the combined effect of the support and of the aeroelastic twist, both of which reduce the lift of the model at a given incidence, and the difference in pitching moment is due mainly to the support, with a contribution of the twist, although the two together do not close it completely. The measured drag is dominated by the support interference and is further affected by transition, so that it is not used for a quantitative assessment. On the outer wing the twist explains the level of suction, whereas the position of the shock and the aft loading remain overpredicted by RANS computations on both the rigid and the deformed geometries, and for this discrepancy no cause has been identified in the studies considered here.
```
Proposta:
```latex
Taken together, the support and the aeroelastic twist explain most of the differences found in Sections~\ref{sec:val_cruise_coeffs} and~\ref{sec:val_cruise_cp}: the incidence offset, the level of suction on the outer wing and, although not completely, the difference in pitching moment, which is due mainly to the support. The measured drag is affected by both the support and transition, and is therefore not used for a quantitative assessment. The position of the shock and the aft loading on the outer wing remain instead overpredicted by RANS computations on both the rigid and the deformed geometries, and for this discrepancy no cause has been identified in the studies considered here.
```

### C9 · `02_metodologia_setup.tex`, riga 536

La conclusione è già nell'ultima frase del paragrafo dopo (C8).

Ora:
```latex
still place it downstream of the measured one. The deformation therefore does not, on its own, explain the position of the shock computed on the outer wing.
```
Proposta:
```latex
still place it downstream of the measured one.
```

### C10 · `02_metodologia_setup.tex`, riga 712

La spiegazione del centro dei momenti compare tre volte (530, 574, 712): restano le prime due.

Ora:
```latex
in agreement with the higher lift of the wing; since the outer wing lies behind the moment reference centre (Section~\ref{sec:val_cruise_exp}), the same change makes the contribution of the wing to the pitching moment more nose-down.
```
Proposta:
```latex
in agreement with the higher lift of the wing and, as in Section~\ref{sec:val_turb}, with its more nose-down contribution to the pitching moment.
```

## D. Frasi troppo lunghe

### D1 · `02_metodologia_setup.tex`, riga 104

Frase di 57 parole divisa in due.

Ora:
```latex
who compared the measurements obtained on the same CRM model in three facilities, the NASA Langley National Transonic Facility (NTF), the NASA Ames \SI{11}{ft} Transonic Wind Tunnel and the European Transonic Wind Tunnel (ETW), at different conditions, including the DPW-IV main test case, which is the one investigated here.
```
Proposta:
```latex
who compared the measurements obtained on the same CRM model in three facilities: the NASA Langley National Transonic Facility (NTF), the NASA Ames \SI{11}{ft} Transonic Wind Tunnel and the European Transonic Wind Tunnel (ETW). The tests cover different conditions, including the DPW-IV main test case, which is the one investigated here.
```

### D2 · `02_metodologia_setup.tex`, riga 151

Divisa in tre.

Ora:
```latex
Two kinds of regions are involved: those of high surface curvature, such as the leading and trailing edges and the fuselage nose, which are handled through the surface sizing controls, and those associated with flow features
```
Proposta:
```latex
Two kinds of regions are involved. The first are those of high surface curvature, such as the leading and trailing edges and the fuselage nose, which are handled through the surface sizing controls. The second are those associated with flow features
```

### D3 · `02_metodologia_setup.tex`, riga 182

Divisa in due.

Ora:
```latex
where the radius of curvature is smallest, so as to resolve the suction peak and the strong pressure gradients that follow it, while the maximum size of \SI{50}{mm} limits
```
Proposta:
```latex
where the radius of curvature is smallest, so as to resolve the suction peak and the strong pressure gradients that follow it. The maximum size of \SI{50}{mm} limits
```

### D4 · `02_metodologia_setup.tex`, riga 478

Tre stazioni, tre frasi.

Ora:
```latex
while the measurements place it between 40\% and 50\%; at $\eta = 0.846$ the computed shock is found at about 45\% of the chord, whereas the measured one lies between 20\% and 40\%; at $\eta = 0.950$ the measured
```
Proposta:
```latex
while the measurements place it between 40\% and 50\%. At $\eta = 0.846$ the computed shock is found at about 45\% of the chord, whereas the measured one lies between 20\% and 40\%. At $\eta = 0.950$ the measured
```

### D5 · `02_metodologia_setup.tex`, riga 532

Due frasi di oltre 50 parole divise.

Ora:
```latex
In the pressure distributions its effect grows towards the tip: at $\eta = 0.283$ it is negligible, while further outboard the rigid geometry overpredicts the suction over the supersonic region and the twisted one reproduces the measured level, except at $\eta = 0.950$, where the suction remains too high, which suggests that the actual twist was larger than the published one. Even with the measured twist, however, the computed shock on the outer wing lies downstream of the measured one, with a higher aft loading; the authors indicate this
```
Proposta:
```latex
In the pressure distributions its effect grows towards the tip. At $\eta = 0.283$ it is negligible, while further outboard the rigid geometry overpredicts the suction over the supersonic region and the twisted one reproduces the measured level. The exception is $\eta = 0.950$, where the suction remains too high, which suggests that the actual twist was larger than the published one. Even with the measured twist, however, the computed shock on the outer wing lies downstream of the measured one, with a higher aft loading. The authors indicate this
```

### D6 · `02_metodologia_setup.tex`, riga 616

Divisa in due.

Ora:
```latex
reach the same lift as the computations at an incidence about \SI{0.6}{\degree} higher, the same offset found at the cruise point (Section~\ref{sec:val_cruise_coeffs}), and their slope, between 0.14 and 0.16 per degree, is close to the computed one, so that
```
Proposta:
```latex
reach the same lift as the computations at an incidence about \SI{0.6}{\degree} higher, the same offset found at the cruise point (Section~\ref{sec:val_cruise_coeffs}). Their slope, between 0.14 and 0.16 per degree, is close to the computed one, so that
```

### D7 · `02_metodologia_setup.tex`, riga 656

Divisa in due.

Ora:
```latex
with a period of about 2500 iterations and a peak-to-peak amplitude of about 1.5 counts; the oscillation is confined
```
Proposta:
```latex
with a period of about 2500 iterations and a peak-to-peak amplitude of about 1.5 counts. The oscillation is confined
```

### D8 · `02_metodologia_setup.tex`, riga 712

Divisa in due.

Ora:
```latex
when the SST model is replaced by the Spalart--Allmaras model, but it is larger, so that on the outer wing STREAmS places
```
Proposta:
```latex
when the SST model is replaced by the Spalart--Allmaras model, but it is larger. On the outer wing STREAmS therefore places
```

## E. Sezione 5.2 (testo nuovo, già inserito)

### E1 · `03_risultati_discussione.tex`, riga 15

Era l'unica frase sopra le 45 parole della 5.2.

Ora:
```latex
Unlike the RANS computations of Chapter~\ref{ch:rans_validation}, which were made with the undeformed wing, the simulations use a CAD model in which the wing has the deformation measured in the experiment at this incidence~\cite{koike2016}: the tip
```
Proposta:
```latex
The RANS computations of Chapter~\ref{ch:rans_validation} were made with the undeformed wing. Here, instead, the wing of the CAD model has the deformation measured in the experiment at this incidence~\cite{koike2016}: the tip
```

### E2 · `03_risultati_discussione.tex`, riga 44

"It" poteva riferirsi alla correzione.

Ora:
```latex
so it may still be present in the experimental data.
```
Proposta:
```latex
so this effect may still be present in the experimental data.
```

### E3 · `03_risultati_discussione.tex`, riga 75

6 counts non sono "negligible".

Ora:
```latex
The difference of \SI{0.03}{\degree} from the present incidence is negligible: according to
```
Proposta:
```latex
The difference of \SI{0.03}{\degree} from the present incidence is small: according to
```

### E4 · `03_risultati_discussione.tex`, riga 66

Collega lo 0.3 della 1.2 allo 0.37 usato nel capitolo 5.

Ora:
```latex
which gives $St \approx 0.3$ for the bump.
```
Proposta:
```latex
which gives $St \approx 0.3$ for the bump, the value quoted in Section~\ref{sec:intro_buffet}.
```

## F. Grafie da uniformare (sostituzioni in tutto il file)

| Sigla | File | Da | A | Volte |
|---|---|---|---|---|
| F1 | `02_metodologia_setup.tex` | freestream | free-stream | 13 |
| F2 | `02_turbulence.tex` | airfoil | aerofoil | 2 |
| F3 | `02_metodologia_setup.tex` | DPW-4 | DPW-IV | 1 |
| F3 | `02_metodologia_setup.tex` | DPW-5 | DPW-V | 2 |
| F3 | `02_metodologia_setup.tex` | DPW-6 | DPW-VI | 5 |
| F4 | `02_metodologia_setup.tex` | wing/body/horizontal tail | wing--body--tail | 1 |

## G. Da decidere insieme (nessuna sostituzione pronta)

1. **Sezione "Summary and implications for the unsteady analysis"** (RANS, riga 721): contiene solo un TODO e nel PDF compare come titolo vuoto (3.10). Va scritta dopo i numeri definitivi di STREAmS; se consegni prima il capitolo al relatore, conviene commentare il titolo.
2. **Numeri di STREAmS nella 3.9:** sono ancora quelli provvisori del run di settembre.
3. **Simbolo η:** nel capitolo 2 è la scala di Kolmogorov, negli altri è la coordinata lungo l'apertura. Proposta: $\eta_K$ nel capitolo 2 (quattro righe: 54, 59, 122, 124).
4. **Nome del modello:** "SST $k$--$\omega$" nel capitolo RANS (19 volte), "$k$--$\omega$ SST" nei capitoli 1 e 2 (una volta ciascuno, compreso il titolo della 2.5.4).
5. **Accordo di Tamaki e Kawai:** la 1.2 dice che velocità e spettri sono in "reasonable agreement" con le misure (è il giudizio degli autori); la 5.2.3 è più severa sul caso B (velocità 0.17–0.36 contro 0.35, gobba assente a η = 0.60). Non è un errore, ma all'esame potrebbero chiederlo. Se vuoi, nella 1.2 si scrive "According to the authors".
6. **"Within one standard deviation" per l'incidenza** (RANS, riga 425 e confronto con STREAmS): la σ di 0.24° sulle griglie fini è gonfiata da una sola soluzione; sulle medie è 0.084°. Il nostro 2.38° va bene con entrambe, il 2.23° di STREAmS solo con la prima. Da rivedere con i numeri definitivi.
7. **Frasi lunghe del capitolo RANS:** con C e D quelle oltre 45 parole scendono da 53 a 43 (media da 30.6 a 29.3 parole; capitolo 2: 23, sezione 5.2: 22). Per portarlo al livello degli altri serve un passaggio dedicato, sezione per sezione.
8. **Numeri dei capitoli scritti a mano nella 1.3** (riga 47): seguono la struttura definitiva (RANS 4, WMLES 5), ma oggi nel PDF i due capitoli sono il 3 e il 4, perché manca il capitolo su STREAmS. Quando lo inserisci, conviene mettere i `\ref` (le label `ch:turbulence`, `ch:rans_validation` e `ch:wmles` ci sono già).
9. Conclusioni, abstract e titolo in italiano del file principale sono ancora segnaposto (già noto).

## Ripetizioni che lascerei

- "Small amplitude" e disturbi che viaggiano verso la punta: compaiono nella 1.2, nella 5.2.1 e nella 5.2.2. La 5.2.1 li anticipa in una frase, come avevi chiesto; la 5.2.2 aggiunge i numeri.
- Koike e Tamaki presentati nella 1.2 e poi nella 5.2: l'introduzione dice perché si usano, la 5.2 descrive prove e griglie. Le frasi in comune sono poche.
