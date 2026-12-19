# Phase 5: Methods deep-dive

## Topic 1: ZF µSR data and fit model

**What the paper does.** ZF spectra of Ba3HoRu2O9 (2–100 K) are fitted with two exponentials plus a constant (Eq. 2, p. 3); those of Ba3GdRu2O9 (≈ 5–50 K) with an exponential, a Gaussian and a constant (Eq. 3, p. 4). Asymmetry is built from forward and backward groups with α from 20 G transverse-field runs (p. 3). Analysis used WiMDA [34]. Figures 2 and 3 show spectra and fit parameters.

**What standard practice requires.** The fit model has to reflect what the data can resolve; a missing fraction of the asymmetry has to be accounted for before a line shape is read as a field distribution [C-004]; α and the background have to be stated as fixed or free (P-9, P-22, P-23).

**Assessment.** Gap. The fits follow the data (B-01, D-01), and the trends of the rates at 10 K (B-09) and 15 K (D-05) are clear. But at 2–7 K only ≈ 22 % of the high-temperature asymmetry remains for Ho and ≈ 30 % for Gd (B-02, D-02), the two-component split is not separated from fit degeneracy at 60–100 K (B-05, E-03), and no χ² or parameter uncertainty on the fit is tabulated.

**Claims affected.** B-02, B-04, B-05, B-07, B-08, D-02, D-03, D-04, E-03.

**What would close it.** χ² for one- and two-component models over the full range, a table of fixed and free parameters, and the missing fraction stated.

## Topic 2: Sample preparation and characterisation

**What the paper does.** One polycrystalline Ho sample by solid-state reaction (p. 2), one Gd sample "as described in Ref. [21]", measured in a silver holder. No diffraction pattern, no phase purity, no Ru valence or oxygen content, no bulk measurement on these batches.

**What standard practice requires.** A statement of phase purity and any impurity phase before a second relaxing component is assigned to the sample's magnetism (P-8, P-9). For this family, a paramagnetic impurity such as Ho2O3 or a Ba–Ru–O phase can add a component.

**Assessment.** Gap. The claims of inhomogeneity and of homogeneity are statements about the whole sample; with no characterisation, chemical inhomogeneity cannot be excluded as a source of the two components (B-05).

**Claims affected.** A-01, B-05, F-01, F-02.

**What would close it.** A diffraction pattern and a susceptibility or heat-capacity curve for each batch, showing TN1, TN2 and the absence of impurity lines.

## Topic 3: LF µSR design for static versus dynamic

**What the paper does.** LF scans at 5, 10, 30, 50, 60 K for 25–3000 G (Figs. 5–7) and a 2000 G temperature scan at 2–60 K (Fig. 8), fitted with Eq. (2). No LF data for Ba3GdRu2O9.

**What standard practice requires.** LF decoupling separates a static distribution from fluctuations when the field reaches several times the internal field [C-004] (P-24). The static-state expectation should be computed for the field scale at stake.

**Assessment.** Sound in design, with a gap in reach. The LF scans show unambiguously that relaxation survives at 2–3 kG at 2–5 K (C-01, C-07), and the stability of amplitudes with field at 5–10 K is informative. The maximum field (3000 G) is only about twice the paper's own Hloc and the computed fields, and the static-state expectation was not computed by the paper; the comparison made in Phase 3 and corrected in Phase 7 (C-02) shows that the 3000 G level is below the 1/3 minimum of any static powder state, so time-dependent fields are established; their origin is not. The Gd compound has no LF data, so no equivalent test exists for the "homogeneous" state.

**Claims affected.** C-01, C-02, C-04, D-02, F-01.

**What would close it.** LF scans to 0.5–1 T, and Gd LF measured in the same way.

## Topic 4: Redfield analysis

**What the paper does.** λ2(H) is fitted with Eq. (4); Hloc and τc are given in Table I without uncertainties; λ1 is not fitted.

**What standard practice requires.** The fast-fluctuation Redfield form holds for γμHlocτc ≪ 1; the fitted amplitude has to equal the ZF rate (P-27; the textbook basis [36] could not be opened here, so this requirement is an unverified judgement; the algebra used is the paper's own Eq. 4). Fit parameters are given with uncertainties (P-3, P-4).

**Assessment.** Gap, and an internal inconsistency. Table I values in Eq. (4) predict λ(0) = 690 µs⁻¹ (5 K) against 0.62 plotted; the plotted fit gives Hloc ≈ 58 G, τc ≈ 0.014 µs (C-05). The model is applied to one component only (C-06).

**Claims affected.** C-05, C-06, E-04, E-07, F-01.

**What would close it.** The fitted values with uncertainties and a check of the curve in Fig. 7 against Eq. (4) and the ZF rate.

## Topic 5: Muon-site and dipolar-field calculation

**What the paper does.** MEOWN [35]: an 80×80×80 grid, 5000 training iterations, 500 + 500 optimisation steps; sites and point-dipole fields from moments Ho 4.952 or 4.127 µB, Ru 0.524 or 1.105 µB (K1, K2); Gd 7.94 µB, Ru 1.7 µB.

**What standard practice requires.** Validation of site prediction against a DFT+µ calculation or a measured frequency, relaxation and zero-point treatment reported, and traceable moments for the magnetic phase and temperature [C-002, C-003] (P-28).

**Assessment.** Gap. The sites and fields are an output with no validation in this paper; the cited method paper's benchmark for these two compounds is this paper; the Ho moments are the 8.1 K values of Table 1 in the Supplemental Material of the cited neutron paper, not the saturation moments the text calls them, and no temperature is given (E-02); the comparison with Hloc is made against a range (E-04) and, for Gd, with no test other than the ≈ 70 % ZF loss (E-05).

**Claims affected.** E-01, E-02, E-04, E-05, E-07.

**What would close it.** An independent DFT+µ site for at least one compound, the origin of the moments, and a comparison with a measured quantity such as a precession frequency.

## Topic 6: Ho versus Gd as a comparison

**What the paper does.** Ho on EMU, Gd on HIFI; Ho ZF 2–100 K plus LF, Gd ZF 5–50 K only; different fit models and backgrounds (Abg 0.9 vs 11 %); one sample each.

**What standard practice requires.** A comparison between compounds is made with the same instrument, protocol and model, or a statement of what differs (P-6, P-13, P-20).

**Assessment.** Gap. The contrast in line shape and in the amplitude ratio (D-03, D-04) is partly set by the choice of fit; the "homogeneous to inhomogeneous" statement is a conclusion about two samples.

**Claims affected.** D-02, D-03, D-04, F-02, F-03.

**What would close it.** Both compounds under the same protocol, a third and fourth lanthanide, and a non-4f member such as Ba3YRu2O9 for reference.

## Topic 7: Uncertainty, statistics and replication

**What the paper does.** Error bars on fit parameters in figures (not in Table I); no statement of how they were obtained; one sample per compound; no repeat runs.

**What standard practice requires.** Uncertainties on each derived quantity, and an account of fit correlation (P-3, P-4, P-20, P-21, P-23).

**Assessment.** Gap. Several arguments (A1/A2 trends, the 46 K point, the 2/3 rule) turn on differences comparable with the error bars in Figs. 3a and 6; Table I has no uncertainties.

**Claims affected.** B-02, B-08, C-05, C-08, E-03.

**What would close it.** Uncertainties on Table I and a global fit with shared parameters.

## Topic 8: Availability of data and code

**What the paper does.** No data statement; beam-time proposals listed as references [47], [48]; the code of [35] is under a copyright registration, with source "available from the corresponding authors" (the data statement of [35], C-002).

**What standard practice requires.** Data for the main results in a repository or a stated reason (P-1, P-2).

**Assessment.** Gap. Data from ISIS beam time normally have a persistent identifier (recollection, not checked); none is given. The calculations cannot be repeated by a reader.

**Claims affected.** E-01, E-02, C-05.

**What would close it.** Run numbers and DOIs for the data, and the input files for the muon-site runs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topics 5, 8; E-01 |
| P-3 | Uncertainty on quantities | departs | Topics 4, 7; C-05 |
| P-4 | Uncertainty propagated | departs | Topics 4, 5, 7; E-02, C-05 |
| P-5 | Calibration (α, background) | not enough detail to tell | Topic 1; A-04 |
| P-6 | Control comparison | departs | Topic 6; D-04, F-02 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-8 | Alternatives tested | departs | B-04, B-05, C-02, F-01; Topic 2 |
| P-9 | Processing steps described | departs | Topic 1; A-04 |
| P-10 | Raw data available | not enough detail to tell | Topic 8 |
| P-11 | Robustness to fit choices | departs | B-05, B-08, C-04 |
| P-12 | Evidence in proportion | departs | F-02, F-05 |
| P-13 | Independent lines of evidence | departs | F-01, F-02, E-07 |
| P-14 | Conclusions match results | departs | F-02, F-03, F-04, F-07 |
| P-15 | Values beyond limits | departs | C-05, E-04, E-05 |
| P-16 | Same values everywhere | departs | A-02 (46 vs ~50 K); A-04 (Abg); figure numbering (Phase 1) |
| P-17 | Numbers recomputable | departs | C-05, B-02, D-03, E-05 |
| P-18 | Figures show what text says | departs | C-03, B-07, B-02 |
| P-19 | Separate data in separate panels | complies | Figs. 2, 5, 8a show different spectra with different noise; no repeats found |
| P-20 | Number of independent samples | departs | Topics 6, 7 |
| P-21 | Effect sizes with uncertainties | departs | Topic 7 |
| P-22 | Analysis choices disclosed | departs | Topic 1 |
| P-23 | Scatter fits the measurement | departs | B-05, C-08, Topic 7 |
| P-24 | LF static/dynamic with computed expectation | departs | C-02, Topic 3 |
| P-25 | ZF line shape and 1/3 : 2/3 split used correctly | departs | D-02, D-03 |
| P-26 | Oscillations resolvable at a pulsed source | departs | B-04 |
| P-27 | Redfield used within validity | departs | C-05, C-06, Topic 4 |
| P-28 | Muon sites validated; moments traceable | departs | E-01, E-02, Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed C-02, E-02 and E-05; see `07_verification.md`.
