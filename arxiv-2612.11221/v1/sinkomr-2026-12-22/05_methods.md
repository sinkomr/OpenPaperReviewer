# Methods deep-dive

## Topic 1: Ellipsometry analysis

**What the paper does.** SE at three angles, 0.5-5 eV; Adachi critical points plus Drude and one Lorentzian; Fig. 1 shows pseudo-dielectric functions; details in a supplement not supplied.

**What standard practice requires.** A stated layer stack (substrate, film, oxide), fit against Ψ and Δ, parameter covariance. Unverified judgement; bulk reference data are in Aspnes and Studna [C-008], not opened.

**Assessment.** Gap. Using three angles and a critical-point model on matched Mn-free references is sound. But the displayed spectra mix film and substrate (kink near 1.42 eV in every sample), no fit is shown, and several parameters have uncertainties at or above their values.

**Claims affected.** B-01, B-09, B-10, B-16, B-17, D-05.

**What would close it.** Model-versus-data plots, thickness and oxide values, correlations, and layer-resolved ε2 with each component.

## Topic 2: HARPES shifts

**What the paper does.** 3300 eV, 25 K, Cu-carrier Fermi reference, Γ-X-K plane; constant-energy maps, integrated spectra, two dispersions; only annealed Mn layers and y ≤ 0.26.

**What standard practice requires.** Energy calibration per sample, total resolution, positions with uncertainties; phonon and matrix-element effects considered (Gray et al. use one-step theory [C-004]).

**Assessment.** Gap for the small shifts. Bulk-sensitive photon energy, a low temperature and Mn-free references are strengths, and the dispersions are clear. The near-E_F shifts from P are small (about 0.1 eV, the size of the photon bandwidth); no positions carry uncertainties; 0.4 eV is extrapolated.

**Claims affected.** C-01, C-02, C-05, C-06, C-07.

**What would close it.** Core-level-referenced edge fits, repeats, references at y = 0.11 and 0.26, and data for y = 0.31.

## Topic 3: Samples and annealing

**What the paper does.** 30 nm MBE layers, x = 0.07, y = 0.11-0.31, annealed 1 h at 250 C; lattice parameters in Table I; T_C in Table II.

**What standard practice requires.** Measured composition, thickness and surface treatment. Unverified judgement.

**Assessment.** Gap. Lattice data for all five layers are given. Composition is nominal, no oxide treatment is stated, and T_C and hole density change with y, so P is not the only variable.

**Claims affected.** A-02, D-02, D-04.

**What would close it.** Composition analysis, oxide etch before optics, thickness check.

## Topic 4: Internal consistency of numbers and figures

**What the paper does.** Reports the same quantities in Tables I, II and Figs. 2, 4.

**What standard practice requires.** One value per quantity.

**Assessment.** Gap. E_L as-grown and annealed are exchanged between Table II and Fig. 2(c); Fig. 2(b) plots misfit as strain; the imported points differ from the arXiv version of [35] [C-005]; "does not exceed 1.495 eV" against 1.500; ref. [10] page. The E0 values of Fig. 2(a) and the deep-peak positions of Fig. 4(c) for Mn-free layers agree with the tables and spectra.

**Claims affected.** B-07, B-13, B-14, B-15.

**What would close it.** A corrected table and figure.

## Topic 5: Uncertainty, replication and availability

**What the paper does.** Fit uncertainties in Table II, one layer per composition, data said to be in the article and supplement.

**What standard practice requires.** Stated origin of uncertainties, number of samples, accessible supplement.

**Assessment.** Gap. Table II uncertainties are welcome but unexplained and not propagated into the narrative; Figs. 2 and 4(c) have no error bars; reference [20] has "[url]".

**Claims affected.** B-10, B-17, C-07.

**What would close it.** Supplement with raw Ψ, Δ and photoemission data in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement availability | departs | Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 1 |
| P-3 | Uncertainties on quantities | departs | B-10; Topic 5 |
| P-4 | Calibration and resolution | departs | C-02; Topic 2 |
| P-5 | Matched Mn-free references | departs | C-01, C-07 |
| P-6 | Alternatives tested | departs | D-05, D-06 |
| P-7 | Processing creating features | not enough detail to tell | C-04, C-05 |
| P-8 | Evidence for tier-3 claims | departs | D-05, D-06 |
| P-9 | Conclusions matched to results | departs | D-02, E-01 |
| P-10 | Values beyond limits | departs | B-10, D-05 |
| P-11 | Same samples and values | departs | Topic 4 |
| P-12 | Axes and imported points | departs | B-13, B-14 |
| P-13 | Number of samples | departs | B-16; Topic 5 |
| P-14 | Scatter against uncertainty | not enough detail to tell | B-17 |
| P-15 | Substrate separated from film | departs | B-01; Topic 1 |
| P-16 | Fit correlations and model check | not enough detail to tell | B-17; Topic 1 |
| P-17 | Resolution and HARPES effects | departs | C-02, C-06 |
| P-18 | Oscillator strength plausible | departs | D-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed C-02 and two severities (see 07_verification.md).
