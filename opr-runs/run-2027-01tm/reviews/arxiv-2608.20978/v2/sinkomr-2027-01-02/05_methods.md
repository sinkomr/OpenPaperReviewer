# Phase 5: Methods deep-dive

## Topic 1: Laser µ-ARPES measurement and samples

**What the paper does.** 6.01 eV µ-ARPES at 6 K on graphene-capped monolayers on graphite, assembled and transferred without air exposure (p. 4, 13–14).

**What standard practice requires.** Stated photon energy, temperature, resolution and sample history [C-016].

**Assessment.** Sound. The encapsulated monolayer yields clear dispersing bands, and the raw cuts and maps in Figs. 1 and 2 carry the anisotropy and the flat region directly. Gaps: light polarization, spot size, EF reference and momentum calibration are not stated; the device used for Figs. 1–3 and 4b is not named.

**Claims affected.** A-01, A-02, B-01, B-07.

**What would close it.** A short methods table per device.

## Topic 2: From spectra to E(k), DOS, filling and saddle point

**What the paper does.** E(kx,ky) "from an analysis of energy- and momentum distribution curves", a histogram DOS, a peak at −52 meV and a filling of 6.2·10¹² cm⁻² (p. 8).

**What standard practice requires.** A stated fitting and assembly procedure, with matrix-element and symmetrization choices, and densities checked against a Fermi-surface or constant-energy area [C-016].

**Assessment.** Gap. Interpolation, symmetrization, grid, binning, spin counting and uncertainties are not given. The mirror-symmetric surface in Fig. 3a suggests symmetrization, which is not stated. The DOS peak is narrow and tall, so the integrated density depends steeply on where it is cut (D-03). The two cuts of Fig. 3c disagree by about 6 meV at their crossing (D-02). The pocket density and the DOS at EF do not obviously agree (A-06). Fig. 3b has the DOS below the peak at about 0.7 (u.c. eV)⁻¹, while the DFT of Fig. S3 is about 1.2; I could not decide from the figures whether this is velocity or normalization.

**Claims affected.** D-01, D-02, D-03, E-05, G-01, G-02, G-03.

**What would close it.** Release of the fitted E(k) grid; a 2D quadratic fit at the saddle; filling with error bars.

## Topic 3: Line-width analysis

**What the paper does.** Lorentzian MDC fits along ΓX, times a polynomial velocity, minus a constant (Fig. 4b).

**What standard practice requires.** Resolution and background treatment, total widths, and a stated separation of elastic from inelastic parts [C-016].

**Assessment.** Gap. The background and fits are shown for three energies, which is good. The constant Γ0, the total width, the polynomial and the uncertainties are not. From the inset the total width is roughly 70–110 meV, mostly the constant that the caption assigns to defects (F-02). One cut, one filling, one device.

**Claims affected.** F-01 to F-05, G-02.

**What would close it.** Plot Γ and Γ0; repeat on the flat band and on a second device.

## Topic 4: DFT+U

**What the paper does.** PBE with SOC and an empirical U on Ta-d and Ir-d, chosen to fit the valence bands; the parameters are listed and U = 0–5 eV is shown (p. 15–16).

**What standard practice requires.** Stated code, functional, grid and U; an invariant where topology is claimed [C-017].

**Assessment.** Sound as a fit, and openly described as pragmatic. Gaps: no Z2 calculation (C-06); the hybrid-functional result of ref. 25 is not discussed [C-005].

**Claims affected.** B-03 to B-06, C-04 to C-07, D-05, D-06.

**What would close it.** Invariants versus U; a hybrid-functional comparison.

## Topic 5: Susceptibility

**What the paper does.** Static Lindhard sum over the fitted valence band, δ = 5 meV, shifted by −52 meV, no matrix elements (p. 17).

**What standard practice requires.** A momentum window large enough for the Q considered, and caution in reading a bare peak as an instability [C-008].

**Assessment.** Gap. Fit for nesting at small Q; it cannot address Q ≈ 0.18 Å⁻¹ with a 0.16 Å⁻¹ window (E-04). The map's colour scale has no numbers and saturates (E-02).

**Claims affected.** E-01 to E-06, G-07.

**What would close it.** A full-zone model for large Q; numbered scales.

## Topic 6: Reproducibility, consistency and availability

**What the paper does.** Three devices along ΓX (Fig. 4a), two on an off-symmetry cut (Fig. S1). No data or code statement.

**What standard practice requires.** Devices counted and differences quantified; data deposited.

**Assessment.** Showing more than one device is a strength. One branch differs by about 20 % (A-07). No data or code are available. The text's supplementary figure numbers are offset by one (S1, S2, S3 in the text are S2, S3, S4). p. 17 says "Figure 3a" for the susceptibility calculation of Fig. 3d and writes ξ0 for χ0. The keywords say "nano-ARPES" while the method is µ-ARPES. The listing abstract lacks the word "linear" that the PDF has.

**Claims affected.** A-07.

**What would close it.** Deposit the maps; correct the labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topics 2, 3 |
| P-3 | Uncertainties on headlines | departs | D-02, D-03; Topic 2 |
| P-4 | Propagation to densities | departs | D-03, E-05 |
| P-5 | Calibrations described | not enough detail to tell | Topic 1 |
| P-6 | Comparison where effect absent | departs | F-03 |
| P-7 | Alternatives tested | departs | G-02, G-06 |
| P-8 | Processing described | departs | Topics 2, 3 |
| P-9 | Raw data shown | complies | Topic 1 |
| P-10 | Robust to processing | not enough detail to tell | Topic 2 |
| P-11 | Evidence for tier-3 claim | departs | G-02 |
| P-12 | Independent lines | departs | C-01, G-01 |
| P-13 | Conclusions match results | departs | G-02, G-06 |
| P-14 | Symmetry constraints | departs | G-05 |
| P-15 | Consistent samples and values | departs | Topics 1, 6 |
| P-16 | Numbers recomputable | departs | A-06, D-03, D-05 |
| P-17 | Figures match text | departs | D-05, E-02, E-04 |
| P-18 | Separate data in separate panels | complies | no repeated panel seen; Fig. S2 states that it reuses Fig. 1 and 2 data |
| P-19 | Device numbers | not enough detail to tell | A-07 |
| P-20 | Effect sizes and tests | departs | F-05 |
| P-21 | Scatter consistent | complies | Fig. 4b scatter of about ±3 meV, no smoothing evident |
| P-22 | Elastic/inelastic widths | departs | Topic 3 |
| P-23 | Spectrum-to-band step | departs | Topic 2 |
| P-24 | Topology observables | departs | C-01, C-06 |
| P-25 | Bare susceptibility caution | complies | B-02, E-07 (except window size, E-04) |
| P-26 | Independent density check | departs | A-06, D-03 |

## Effect on verdicts

No verdict changed.
