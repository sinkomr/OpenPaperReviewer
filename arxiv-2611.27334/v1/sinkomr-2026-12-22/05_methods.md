# Phase 5: Methods

## Topic 1: Neutron diffraction

**What the paper does.** TOF Laue single-crystal data 5-300 K on a 150 mg crystal; structure and k = 0 magnetic refinement (Sec. II, III.B; Tables I, II).

**What standard practice requires.** Fit statistics for each candidate model and uncertainties on refined values.

**Assessment.** Sound for k = 0 and easy-axis ferromagnetism. Gap: no model comparison, no uncertainty, in-plane components fixed to zero by symmetry, ordered/disordered test only in the SI.

**Claims affected.** A-01, A-04, B-08, B-09, B-10.

**What would close it.** A table of Rmag per model, standard errors, refined occupancies.

## Topic 2: Magnetometry

**What the paper does.** M(B) at 2 and 15 K and χ(T), both axes (Figs. 1a, 4b, 4d).

**What standard practice requires.** Demagnetization treatment, hysteresis for first-order claims, reported background terms [C-006].

**Assessment.** Sound for the anisotropy and saturation. Gap: χ0 unreported; no hysteresis shown at 7.9 T; a kink in the NdAlSi hard-axis curve.

**Claims affected.** B-03, B-04, B-05, C-02.

**What would close it.** Full parameter list and up/down sweeps.

## Topic 3: Specific heat

**What the paper does.** Relaxation method; LaGaSi subtraction (Fig. 4a, c).

**What standard practice requires.** A mass-scaled lattice reference with an uncertainty.

**Assessment.** Sound at low temperature. Gap: NdGaSi falls below LaGaSi above about 90 K.

**Claims affected.** C-03, C-06.

**What would close it.** Rescaled reference and error band.

## Topic 4: CEF fitting

**What the paper does.** D2d Hamiltonian, B6 = 0, joint fit of χ (two axes) and Cm with molecular field (Sec. IV.A).

**What standard practice requires.** Check against unfitted observables; excitation spectroscopy where the scheme carries the conclusion [C-005].

**Assessment.** Gap, and it affects the central result. Recalculation from Table IV: levels and eigenvectors reproduce; 2 K moment along c is 2.50 µB (data 2.9, neutrons 3.03); mean-field TC is 3.5 K (observed 11 K); Fig. 4b curves need unreported offsets of +1.7e-3 and −0.5e-3 emu/mol; Fig. 4d easy-axis curve is not reproduced and misses the data; 2 K hard-axis curve has no step. The calculation uses exact diagonalization in the J = 9/2 multiplet with self-consistent molecular field, H = H_CEF − gJ µB J·(B + λM).

**Claims affected.** C-01, C-02, C-05, C-09, C-10, C-11, C-12, D-04.

**What would close it.** INS excitations, B6 terms free, moment and TC as constraints, released code.

## Topic 5: XAS and EXAFS

**What the paper does.** Room-temperature transmission XAS; FEFF6 fits in R space, k = 2-10 Å⁻¹ (Sec. II, III.C).

**What standard practice requires.** Stated fit range, parameter count against independent points, split shells where two species share a site (unverified judgement, P-10).

**Assessment.** Sound for valence. Gap: distance differences claimed below the resolution of about 0.2 Å.

**Claims affected.** A-06, A-07.

**What would close it.** Split-shell refit with statistics, low-temperature data.

## Topic 6: Treatment of disorder

**What the paper does.** Replaces the random Ga/Si cage with its D2d average in the CEF analysis and mechanism.

**What standard practice requires.** A distribution of CEF parameters when ligand sites are mixed [C-008].

**Assessment.** Gap. Local m = ±2 terms are allowed on individual ions. Scaling NdAlSi's m = ±2 values into the NdGaSi Hamiltonian changes the ground-state |±7/2⟩ weight from 97 % to 95 % (half) or 63 % (full). The true local size is unknown.

**Claims affected.** A-02, C-01, D-02, D-04, D-06.

**What would close it.** Point-charge or DFT sampling of local configurations, or INS line widths.

## Topic 7: Consistency between techniques

**What the paper does.** Compares magnetization, neutron moment and CEF moment.

**Assessment.** Magnetization and neutrons agree (2.9 and 3.03 µB). The CEF result does not agree with either.

**Claims affected.** B-02, B-09, C-01, C-10, C-11.

**What would close it.** A CEF solution reproducing both.

## Topic 8: Availability

**Assessment.** Gap: no data or code statement; the SI is not attached.

**Claims affected.** A-04, C-08.

**What would close it.** Deposit data, code and SI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 8 |
| P-2 | Uncertainties stated and propagated | departs | B-09, C-07; Topic 4 |
| P-3 | Alternatives tested by measurement | departs | D-02, D-05 |
| P-4 | Processing described and robust | departs | C-02, C-03 |
| P-5 | Conclusions matched, two lines | departs | B-01 complies; D-04 to D-06 |
| P-6 | Values beyond model limit explained | departs | C-10, C-11 |
| P-7 | Values consistent and recomputable | departs | C-02 |
| P-8 | Figures match text | departs | B-03; Fig. 3b axis label |
| P-9 | Number of samples shown | not enough detail to tell | C-08 |
| P-10 | EXAFS parameters and resolution | departs | A-06 |
| P-11 | CEF reproduces unfitted observables | departs | C-01, C-05 |
| P-12 | CEF parameter distribution | departs | A-02; Topic 6 |
| P-13 | Model comparison shown | departs | A-04, B-08 |

## Effect on verdicts

No verdict changed.
