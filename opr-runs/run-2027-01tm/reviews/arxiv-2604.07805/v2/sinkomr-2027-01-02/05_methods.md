# Phase 5: Methods deep-dive

## Topic 1: ARPES identification of flat and saddle features

**What the paper does.** EDC peak positions for cut 2 (Fig. 2f) and fitted EDCs for five cuts around L and W (Fig. 3).

**What standard practice requires.** Stated resolution and k_z, and an account of k⊥ uncertainty and background [C-012].

**Assessment.** Sound: the EDCs and fits of Fig. 3 are shown, not only images, and the trends are smooth across many spectra. Gap: no resolution, no photon energies for Fig. 3, no fit errors; no near-E_F EDCs for cut 2.

**Claims affected.** C-04, C-06, D-01, D-02, D-03.

**What would close it.** EDCs with fitted positions and errors, resolution, and hν for every cut.

## Topic 2: Data processing

**What the paper does.** Colour maps in Fig. 2f and Fig. 3; integrated EDCs (Fig. 2h, 3h).

**What standard practice requires.** Each step stated; raw data beside processed ones.

**Assessment.** Gap: the processing of Fig. 2f is not stated; no Fermi-function division near E_F; the markers of Fig. 2f and 2g do not match (row near 0.07 eV).

**Claims affected.** C-06, C-07.

**What would close it.** The raw image and EDC stack for cut 2 and the fitting recipe.

## Topic 3: Controls and alternative explanations

**What the paper does.** Compares with DFT; attributes one flat feature (1.0 eV) to integrated intensity.

**What standard practice requires.** A comparison cut where the feature should be absent.

**Assessment.** Gap: no off-cut comparison shows that level features belong to U-K or L-W rather than to the momentum-integrated background.

**Claims affected.** C-04, D-05, D-06.

**What would close it.** The same analysis on a cut where DFT predicts strong dispersion.

## Topic 4: Band calculations and critical points

**What the paper does.** DFT and an s-orbital TB model; SPs marked along paths.

**What standard practice requires.** Zero gradient and mixed curvature for a saddle point; momentum-resolved DOS for attributing peaks; [C-001].

**Assessment.** Sound: the L and W points are correctly placed and symmetry-protected. Gap: U and K are not stationary; the DOS is not decomposed over k; Fig. 3 overlays differ from Fig. 1e by about 0.2 eV without explanation; DFT settings are only in the missing SM.

**Claims affected.** A-02, A-04, B-02, B-04, B-05, D-07, E-01.

**What would close it.** Gradients and Hessians at each marked point; partial DOS over momentum regions.

## Topic 5: Topological analysis

**What the paper does.** Parity table and running parity products (Table I).

**What standard practice requires.** Invariants for gapped fillings or isolated band groups [C-011].

**Assessment.** Sound: the parities are listed in full and the arithmetic of the running product and the indices is correct (recomputed). Gap: invariants are read as properties of single bands and flat segments, across fourfold contacts.

**Claims affected.** B-08, B-09, B-11.

**What would close it.** Invariants per isolated group, with the direct gap shown.

## Topic 6: Samples and availability

**What the paper does.** Names CsBi2 and Tc ~ 4 K; cites SM §1.

**What standard practice requires.** Sample characterization, number of cleaves, data availability.

**Assessment.** Gap: no data or code statement; no crystal count or cleavage conditions in the material supplied.

**Claims affected.** none directly.

**What would close it.** The supplemental material and a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis described to repeat | not enough detail to tell | Topic 2 |
| P-3 | Uncertainties on positions | departs | D-01; Topic 1 |
| P-4 | Energy and k_z calibration | not enough detail to tell | Topic 1 |
| P-5 | Absence control for features | departs | Topic 3 |
| P-6 | Ordinary alternatives tested | departs | C-04; Topic 3 |
| P-7 | Unadjusted comparison with theory | not enough detail to tell | D-07 |
| P-8 | Processing steps described | departs | Topic 2 |
| P-9 | Features in raw data | not enough detail to tell | C-06; Topic 2 |
| P-10 | Evidence matches claim size | departs | B-09, E-02 |
| P-11 | Independent lines of evidence | departs | E-01 |
| P-12 | Conclusions match results | departs | B-09, E-02, E-03 |
| P-13 | Behaviour beyond established limits | departs | A-04, B-05 |
| P-14 | Same values across figures | departs | D-07 |
| P-15 | Z2 indices recomputable | complies | B-08; Topic 5 |
| P-16 | Figures show what text says | departs | C-06, C-07, C-09 |
| P-17 | Separate panels, separate data | complies (by eye; Fig. 3 panels differ) | Fig. 3 |
| P-18 | Crystal and cleave count | departs | Topic 6 |
| P-19 | Effect size against uncertainty | departs | D-03 |
| P-20 | Choice of cuts disclosed | not enough detail to tell | Topic 1 |
| P-21 | Scatter consistent with noise | not enough detail to tell | Fig. 3 circles lie on smooth curves; no errors given |
| P-22 | k_z selectivity established | not enough detail to tell | C-03; Topic 1 |
| P-23 | Dispersion against line width | departs | D-02, D-03 |
| P-24 | Gradient and curvature of SPs | departs | A-02, B-04 |
| P-25 | Z2 only for gapped sets | departs | B-08, B-09 |
| P-26 | DOS attribution resolved in k | departs | B-02, E-01 |

## Effect on verdicts

No verdict changed.
