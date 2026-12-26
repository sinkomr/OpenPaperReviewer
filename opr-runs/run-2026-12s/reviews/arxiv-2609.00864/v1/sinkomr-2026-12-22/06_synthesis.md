# Review of "Independent Tuning of Surface Acoustic-Waves and Spin-Waves via Buffer-Layer Engineering in Co2FeGe Heusler Thin Films"

| | |
|---|---|
| Paper | arXiv:2609.00864v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares a 50 nm Co2FeGe film on MgO(001) with no buffer, a Cr buffer and a W buffer, using BLS, FMR, SQUID and finite-element modelling. The acoustic result holds in outline: a W underlayer lowers the surface-acoustic-wave frequencies clearly, Cr much less, and the calculated branches follow the data. The quoted 16% is larger than the matched-wavevector data and curves show (about 7-13% measured, 10.5-13% calculated). The magnetic half of the headline does not hold as presented: the 34% rise in spin-wave group velocity has no data, field, wavevector or formula behind it, and the paper's own parameters predict differences of only a few percent. The conclusions about different mechanisms and independent tuning of both excitations depend on it.

**In plain language.** Putting a tungsten layer under the magnetic film does slow the sound waves on its surface, by somewhat less than stated. The paper also says the buffer layers make magnetic waves travel about a third faster, but does not show how that was measured, and its other numbers suggest little change. So it has not been shown that sound and magnetic behaviour can be adjusted separately.

## 2. What the paper establishes

- Rayleigh and Sezawa branches are resolved and follow dispersive curves (D-01).
- BLS and VNA-FMR give consistent Meff and γ/2π for all three films (C-03, C-04, C-05); the S2 resonance is broader (C-07); coercive fields are as stated (B-02).
- With the W underlayer the acoustic branches move down, and a finite-element model of the layer stack reproduces this to a few percent (D-03 and D-06, each in the narrower form below).
- The downshift follows from the added loading and elastic impedance of the buffer layer, as the paper says; no sensitivity study separates the two (D-07).
- The paper states correctly that no magnon-phonon coupling is measured (E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The spin-wave group-velocity increase and what is built on it (E-02, E-03, E-01)

Table 3 gives 1534±126, 2055±120 and 2073±135 m/s. No magnon dispersion, fit, formula, field or wavevector is given for them (Sec. 2.2; Figs. 3-6). Using the Damon-Eshbach surface-mode relation with exchange and the Meff and Aex of Table 2 at q = 13.1 µm⁻¹ and d = 47 nm, vg is about 1480 to 990 m/s for S1 between 500 and 3000 Oe, and at equal field S2/S1 ≈ 0.93-0.95 and S3/S1 ≈ 1.02-1.03, not 1.34-1.35. The S2 and S3 entries (about 2060 m/s) exceed the estimate at any field at this q (at most about 1690 m/s). Unequal fields, smaller wavevectors, hybridization with standing modes [C-001] or fit scatter could give the tabulated values; nothing excludes them. The statements that the magnetic and acoustic responses have different interfacial mechanisms rest on these values. To resolve: show DE frequency against q for each film at one field with a model fit and error analysis.

### 3.2 Major

#### I-2: Size of the Rayleigh shift (D-03)

At matched q the lowest-branch points of Fig. 8 give an S3 reduction of 7-13% (mean about 10%, about 13% near 13 µm⁻¹); the curves give 10.5-13%. No q is quoted with the 16%. Near 13 µm⁻¹ S1 exceeds S3 by about 15% of the S3 value, so the number may be taken relative to the wrong sample; the reduction from S1 is smaller. W still lowers the frequency far more than Cr. Resolution: tabulate both frequencies at identical q and state the base of the percentage.

#### I-3: "Excellent" finite-element agreement (D-06)

For S1 and S3 the curves lie within a median of about 2% of the data (at most 5%), with no fitted parameters stated. For S2 the typical difference is about 5% and reaches 8% (about 1.2 GHz against a stated 0.07 GHz), as large as or larger than the Cr effect of 3% that the model is used to interpret, and no measure of fit is given. The general ordering and the W downshift stand. Resolution: give residuals per branch and the sensitivity to film density (D-09) and elastic constants.

#### I-4: Independent tuning (E-05)

W moves the acoustic frequencies while the resonance parameters barely move. That is one-sided. No buffer is shown to change a magnetic property without changing the acoustics other than through Table 3 (I-1), and three films give three fixed combinations. The wording also varies: "independent", "largely independent", "partially independent".

## 4. Minor and cosmetic points

- The film density used in the model, 7749 kg/m³, averages element densities; the paper's lattice parameter gives 8.78 g/cm³ and XRR values for related films are 8.26-8.3 g/cm³ [C-001, C-002, C-003]. The paper says it is an estimate. The elastic constants are calculated values for ordered phases [C-005, not opened] (D-09).
- Fig. 5 field labels conflict with Fig. 6a: each labelled spectrum matches the fitted points one field step lower (about 370-400 Oe) (C-02).
- Fig. 7c does not match q = 13.1 µm⁻¹; its peaks coincide with the q≈11.7 µm⁻¹ points (D-02).
- Exchange lengths from the printed formula and Table 2 are 4.6, 4.5, 4.1 nm, not 4.2, 4.6, 4.7 (C-09).
- Aex has no uncertainty and appears to use h = 50 nm; with 47 nm it is about 12% lower (C-08).
- Cr shift of 3% matches the model and the data near 13 µm⁻¹; data at other q range from about 0.5% to 11% (D-04). Fig. 9 compares at qh with different h, where S2 is not below S1 (D-05).
- q = 24 µm⁻¹ exceeds the 23.6 µm⁻¹ limit at 532 nm; δq = 0.001 µm⁻¹ is implausibly small (D-11).
- Ms differences are mostly marginal (B-01); second PSSW in Fig. 4 is not distinguishable from noise (C-01).
- A2 ordering is not established by absent weak superlattice lines (A-03); Cr islands are a hypothesis (A-05); intermixing is not ruled out (A-06); PSSW differences do not show changed boundary conditions (E-04).
- Data said to be in the article are partly absent (E-07). Not evaluable: XRD reflections (A-02), XRR results (A-04), FMR PSSW line (C-06), field independence of phonons (D-08), convergence (D-10).
- Cosmetic, not registered as claims: "[24,24]" on p. 5; reference [7] has no full journal name.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Popadiuk et al. 2025 [C-001] and Vovk et al. 2024 [C-003] support their uses. Vovk et al. 2021 [C-002] supports the exchange-length and roughness remarks; its Ms (710 emu/cm³) and lattice parameter (5.732 Å) for room-temperature films agree less closely than the text suggests. Abo et al. [C-004] was read as an abstract only. The source of the Co2FeGe elastic constants [C-005] could not be read and remains unverified. Other references were not checked for content.

## 7. Methods

Growth conditions are documented, BLS branch identification is clear, mesh and substrate convergence are stated to have been checked, and FMR and BLS agree. Gaps: no dispersion data behind the group velocities; samples compared at unequal or unstated q; FEM inputs not from the films; no XRD or XRR data; one film per configuration.

## 8. What would settle the open questions

1. DE ω(q) at one stated field for S1-S3 with fits (resolves I-1). This and item 2 are the smallest set for the Critical finding and the headline shift.
2. A table of q, f and uncertainty for all SAW points, with percentages at matched q.
3. FEM rerun with measured densities and thicknesses, one input varied at a time, with residuals.
4. Correct the Fig. 5 field labels, the Fig. 7c angle and the exchange lengths.
5. Show XRD, XRR and FMR line cuts, and deposit the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-03: W lowers Rayleigh frequency by 16% | established in part |
| D-06: excellent FEM agreement | established in part |
| D-07: shift primarily from mass loading and impedance | established |
| E-02: group velocity up ~34% | not established |
| E-03: distinct interfacial mechanisms | not established |
| E-05: largely independent tailoring | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition | 1 | Supported | none | Medium |
| A-02 | Polycrystalline growth | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | A2 disorder | 1 | Unsupported | Minor | Medium |
| A-04 | Layer thickness and roughness | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Cr island growth | 1 | Unsupported | Minor | Medium |
| A-06 | Diffusion ruled out | 1 | Unsupported | Minor | Medium |
| B-01 | Ms values and ordering | 1 | Partially Supported | Minor | High |
| B-02 | Coercive fields | 1 | Supported | none | High |
| C-01 | Magnon modes observed | 1 | Partially Supported | Minor | Medium |
| C-02 | Field-dependence spectra (Fig. 5) | 1 | Contradicted | Minor | High |
| C-03 | DE/PSSW field fits | 1 | Supported | none | Medium |
| C-04 | BLS and FMR agree | 1 | Supported | none | High |
| C-05 | Gyromagnetic ratio and spin-orbit | 1 | Supported | none | High |
| C-06 | PSSW in VNA-FMR | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | S2 linewidth | 1 | Supported | none | High |
| C-08 | Exchange stiffness | 2 | Partially Supported | Minor | Medium |
| C-09 | Exchange lengths | 1 | Contradicted | Minor | High |
| D-01 | SAW modes observed | 1 | Supported | none | High |
| D-02 | Fig. 7 spectra at one wavevector | 1 | Contradicted | Minor | High |
| D-03 | 16% Rayleigh shift | 2 | Partially Supported | Major | High |
| D-04 | 3% Cr shift | 1 | Partially Supported | Minor | Medium |
| D-05 | Velocity ordering | 1 | Partially Supported | Minor | High |
| D-06 | FEM agreement | 2 | Partially Supported | Major | Medium |
| D-07 | Shift mechanism | 2 | Supported | none | Medium |
| D-08 | Phonons field independent | 1 | Cannot Evaluate | Minor | Medium |
| D-09 | Film density and model inputs | 2 | Unsupported | Minor | Medium |
| D-10 | FEM convergence | 1 | Cannot Evaluate | Minor | Medium |
| D-11 | Wavevector range and uncertainty | 1 | Contradicted | Minor | High |
| E-01 | Buffered samples equal group velocity | 2 | Unsupported | Major | High |
| E-02 | 34% group-velocity increase | 2 | Unsupported | Critical | High |
| E-03 | Different interfacial mechanisms | 2 | Unsupported | Critical | High |
| E-04 | PSSW differences and boundary conditions | 2 | Unsupported | Minor | Medium |
| E-05 | Independent tuning | 2 | Partially Supported | Major | High |
| E-06 | Coupling not claimed | 1 | Supported | none | High |
| E-07 | Data availability | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Popadiuk et al., J. Appl. Phys. 137 (2025) | full_text | confirmed |
| C-002 | Vovk et al., Nanomaterials 11, 1229 (2021) | full_text | confirmed |
| C-003 | Vovk et al., Nanomaterials 14, 1745 (2024) | full_text | confirmed |
| C-004 | Abo et al., IEEE Trans. Magn. 49, 4937 (2013) | abstract | confirmed |
| C-005 | Raïâ et al., Solid State Commun. 355, 114932 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Values from Figs. 5-8 were read from low-resolution figure images (Figs. 6-8 are about 400 px wide per panel); typical reading uncertainty ±0.1-0.2 GHz.
- No raw data, XRD, XRR or magnon dispersion data are available, so Table 3 cannot be reproduced.
- The vg estimate uses the surface-mode formula with an added exchange field and neglects anisotropy and hybridization; it shows the expected size of differences, not the true values.
- The FEM was not re-run.
- The source of the Co2FeGe elastic constants was not opened; most references were not checked for content.
