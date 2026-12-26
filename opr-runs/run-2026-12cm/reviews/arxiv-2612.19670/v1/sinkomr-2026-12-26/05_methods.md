# Phase 5: Methods deep-dive

## Topic 1: TDTR identifiability and fit inputs

**What the paper does.** Al/Si/diamond stack; fits G(Al/Si) and G(Si/diamond) with all else fixed; pump at 2.8 MHz; three spots per state (pp. 9, 15–16).

**What standard practice requires.** Sensitivities to every fitted and fixed parameter, a list of inputs with uncertainties, and a check that the unknown can be separated from them [C-002].

**Assessment.** Gap. Fig. 3a shows that a ±10 % change in G shifts −Vin/Vout almost uniformly in delay, by about 3 % (as-bonded) and 1.4 % (annealed). A 25 % error in G in the annealed case therefore corresponds to a ratio error of only about 3.5 %, which errors in d(Si), κ(Si) or G(Al/Si) could produce. None of those values is printed.

**Claims affected.** C-01, C-03, and the precision of C-02.

**What would close it.** Input table; all sensitivity curves; joint confidence map; a second modulation frequency or a second Si thickness on the same bond.

## Topic 2: Uncertainty and replication

**What the paper does.** Quadrature of systematic (15 %, 25 %) and measurement (5.5 %, 9.3 %) terms; three spots per state; one specimen per state as far as described.

**What standard practice requires.** Itemized budget; independent bonds as the unit of replication (unverified judgement); input-by-input uncertainty propagation [C-002].

**Assessment.** Gap. Totals are stated, which is good practice; components are not. Three spots measure uniformity of one specimen, not process reproducibility. Thickness statistics are in missing Figs. S2, S3.

**Claims affected.** C-02, C-05, F-01, F-02.

**What would close it.** Itemized budget and a repeat bond.

## Topic 3: Vibrational EELS processing

**What the paper does.** Power-law background, Lucy–Richardson deconvolution, BM3D denoising, interface alignment, then a two-reference (bulk Si, bulk diamond) fit and residual analysis (pp. 10, 15).

**What standard practice requires.** Unverified judgement: stated energy resolution, raw spectra, and a residual that vanishes in bulk.

**Assessment.** Gap. Fig. 4f has structure near 60–70 meV extending into bulk Si, and β2 and α2 flank a negative lobe at the Si peak. The sound part: the ~5 meV softening in amorphous Si is large and visible in the spectra series (Fig. 4c).

**Claims affected.** D-06, D-07, D-08, D-11, E-03.

**What would close it.** Fit with free shift and width of the Si reference; bulk null; raw spectra; second area.

## Topic 4: Imaging and chemistry

**What the paper does.** HRTEM, HAADF/ABF, Si and C maps with a stated 10 % threshold, plasmon MLLS fitting.

**What standard practice requires.** Unverified judgement: thickness with spread; edge fine structure against standards for a phase assignment.

**Assessment.** Sound for the thickness change and the mixing-zone narrowing, shown by two techniques. The paper also states that plasmon-fit widths are not true thicknesses. Gap for phase identification: core-loss spectra are only in the missing supplement. Fig. 4b,f mark an annealed amorphous region about 1.5 nm wide against 0.98 nm elsewhere.

**Claims affected.** A-04, B-03, B-04.

**What would close it.** Fig. S4 with standards; thickness statistics.

## Topic 5: Controls and separation of causes

**What the paper does.** Compares one annealed with one as-bonded state.

**What standard practice requires.** Vary one factor at a time.

**Assessment.** Gap. Annealing changes thickness, crystallinity, bonding, composition profile and possibly Si-layer properties together. The decomposition into two mechanisms rests on an estimate with assumed κ and t.

**Claims affected.** E-01 to E-05, F-08.

**What would close it.** Annealing-temperature or time series with TDTR and EELS on each; atomistic transport on the measured structures.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; no code; supplement absent from arXiv.

**What standard practice requires.** Deposited data and supplied supplement (C-AVAILABILITY).

**Assessment.** Gap: Figs. S1–S9 cannot be read.

**Claims affected.** A-03, B-03, B-05, C-03.

**What would close it.** Post the supplement; deposit TDTR traces and spectrum images.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties on headline values | departs | Topic 2; D-04 |
| P-3 | propagation into derived values | departs | E-01; C-04 |
| P-4 | fit inputs and calibration | not enough detail to tell | Topic 1 |
| P-5 | control for claimed effect | departs | Topic 5 |
| P-6 | alternatives tested | departs | Topic 5 |
| P-7 | processing described and robust | departs | Topic 3 |
| P-8 | raw spectra shown | departs | Topic 3 |
| P-9 | proportionate, independent evidence | departs | B-03, D-07, F-01 |
| P-10 | conclusions match results | departs | E-05, F-08 |
| P-11 | consistency and recomputation | departs | minor points; F-06; recomputed ratios agree |
| P-12 | figures show what text says | departs | D-10; others comply |
| P-13 | independent sample count | departs | Topic 2 |
| P-14 | G identifiable | not enough detail to tell | Topic 1 |
| P-15 | itemized budget | departs | Topic 2 |
| P-16 | residual artefact test | departs | Topic 3 |
| P-17 | resolution and processing effects | departs | Topic 3 |
| P-18 | thickness statistics | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
