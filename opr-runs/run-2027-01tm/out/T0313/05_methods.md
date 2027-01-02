# Phase 5: Methods deep-dive

## Topic 1: REXS measurement and magnetic attribution

**What the paper does.** (0,0,l) scans at the Eu M5 edge with pi incident polarisation and no analyser, at six temperatures (Fig. 3).
**What standard practice requires.** Temperature and resonance give magnetic sensitivity; moment direction needs polarisation analysis or azimuth scans [C-015].
**Assessment.** Sound for detecting the l = 1/2 order and a temperature-dependent component at l = 1; the geometry (2θ near 92 degrees) suppresses charge scattering well. Gap: no energy scan of either signal is shown, no in-plane scan of the broad component, no moment direction.
**Claims affected.** C-01, C-02, E-04, E-07.
**What would close it.** Energy profiles of both signals, rocking curves, linear polarisation analysis.

## Topic 2: Depth analysis

**What the paper does.** Three numbers (3, 84, 88 layers) from "fits"; no fit curves, model or uncertainties; the model is in a placeholder reference [29].
**What standard practice requires.** Fringe period gives coherent layer number; envelope depends on the depth profile [C-015]; coherent thickness can differ from film thickness [C-016].
**Assessment.** Gap, and central. The separation argument is a difference of about 4 layers between two counts. Fitting the fringe period to the points plotted in Fig. 4 (extracted from the PDF's vector graphics) gives Fig. 4a 0.0105 to 0.0109 r.l.u. (about 93 layers) and Fig. 4b 0.0107 to 0.0112 (about 91). This does not resolve a thinner AFM stack. It is not a scattering-model fit and does not replace one.
**Claims affected.** D-01, D-02, D-03, D-04, E-06, E-08.
**What would close it.** One model with a depth-dependent FM and AFM moment fitted to Fig. 3a and 4, with χ² against the alternatives; X-ray reflectivity.

## Topic 3: Data processing and presentation

**What the paper does.** Fig. 3a in arbitrary units on a log scale; Fig. 3b on a linear scale.
**What standard practice requires.** State normalisation and background treatment.
**Assessment.** Gap. In Fig. 3a the l = 0.5 peak (about 0.5) exceeds the l = 0.95 intensity (about 3e-4) by a factor of order 1e3; in Fig. 3b the two traces differ by a factor of about 3 (0.40 and 0.13). They must have been scaled differently or measured differently; the paper does not say. This does not change the shapes used.
**Claims affected.** C-03 (presentation only).
**What would close it.** State the scaling and subtraction applied.

## Topic 4: Sample and controls

**What the paper does.** One MBE film, nominal 50 nm; growth follows earlier work [C-008].
**What standard practice requires.** Characterise the measured film; compare with a control for any proposed extrinsic cause.
**Assessment.** Gap: carrier density of the measured film, lattice parameters, oxidation state and storage history are absent; no capped or unoxidised comparison.
**Claims affected.** E-01, E-02, B-06.
**What would close it.** XAS/XPS of Eu valence; a capped film; Hall data on the measured film.

## Topic 5: DFT and topology

**What the paper does.** GGA+U (U = 2.5 eV), 4x4x6 grid, bands along Gamma-A for four states.
**What standard practice requires.** Invariants or symmetry indicators, full-zone gap, U and functional checks, Fermi level against experiment [C-004; C-005].
**Assessment.** Four states compared under one method is useful. Gaps: no invariant, indicator, node chirality or slab; no cutoff or lattice parameters; U dependence untested although the out-of-plane class changes near this value [C-004]; GGA Fermi level conflicts with ARPES-checked work [C-005]; Fig. 2e and 2g differ more than a moment rotation would be expected to produce, compared with about 0.01 eV in EuCd2Sb2 [C-007] (a judgement, not a calculation made here).
**Claims affected.** B-02, B-03, B-04, B-06, E-06, E-08.
**What would close it.** Indicators, Weyl node search, HSE check, slab calculation.

## Topic 6: Availability

**What the paper does.** Data on request; no code; supplement placeholder.
**What standard practice requires.** Deposited data and a supplied supplement.
**Assessment.** Gap.
**Claims affected.** D-01, D-02, D-03.
**What would close it.** Deposit the scans and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 6 |
| P-2 | Uncertainties on numbers | departs | D-01 to D-03 |
| P-3 | Null comparison above T_N | complies | C-01 |
| P-4 | Alternatives tested by measurement | departs | C-02, D-04, E-01 |
| P-5 | Fits and processing shown | departs | Topics 2, 3 |
| P-6 | Evidence matches claim size | departs | E-06 |
| P-7 | Conclusions match results | departs | E-05, E-07 |
| P-8 | Consistent values | departs | 3.5 K in figures, 3.8 K in methods; Sec. I says trivial carriers, abstract says TCI (B-07) |
| P-9 | Numbers recomputable | not enough detail to tell | D-02, D-03 |
| P-10 | Figures show what text says | departs | C-03, Topic 3 |
| P-11 | Number of samples | departs | one film, not stated as a number; Topic 4 |
| P-12 | Polarisation, azimuth, energy tests | departs | Topic 1 |
| P-13 | Fringe analysis with depth profile | departs | Topic 2 |
| P-14 | Coherent against physical thickness | departs | D-03 |
| P-15 | Invariant or indicator | departs | B-02, B-04 |
| P-16 | U, functional and E_F checks | departs | B-03, B-06 |

## Effect on verdicts

No verdict changed in Phase 5.
