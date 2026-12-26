# Methods deep-dive

## Topic 1: Titration of chemical storage

**What the paper does.** About 20 mg hydrolysed and titrated; blank from pure β″ subtracted (p. 10).

**What standard practice requires.** Residual metal removed and verified; blank reported; replicates [C-001].

**Assessment.** Sound: the method is simple and element-specific, and blank subtraction is done. Gap: blank value, replicate number and error definition are missing, and the authors report metal left on a sodiated pellet (Fig. S4-3). Hydrolysis counts metal, intercalated and interfacial Na alike.

**Claims affected.** A-04, A-06, B-01, B-02, F-02.

**What would close it.** Blank and replicate table; metal-free check (NMR or XRD) on the titrated pieces.

## Topic 2: Coulometry, GITT and capacity

**What the paper does.** GITT accumulation to 0 V; per graphite mass (Fig. 2).

**What standard practice requires.** Reversible capacity, efficiency and a voltage cut-off [C-002].

**Assessment.** Gap: insertion only, mostly at 0 V, no extraction, masses and pulse schedule unstated. The 25 °C cell and electrolyte are not described at all.

**Claims affected.** C-01, C-02, C-03, D-07, G-03.

**What would close it.** Reversible curves with cut-off, mass and cell recipe.

## Topic 3: Thermodynamic fitting

**What the paper does.** Exponent from a few high-voltage points; γ from a linear part of F(Q) with n = 2.

**Assessment.** Sound: the form of F(E,Q) is stated and the γ slopes reproduce. Gap: windows are chosen by eye, cover a few per cent of the charge, exponent varies with rate and temperature, no uncertainty, and Table S2-1 is internally inconsistent.

**Claims affected.** D-01 to D-06.

**What would close it.** Stated windows, free-exponent fits, uncertainties, independent interface area.

## Topic 4: Diffusion coefficients

**What the paper does.** Exponential tail of the voltage relaxation.

**Assessment.** Sound: the long-time tail is a reasonable choice and the three example values imply a common length near 3 mm. Gap: L, formula, timing and windows unstated; no thickness scaling; comparison mixes chemical and self-diffusion [C-003].

**Claims affected.** E-01 to E-04, G-05.

**What would close it.** τ against L², composite conductivity at 25 °C.

## Topic 5: Controls

**What the paper does.** Pure HOPG, graphite powder and β″ as constituent references.

**Assessment.** Gap: no graphite given the same milling and SPS; figure and table disagree on the graphite value; no blocking control for permeation.

**Claims affected.** A-06, B-01, E-06, F-01.

**What would close it.** Processed-graphite control and a β″-free and graphite-free permeation pellet.

## Topic 6: Structural characterisation

**What the paper does.** SEM, TEM, XRD, Raman.

**Assessment.** Sound: XRD shows the two phases survive sintering. Gap: the graphite (002) change on sodiation is noted in a caption but not interpreted; no thickness, area or porosity statistics; no probe of Na location.

**Claims affected.** A-01, A-02, A-07, E-07, F-01.

**What would close it.** Operando XRD, EELS or 23Na NMR; BET or image statistics.

## Topic 7: Data availability

**What the paper does.** No data or code statement.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit of GITT time series and titration results.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | samples and values agree | departs | A-06, C-02, D-05 |
| P-3 | derived numbers recompute | departs | D-03, D-04 |
| P-4 | figures match text | departs | A-03, B-03, B-05 |
| P-5 | matched control | departs | B-01, Topic 5 |
| P-6 | alternatives tested | departs | F-01 |
| P-7 | processing described | departs | Topic 4 |
| P-8 | independent methods | departs | F-03 |
| P-9 | physical limits | departs | D-04, E-03 |
| P-10 | replicates and error bars | not enough detail to tell | B-01 |
| P-11 | uncertainties | departs | Topic 3 |
| P-12 | reversible capacity | departs | C-01, C-03 |
| P-13 | 0 V charge separated | departs | C-01, D-07 |
| P-14 | residual Na excluded | departs | B-01, Topic 1 |
| P-15 | exponent range and rate | departs | D-01, D-02 |
| P-16 | like-for-like D | departs | E-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are in `07_verification.md`.
