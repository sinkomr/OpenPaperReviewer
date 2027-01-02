# Phase 5: Methods

## Topic 1: Sample design and controls

**What the paper does.** Compares an as-grown, air-exposed Nb film with a film given Pt and a 750 °C, 2 h anneal (Methods p. 12). Three samples per condition are stated for transport.

**What standard practice requires.** A control differing in one thing: an oxidized film annealed without Pt, because vacuum heating alone reduces Nb oxide [C-001], and re-exposure to air before measurement.

**Assessment.** Gap. The effect of Pt cannot be separated from that of the anneal, and passivation has no time or exposure axis. The thickness statistics (N = 10 positions) and the three-sample transport statement are sound as far as they go.

**Claims affected.** F-02, F-03, F-07, F-09.

**What would close it.** Pt-free annealed control; XPS against days in air.

## Topic 2: VEXPS analysis

**What the paper does.** Fits 11 photon energies globally with shared line shapes and shifts; reports 1σ covariance errors (SI C).

**What standard practice requires.** Intrinsic parameters shared or justified across samples; depth assignments checked against energy dependence [C-009]; an absolute or layer-model quantification when an amount is claimed to fall.

**Assessment.** Sound in design: the global fit, full tables and all spectra shown are a strength. Gap: intrinsic widths and spin–orbit splitting differ between the two fits, two shifts were evidently carried over without saying so, only relative fractions are given, and O 1s and Pt 4f are not shown.

**Claims affected.** C-01, C-06, C-09, F-01.

**What would close it.** Constraint list, sensitivity tests, areal densities of oxidized Nb.

## Topic 3: EXAFS model selection

**What the paper does.** Compares fcc Pt and three ordered Nb–Pt models at the Pt L3 edge (SI E).

**What standard practice requires.** Free parameters within the Nyquist count 2ΔkΔR/π [C-011], stated windows and constraints, and tests of mixtures or disorder.

**Assessment.** Sound for excluding fcc Pt. Gap for choosing NbPt3 "conclusively": the stated windows give about 18 (20 with +2) independent points, not 29.52; NbPt3 and NbPt2 share S0² = 0.70 and ΔE0 = 8.00 exactly, and whether these were fixed is not said; no mixture or disordered model.

**Claims affected.** E-05, E-06, E-07.

**What would close it.** Windows, constraints and fitted N for each model; mixture fits.

## Topic 4: Oxygen budget against transport

**What the paper does.** Says oxygen diffuses into Nb (pp. 4, 12, Fig. 6) and that Tc and RRR are unchanged.

**What standard practice requires.** A mass balance. Interstitial O lowers Tc by about 0.9 K per at.% [C-003]; the oxide holds about 2.3 at.% of the film; diffusion at 750 °C crosses the film in well under a second [C-004]; the solubility is of order 1 at.% at 600 °C [C-005].

**Assessment.** Gap. Unchanged Tc leaves at most about 0.1 at.% dissolved. Inputs: oxide taken as Nb2O5 at 4.6 g/cm³ (a lower oxide would hold less O: NbO at 2.6 nm and 7.3 g/cm³ holds about 1.7 at.%, still far above the limit); diffusivity extrapolated from lower temperatures, where even a factor of 1000 error leaves the film equilibrated.

**Claims affected.** F-07, F-08.

**What would close it.** NRA or SIMS oxygen budget.

## Topic 5: Diffraction and microscopy

**What the paper does.** HRTEM, STEM-EDX, θ–2θ and grazing XRD.

**What standard practice requires.** Correct reference patterns; quantification limits for EDX oxygen.

**Assessment.** Sound for epitaxy and the unchanged bulk. Gap: the "Nb (mp-75)" pattern is fcc, not bcc; EDX has a 15–20 at.% O background; GIXRD angle given as 0.5° and 1°.

**Claims affected.** A-02, B-03, E-02.

**What would close it.** bcc reference, bare-film GIXRD, O K EELS.

## Topic 6: DFT

**What the paper does.** Static PBE relaxations of hand-built slabs; 13 random O distributions; random bcc substitution for alloying.

**What standard practice requires.** Kinetic pathways for claims about evolution; common reference states for compared energies.

**Assessment.** Sound for what it computes (energy trends, charges). Gap for evolution and decomposition claims.

**Claims affected.** D-01, D-04, D-05, D-06, F-12.

**What would close it.** Barrier calculations; explicit energy decomposition.

## Topic 7: Availability

**What the paper does.** Data "available on reasonable request"; no code, structures or fit project files.

**What standard practice requires.** Deposited spectra, fit scripts and relaxed structures.

**Assessment.** Gap. Fit tables are given in full, which helps.

**Claims affected.** none.

**What would close it.** A repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 3 |
| P-3 | Uncertainties stated | complies | A-03, A-05, E-06 |
| P-4 | Uncertainties propagated | departs | E-06, C-01 |
| P-5 | Calibration described | complies | Methods p. 13; E-03 |
| P-6 | Null comparison | departs | Topic 1 |
| P-7 | Alternatives tested | departs | Topics 1, 4 |
| P-8 | Processing described | not enough detail to tell | Topic 2 |
| P-9 | Raw data shown | departs | B-02, F-11 |
| P-10 | Robust to processing | not enough detail to tell | Topic 2 |
| P-11 | Evidence proportionate | departs | F-01, F-02 |
| P-12 | Independent lines | complies | alloying: XPS, EXAFS, STEM (E-04) |
| P-13 | Conclusions matched | departs | F-02, F-03 |
| P-14 | Established limits | departs | Topic 4 |
| P-15 | Consistent values | departs | C-03 |
| P-16 | Numbers recomputable | departs | Topic 3 |
| P-17 | Figures match text | departs | E-02; 00_extraction Q-11 |
| P-18 | Separate data separate | complies | no repeated panel seen |
| P-19 | Sample numbers stated | departs | stated for transport only |
| P-20 | Effect sizes | complies | B-05 |
| P-21 | Choices disclosed | not enough detail to tell | Topics 2, 3 |
| P-22 | Scatter plausible | complies | C-07, C-09 |
| P-23 | Passivation measured with control | departs | Topic 1 |
| P-24 | Fit constraints consistent | departs | Topic 2 |
| P-25 | Parameters below Nyquist | complies | 14 and 17 free against about 18, with little margin; Topic 3 |
| P-26 | Mixtures tested | departs | Topic 3 |
| P-27 | Oxygen budget | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
