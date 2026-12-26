# Methods

## Topic 1: Junction-resistance series as a depth selector

**What the paper does.** Stabilizes at 5 mV and varies the current (Figs. 2a, S4), from 200 MΩ to 0.005 MΩ; controls on a 50-layer Pb film (Fig. S1) and a 0.30 T series (Fig. S6c).

**What standard practice requires.** Proof of the tunneling regime, or explicit treatment of contact near the conductance quantum [C-005]; a control over the same range; a measurement of the normal-state background against junction resistance [C-006].

**Assessment.** Gap. Sound parts: the Pb series shows no change over 0.1-50 MΩ; S6(c) shows SrSn3 spectra independent of R_N at 0.30 T over 0.1-50 MΩ. Fig. 3 shows that at 0.30-0.70 T the 0.01 MΩ spectra differ from the 50 MΩ ones (D-07). Missing: nothing controls 0.005-0.1 MΩ, where G exceeds 2e^2/h below 12.9 kΩ; no I(z), reversibility or normal-state series; the depth-selection mechanism is stated, not modelled. From vacuum tunneling, z changes by ln(R1/R2)/(2κ): about 1.4 Å from 200 to 10 MΩ and about 4.8 Å from 200 MΩ to 5 kΩ (κ = 1.1 Å^-1 assumed; a 4 eV barrier gives 1.0 Å^-1).

**Claims affected.** C-03, C-04, C-05, C-10, C-11, D-07, E-02, E-03.

**What would close it.** I(z) from 200 MΩ to the lowest value with return spectra; Pb or Ag series over the full range; SrSn3 spectra above the critical field against R_N.

## Topic 2: Gap extraction

**What the paper does.** Dynes fits (Figs. 1c, 1e; value for the top spectrum of Fig. 2a) and half the peak separation Δpp (Fig. 2).

**What standard practice requires.** Fits shown with Γ, temperature and uncertainty (JCGM 100:2008 [C-013], core card).

**Assessment.** Gap. Δpp exceeds the Dynes value (1.1 against 0.68 meV; 1.87 against 1.4 meV), so Δpp trends combine gap and broadening. The paper states that Δpp is used to compare samples without fitting; broadening can differ between films and junctions. No Γ is reported.

**Claims affected.** C-02, C-07, C-08, C-09.

**What would close it.** A table of Δ, Γ and temperature from fits at both limits for every film.

## Topic 3: Internal consistency of the gap numbers

**What the paper does.** Quotes 78 nm gaps in Figs. 2(b), 2(c), 2(d) and the text.

**What standard practice requires.** One value per quantity, or an explanation.

**Assessment.** Gap. Δs^pp: 0.92 meV (Fig. 2c), 1.10 (2d), 1.12 (2b). Δb^pp: 1.77 (2c), 1.90 (2d), 1.86 (2b), 1.87 (text). The histograms may use other data or another estimator; this is not said. The quoted 31 % decrease does not follow from Fig. 2(d) (24 %).

**Claims affected.** C-07, C-09.

**What would close it.** State the data and estimator behind each panel.

## Topic 4: Field dependence and critical fields

**What the paper does.** Inter-vortex spectra against field (Figs. 3b,c, S5, S6); linear ZBC extrapolation.

**What standard practice requires.** The extracted quantity plotted with the fit and its range, and a stated criterion.

**Assessment.** Gap for the numbers, sound for the ordering: the two features clearly respond on different field scales. ZBC(B) is not plotted and is sublinear; fits to readings give 0.62-0.77 T.

**Claims affected.** D-02, D-03, D-05, D-06, D-07.

**What would close it.** ZBC(B) and peak-energy(B) plots per film and R_N.

## Topic 5: Vortex-core spectroscopy

**What the paper does.** Core spectra by thickness and R_N, line cuts, Gaussian fits (Figs. 4, S7, S8).

**What standard practice requires.** Field, position and film stated; comparison with coherence length and mean free path [C-008].

**Assessment.** Gap. Sound: vortex counts agree with the flux; line cuts at both limits are shown. Missing: field for Figs. 4, S7, S8; film for Figs. 4(b,c); mean free path; the S8 range (±7.5 nm) is short of the coherence length (about 20 nm from 0.82 T), and its 0.3 meV width is narrower than the peak in Fig. 4.

**Claims affected.** E-02, E-03, E-04, E-05.

**What would close it.** State the conditions; show the fits; extend the range.

## Topic 6: Samples and replication

**What the paper does.** Films of six thicknesses; grid spectra over 40 nm (Fig. S3).

**What standard practice requires.** Numbers of films, tips and vortices, and how thickness was measured.

**Assessment.** Gap. Spatial uniformity is well shown at five R_N. Film, tip and vortex numbers and the thickness measurement are not stated; large-gap values exist for four films.

**Claims affected.** C-06, C-08, D-05.

**What would close it.** A sample table.

## Topic 7: Availability

**What the paper does.** Data on request; no code statement.

**What standard practice requires.** Deposited data for the main results (core card).

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit spectra and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties and basis | departs | Topics 2, 4; C-02 |
| P-3 | propagation into derived values | departs | C-09 |
| P-4 | instrument calibrations described | departs | A-03; Topic 6 |
| P-5 | control over same range | departs | C-05; Topic 1 |
| P-6 | alternatives tested by measurement | departs | C-03, E-03 |
| P-7 | processing and fits described | departs | B-01, E-05 |
| P-8 | features robust to processing | departs | D-02 |
| P-9 | evidence matches tier | departs | C-03, C-04, E-03 |
| P-10 | second independent measurement | not enough detail to tell | D-06 |
| P-11 | abstract no stronger than results | departs | D-04, F-01 |
| P-12 | same samples and values | departs | Topic 3; C-06 |
| P-13 | derived numbers recomputable | departs | C-09, A-06 |
| P-14 | figures show what text says | departs | C-10, E-05 |
| P-15 | separate panels separate data | complies | visual check of Figs. 1-4, S1-S8 at 300-350 dpi found no repeated traces presented as independent; not a pixel-level test |
| P-16 | numbers of repeats | departs | Topic 6 |
| P-17 | selection of representative spectra | departs | Topic 6 |
| P-18 | scatter fits measurement | not enough detail to tell | E-05 |
| P-19 | tunneling regime shown | departs | Topic 1 |
| P-20 | normal-state R_N series | departs | Topic 1 |
| P-21 | two-component fit and T dependence | departs | C-03, C-04 |
| P-22 | vortex conditions and length scales | departs | Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 added D-07 and changed A-01 (see the verification log).
