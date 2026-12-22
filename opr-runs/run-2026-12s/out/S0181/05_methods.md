# Phase 5: Methods deep-dive

## Topic 1: BLS phonon spectroscopy

**What the paper does.** Backscattering at 532 nm, p-p, 30 min per spectrum, Lorentzian fits, q from incidence angle (Sec. 2.2.4; Figs. 7-9).

**What standard practice requires.** Comparison of samples at equal q; q uncertainty including the collection aperture; spectra labelled with their actual angle.

**Assessment.** Sound for identifying branches and their ordering. Gaps: between-sample percentages with no stated q; S3 measured at different q from S1 and S2; Fig. 7c does not match its stated q; δq and range inconsistent with geometry.

**Claims affected.** D-02, D-03, D-04, D-05, D-11.

**What would close it.** A table of q and f for every point with uncertainties.

## Topic 2: Spin-wave measurements (BLS and VNA-FMR)

**What the paper does.** Field dependence at q≈0 by BLS and FMR, Kittel and exchange-Kittel fits (Figs. 3, 5, 6; Table 2); group velocities in Table 3.

**What standard practice requires.** For a group velocity, ω(k) at a stated field with a dispersion model, as done for this alloy in [C-001].

**Assessment.** The uniform-mode analysis is sound and the two techniques agree on Meff and γ. Gaps: no ω(k) or method behind Table 3; Fig. 5 field labels conflict with Fig. 6a; Aex has no uncertainty and apparently uses the nominal thickness; PSSW in FMR not visible.

**Claims affected.** C-02, C-06, C-08, E-01, E-02, E-03, E-04.

**What would close it.** DE ω(k) data and fit per sample; corrected field labels.

## Topic 3: FEM and its inputs

**What the paper does.** COMSOL eigenfrequencies with literature or calculated elastic constants and a mixed-element density (Sec. 2.3, Table 1).

**What standard practice requires.** Inputs measured on the films or bracketed, with a sensitivity study; XRR-type densities for this alloy are 8.3-8.7 g/cm³ [C-001, C-002, C-003].

**Assessment.** Mesh and substrate convergence were checked (stated). Gaps: density about 12% below the X-ray value; elastic constants for a different ordering state; bulk α-W used although the buffer is reported as mixed α and β; no sensitivity study; no residual metric.

**Claims affected.** D-06, D-09, D-10.

**What would close it.** Rerun with measured densities and thicknesses and vary each input.

## Topic 4: Samples and structural characterization

**What the paper does.** One film per configuration; EDX, GIXRD, XRR, SQUID (Secs. 2.1, 3.1, 3.2).

**What standard practice requires.** Show the diffraction and reflectivity data behind structural statements.

**Assessment.** Growth conditions are well documented. Gaps: no XRD or XRR data shown; S2 thickness unknown; no repeat films, so sample-to-sample variation is unknown.

**Claims affected.** A-02 to A-06, B-01.

**What would close it.** Show the data; grow replicate films.

## Topic 5: Consistency and availability

**What the paper does.** States all data are in the article (Sec. 7).

**What standard practice requires.** Derived numbers that follow from tabulated values and data that can be checked.

**Assessment.** Gap: lex values do not follow from the formula; Figs. 5/6 and 7/8 disagree; raw data absent.

**Claims affected.** C-09, C-02, D-02, E-07.

**What would close it.** Deposit data and correct the numbers.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | E-07 |
| P-2 | Analysis repeatable | departs | E-02; Topic 2 |
| P-3 | Uncertainties stated | departs | C-08, D-03 |
| P-4 | Uncertainty carried through | departs | C-08, D-09 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Reference sample | complies | S1 as buffer-free reference |
| P-7 | Alternatives tested | departs | E-03 |
| P-8 | Raw data and robustness | complies | spectra shown; D-01 |
| P-9 | Independent methods | departs | C-04 complies; E-02 does not |
| P-10 | Conclusions match results | departs | E-05 |
| P-11 | Same values everywhere | departs | C-02, D-02 |
| P-12 | Numbers recomputable | departs | C-09, D-03, D-09 |
| P-13 | Figures show what text says | departs | C-02, C-06, D-02, D-05 |
| P-14 | Replication and scatter | departs | B-01; Topic 4 |
| P-15 | Group velocity from dispersion | departs | E-02 |
| P-16 | Comparison at same q and field | departs | D-02, D-03, D-05 |
| P-17 | FEM inputs appropriate | departs | D-09 |

## Effect on verdicts

No verdict changed.
