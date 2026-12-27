# Review of "Low cross-plane thermal conductivity of κ-Ga2O3 thin films"

| | |
|---|---|
| Paper | arXiv:2611.05647v1 (Park, Tang, An, McGaughey, Porter, Davis, Malen) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplementary Information, which the paper cites for the G23 separation, the Bayesian posteriors, the prior-range test, the temperature fits and the calculation details, was not supplied and could not be found; three claims are Cannot Evaluate for that reason. Outside sources were read at abstract level (publisher full texts returned HTTP 403), so no Contradicted verdict or Critical severity rests on them.

## 1. Summary

The paper reports frequency-domain thermoreflectance (FDTR) measurements of the cross-plane thermal conductivity of six MOCVD κ-Ga2O3 films on c-sapphire, 159–689 nm thick, with a Boltzmann-transport calculation and a temperature series on two films. What holds: the effective conductivities (1.83 and 2.26 W/m·K at the two ends), their ordering below β, α and, with interval overlap below about 200 nm, γ films, and the agreement of the measured values with a relaxation-time calculation from published force constants. What does not hold as written: the thickness dependence is marginal (the six values are statistically compatible with a constant) and may be partly a thickness-independent interface/transition-layer resistance included in the effective k; "intrinsic" short mean free paths are not separated from defect scattering; and the stronger temperature dependence of the thick film is not shown to be due to boundary scattering in the thin one, because a simple quantitative check of that explanation fails and the confidence intervals of the exponents are not explained. The single most important reason is that the thickness trend and the mechanisms drawn from it rest on small differences between effective conductivities of six single films that carry large, partly shared uncertainties and an undetermined series resistance.

**In plain language.** The authors measured how well thin films of one crystal form of gallium oxide conduct heat through their thickness, and found it low, about 2 W/m·K, roughly a third of the β films measured beside it. That finding looks sound. They also say the conductivity barely changes with film thickness and that the thicker film loses more conductivity when heated; the data do not show these two points firmly enough, and the reasons they give for them are not tested.

## 2. What the paper establishes

- **Effective cross-plane conductivity (C-01, B-04, B-01, A-01).** The posterior medians for the effective k of the κ plus transition region are 1.83 (+0.19/−0.18) and 2.26 (+0.35/−0.40) W/m·K at 159 and 689 nm. The paper states plainly that these are effective values (B-04), and the FDTR design is sound in several ways: sensitivity curves are shown (B-01), the laser spot was measured on a reference sample, the transducer conductivity was measured electrically, and priors on the two most influential inputs are propagated by Bayesian parameter estimation.
- **κ lower than other polymorphs (C-04, C-05).** At comparable thicknesses the κ medians are below the plotted β and α values, below γ at 340–465 nm where the intervals separate, and overlap with γ below about 200 nm, as the text says. Abstract-level reading of the first-principles paper [22] and of the earlier κ measurement [26] agrees in ordering.
- **Calculation follows the data (D-01, D-02).** The relaxation-time calculation with Matthiessen boundary scattering gives 1.87–2.35 W/m·K across the six thicknesses, within the measured intervals (two only just) and about 7% above the medians (read from Fig. 3).
- **Temperature decrease (E-01).** The medians of both films fall monotonically from 293 to 400 K (about 7% for 159 nm and 24% for 689 nm).
- **Citations of predictions and a suggestion (F-01, F-03).** The cited predictions say what the abstract says they say, and the need for thermal management is credible from the k values (an order-of-magnitude check in F-03).
- **Sample description (A-01).** Growth conditions and the κ phase are consistent across the paper.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The thickness dependence is marginal and confounded by series resistance (C-02)

What is wrong: from the six values read from Fig. 3 (1.82, 1.82, 1.90, 1.97, 2.22, 2.26 W/m·K, 159–689 nm) with the stated 90% intervals, a constant fits with χ² = 6.6 for 5 degrees of freedom (p ≈ 0.25), and a weighted slope is 0.26 ± 0.11 W/m·K per e-fold (about 2.3σ, independent-error assumption). The effective k also contains G23 and any excess resistance of the 20–60 nm transition layer [C-003]; a thickness-independent series resistance of 5–20 ×10^−9 m²K/W would reduce the ratio k(689)/k(159) from 1.23 to 1.18–1.02 (table in C-02). The G23 estimate from the two thinnest films (SI Sec. IV, not supplied) is poorly conditioned on the main-text values: intercept −2.5 with a 90% range of −67 to +62 ×10^−9 m²K/W (B-05). The statement that the κ dependence is "less prominent than β- and γ-Ga2O3" is not shown: the log-slope is 0.14 ± 0.06 for κ, 0.25 for γ, 0.20 for β (Song), and about 0.03 for β (Park). The narrower statement that stands: k_eff varies by at most about 25% (medians) between 159 and 689 nm; a rising trend is suggested; it is not distinguishable from constant at the reported intervals. What would resolve it: the film-only k with interface resistance and its uncertainty for each film (SI Tables S6, S7), and a second film at two thicknesses.

#### I-2: "Intrinsic" short phonon mean free paths are not separated from extrinsic scattering (C-03)

What is wrong: the measured k(689)/k(159) = 1.23 (1.02–1.49) shows that most of the heat is carried by phonons whose effective mean free path is shorter than about the thinnest film. It does not show that these paths are intrinsic to the crystal (the paper's own usage on p. 1, MFPs that boundary scattering removes, would make the claim only the narrower statement below). Defect, domain-boundary and transition-layer scattering give the same weak dependence; the authors themselves invoke defects for the gap to the calculation (D-04); calculated bulk values range from about 1 to 4 W/m·K (p. 1), and [C-006] (abstract; machine-learned-potential molecular dynamics) gives 4.0 ± 0.1 W/m·K along [001], about twice the measured value at 689 nm, so agreement with one force-constant set does not settle the question; no accumulation function or comparison with a bulk or single-crystal value is shown. Evidence: Fig. 3 (p. 4); p. 1; C-006. Narrower statement that stands: most of the heat in the films is carried by phonons with effective mean free paths shorter than about 160 nm. What would resolve it: the calculated k-versus-MFP accumulation (SI Sec. S8) shown in the paper, a second force-constant set, and defect-content comparison among the films.

#### I-3: The temperature-dependence contrast and its boundary-scattering explanation are not established (E-04)

What is wrong: the exponents n = 0.23 (95% CI 0.17–0.29) and 0.93 (0.61–1.26) follow from the medians in Fig. 4 (checked), but their CIs are 8 and 2.4 times narrower than independent per-point errors of 6–10% would give (±0.5 and ±0.8 for 95%), and the CI method is not stated (E-03). If the CIs are taken as stated the difference is significant (0.70 ± 0.33); if errors are independent it is not (0.70 ± 0.9). The explanation fails a simple check: with a temperature-independent boundary rate 1/τ = aT + b, the exponent ratio n(159)/n(689) equals the conductivity ratio k(159)/k(689) = 0.81 (0.67–0.98), predicting n(159) ≈ 0.62–0.91, against 0.23 measured; a mode-resolved version of the argument gave n(159) ≥ 0.73 in a numerical search (Phase 7). The handling of temperature-dependent inputs (C, k_sapphire, k_Au-Cr) is not stated, and a rough estimate shows that a fixed k_sapphire would bias k by tens of percent (E-01). Evidence: Fig. 4, p. 4. What stands: the median k of the 159 nm film decreases less (−7%) than that of the 689 nm film (−24%). What would resolve it: the CI method, the temperature-dependent inputs, and the authors' own calculation of k(T, L) for both thicknesses.

## 4. Minor and cosmetic points

- A-02: the 2θ scans show an unlabelled peak at about 20.4° (strong in the 198 nm film) that the statement "only (002) and (004) κ-Ga2O3 peaks ... other than the substrate peak" leaves out.
- A-03, A-04, A-05: rocking-curve widths are within a factor of 1.6 and say nothing about defect density; the 159 nm φ-scan barely resolves the rotational domains; "will not affect the out-of-plane thermal conductivity" has no domain size or test.
- A-06: the cited TEM gives a 20–60 nm transition layer [C-003]; the paper quotes about 20 nm and applies it to all six films.
- A-07, B-05, B-06: evidence in the unsupplied SI (RSM/AFM, G23 extrapolation, prior-range test): Cannot Evaluate.
- B-02: k_sapphire, L_Au-Cr and k_Au-Cr are fixed though Fig. 2(b) shows sensitivities comparable to that of the fitted k; the quoted intervals may be too narrow by a few percent to about 30% in width.
- B-03: C = 3090 "J/cm3·K" should be 3.09 J/cm3·K (3090 kJ/m3·K); the ±150 has no stated basis (cosmetic unit error).
- C-07: the conclusion compares with first-principles calculations for γ, one of which (0.12 W/m·K [C-007]) is lower than κ; the paper calls it an outlier on p. 3.
- D-03: "12% lower than the calculations" reads as about 7% (±2%) from Fig. 3; "four of six" agrees with the figure.
- D-04: the explanation of the gap by defects or the transition layer is untested, and the gap (7–12%) is within the stated uncertainties.
- E-02, E-03, E-05: no k(T) calculation; CI method of n; extrapolation to 200 °C (73 K beyond the data) stated as fact, and the cited source [42] gives 200 °C as a target, not as a measured junction temperature.
- F-02, F-04: the mechanism is attributed from cited calculations only; references [40, 41] concern β-Ga2O3 on SiC.
- Reference [17] has no journal name or year in the list; the abstract does not carry the "effective" qualification of B-04; the "Data availability" statement is "on reasonable request".

## 5. Concerns raised at intake

None: standard review; the intake question was not asked because the run was automated.

## 6. References

Opened at abstract level (full texts were behind HTTP 403): [22], [26], [27], [33], [35], [38], [25], [18], [39] and two methods references. [22], [25], [26] (in part), [27] (in part), [35], [38] (in part) and [18] support their use as far as the abstracts go; [27] gives a transition layer of 20–60 nm where the paper says about 20 nm; [38] reports 4.0 W/m·K along [001] and a weaker temperature dependence than the 689 nm film; [33]'s heat-capacity number could not be checked; [39] shows κ growth on diamond but no thermal data; [40] and [41] (abstracts opened in Phase 7) concern β-Ga2O3 on SiC, not κ. In Phase 7 the abstracts of [16], [17] and [21] were also opened: they agree with their use as comparison data, but [17]'s abstract does not show the temperature trend the paper cites it for; [42]'s abstract gives 200 °C as a target operating temperature, not a measured junction temperature; [24] and [20] were read at abstract level and do not contain the statements they are cited for. References [1] and [7] were not found by one bibliographic lookup, and [17] lacks its journal and year in the list (found as ACS Appl. Mater. Interfaces 13, 38477 (2021)).

## 7. Methods

Sound: an FDTR design with shown sensitivities, a reference-sample check of the laser spot, measured transducer properties, Bayesian uncertainty quantification with priors on the two most sensitive known inputs, an explicit statement that the k is effective, structural characterisation of several films. Gaps: fixed parameters with sensitivity comparable to the fit parameter; G23 from a two-film extrapolation; thickness uncertainty and repeats not given in the main text; one film per thickness; temperature-dependent inputs not stated; a calculation that does not show the MFP spectrum or k(T); data on request only (Topics 1–8 in `05_methods.md`).

## 8. What would settle the open questions

Smallest set for the Major findings (no Critical finding): (1) the SI values of G23 and the film-only k with intervals (Tables S6, S7); (2) the CI method for n and the temperature-dependent inputs; (3) the paper's own k(L) and k(T, L), with the accumulation function. Then, in order of decisiveness: a second film at two or three thicknesses, including one below 150 nm; TEM of the 159 and 689 nm films; a Bayesian run with priors on k_sapphire, L_Au-Cr and k_Au-Cr; identification of the 20.4° XRD peak; a φ-scan of the 159 nm film; a measured heat capacity of κ-Ga2O3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: k increases from 1.83 to 2.26 W/m·K over 159–689 nm | established (as effective values) |
| C-02: size dependence present but weaker than β and γ | established in part |
| C-03: weak dependence means most intrinsic MFPs are short | established in part |
| C-04: κ lower than other polymorphs at comparable thickness | established |
| D-01: calculations capture the size dependence | established (weak test) |
| E-01: k decreases with temperature in both films | established |
| E-04: weaker T dependence in the 159 nm film due to boundary scattering | established in part |
| F-01: prior predictions support the low k | established |
| F-03: thermal management strategies may be required | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth of the six films | 1 | Supported | none | High |
| A-02 | Only κ (002) and (004) peaks besides the substrate | 1 | Partially Supported | Minor | Medium |
| A-03 | Comparable rocking-curve widths imply similar crystallinity | 1 | Partially Supported | Minor | Medium |
| A-04 | In-plane rotational domains in all films | 1 | Partially Supported | Minor | Medium |
| A-05 | Rotational domains do not affect cross-plane conductivity | 2 | Partially Supported | Minor | Medium |
| A-06 | Transition-layer structure from earlier TEM | 2 | Partially Supported | Minor | Medium |
| A-07 | SI shows consistent crystallinity, domains, strain, roughness | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Sensitivity to C, r_spot and k_sapphire | 1 | Supported | none | High |
| B-02 | Fixed parameters are insensitive and well known | 1 | Partially Supported | Minor | Medium |
| B-03 | Volumetric heat capacity 3090 ± 150 | 1 | Partially Supported | Minor | Medium |
| B-04 | k is the effective k of a layered region | 1 | Supported | none | High |
| B-05 | G23 from the two thinnest films | 2 | Cannot Evaluate | Minor | Medium |
| B-06 | Prior-bound robustness | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | k rises from 1.83 to 2.26 W/m·K between 159 and 689 nm | 2 | Supported | none | Medium |
| C-02 | Size dependence present but weaker than in β and γ | 2 | Partially Supported | Major | Medium |
| C-03 | Weak thickness dependence means most intrinsic MFPs are short | 2 | Partially Supported | Major | Medium |
| C-04 | κ lower than other polymorphs at comparable thickness | 2 | Supported | none | Medium |
| C-05 | Consistent with first principles and the only prior measurements | 1 | Supported | none | Medium |
| C-06 | No extensive prior κ measurements over a wide thickness range | 1 | Supported | none | Low |
| C-07 | κ lowest among polymorphs, data and calculations | 1 | Partially Supported | Minor | High |
| D-01 | Calculations capture the size dependence and support the observation | 2 | Supported | none | Medium |
| D-02 | Boundary scattering added by Matthiessen's rule | 1 | Supported | none | Medium |
| D-03 | Four of six points capture the calculation; measured 12% lower | 1 | Partially Supported | Minor | Medium |
| D-04 | The discrepancy is likely due to defects or the transition layer | 1 | Unsupported | Minor | Medium |
| E-01 | k decreases with temperature in both films | 1 | Supported | none | Medium |
| E-02 | The decrease is due to enhanced phonon-phonon scattering | 1 | Partially Supported | Minor | Medium |
| E-03 | Power-law exponents n = 0.23 and 0.93 | 1 | Partially Supported | Minor | Medium |
| E-04 | Weaker T dependence of the 159 nm film due to boundary scattering | 2 | Partially Supported | Major | Medium |
| E-05 | k is further reduced at 200 °C | 1 | Partially Supported | Minor | Medium |
| F-01 | Prior predictions suggest low k from complex structure, anharmonicity, lower velocities | 2 | Supported | none | Medium |
| F-02 | The low k is attributed to polyhedral distortion, reduced velocities, anharmonicity | 2 | Partially Supported | Minor | Medium |
| F-03 | Thermal management strategies may be required | 1 | Supported | none | Medium |
| F-04 | Growth on diamond or SiC substrates | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Yang et al., Lattice thermal conductivity of β-, α- and κ-Ga2O3: a first-principles computational study, Applied Physics Express 17, 011001 (2024) | abstract | confirmed |
| C-002 | X. Xiao et al., Phase-Dependent Phonon Heat Transport in Nanoscale Gallium Oxide Thin Films, Small 20, 2309961 (2024) | abstract | confirmed |
| C-003 | K. Jiang et al., Layered phase composition and microstructure of κ-Ga2O3-dominant heteroepitaxial films grown via MOCVD, Journal of Applied Physics 131, 055305 (2022) | abstract | confirmed |
| C-004 | C. Ribeiro da Silva et al., Phonons and thermal properties of α-, β-, δ-, and κ-Ga2O3 polymorphs from first principles studies, J. Vac. Sci. Technol. A 43, 042805 (2025) | abstract | unverified |
| C-005 | J. Drew et al., Analysis and uncertainty quantification of thermal transport measurements through Bayesian parameter estimation, Review of Scientific Instruments 97, 034903 (2026) | abstract | confirmed |
| C-006 | X. Wang et al., Dissimilar thermal transport properties in κ-Ga2O3 and β-Ga2O3 revealed by homogeneous nonequilibrium molecular dynamics simulations using machine-learned potentials, Journal of Applied Physics 135, 065104 (2024) | abstract | confirmed |
| C-007 | H. Sun and G. Yang, Influence of polymorphism on the lattice thermal conductivity of Ga2O3, J. Vac. Sci. Technol. A 42 (2024) | abstract | confirmed |
| C-008 | S. Park et al., Size effects and temperature dependence in the thermal conductivity of γ-Ga2O3 films, Applied Physics Letters 126, 232201 (2025) | abstract | confirmed |
| C-009 | M. Girolami et al., Structural and Photoelectronic Properties of κ-Ga2O3 Thin Films Grown on Polycrystalline Diamond Substrates, Materials 17, 519 (2024) | abstract | confirmed |
| C-010 | A. J. Schmidt, R. Cheaito, M. Chiesa, A frequency-domain thermoreflectance method for the characterization of thermal properties, Review of Scientific Instruments 80, 094901 (2009) | abstract | confirmed |
| C-011 | A. J. H. McGaughey, E. S. Landry, D. P. Sellan, C. H. Amon, Size-dependent model for thin film and nanowire thermal conductivity, Applied Physics Letters 99, 131904 (2011) | abstract | confirmed |
| C-012 | W. Xu et al., Efficient thermal dissipation in wafer-scale heterogeneous integration of single-crystalline β-Ga2O3 thin film on SiC, Fundamental Research 1, 691 (2021) | abstract | confirmed |
| C-013 | Y. Song et al., Ga2O3-on-SiC Composite Wafer for Thermal Management of Ultrawide Bandgap Electronics, ACS Applied Materials & Interfaces 13, 40817 (2021) | abstract | confirmed |
| C-014 | J. Yang, E. Ziade, A. J. Schmidt, Uncertainty analysis of thermoreflectance measurements, Review of Scientific Instruments 87, 014901 (2016) | abstract | confirmed |
| C-015 | D. G. Cahill et al., Nanoscale thermal transport. II. 2003–2012, Applied Physics Reviews 1, 011305 (2014) | abstract | unverified |
| C-016 | B. Chatterjee, K. Zeng, C. D. Nordquist, U. Singisetti, S. Choi, Device-Level Thermal Management of Gallium Oxide Field-Effect Transistors, IEEE Transactions on Components, Packaging and Manufacturing Technology 9, 2352 (2019) | abstract | unverified |
| C-017 | Z. Sun et al., A neuroevolution potential for predicting the thermal conductivity of α, β, and ε-Ga2O3, Applied Physics Letters 123, 192202 (2023) | abstract | unverified |
| C-018 | Y. Song et al., Thermal Conductivity of β-Phase Ga2O3 and (AlxGa1–x)2O3 Heteroepitaxial Thin Films, ACS Applied Materials & Interfaces 13, 38477 (2021) | abstract | corrected |
| C-019 | C. J. Szwejkowski et al., Size effects in the thermal conductivity of gallium oxide (β-Ga2O3) films grown via open-atmosphere annealing of gallium nitride, Journal of Applied Physics 117, 084308 (2015) | abstract | confirmed |
| C-020 | A. Karim et al., Thermal analysis of an α-Ga2O3 MOSFET using micro-Raman spectroscopy, Applied Physics Letters 123, 192104 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information (Figs. S1–S14, Tables S1–S7, Secs. S4 and S8) was not supplied and not found (arXiv listing, source archive); claims A-07, B-05 and B-06 are Cannot Evaluate, and the G23 value and its interval, the BPE posteriors and the calculation details could not be examined.
- Outside sources were read at abstract level only; publisher full texts returned HTTP 403. [33] (heat capacity) could not be checked; the abstracts of [20], [42] and [24] do not contain the statements the paper cites them for.
- Values were read from raster figure images (Fig. 3 and Fig. 4); reading uncertainty is about 0.02 in log10 k (5%), and error-bar lower ends were partly inferred from the abstract and symmetry.
- The calculation estimates (gray-model exponent ratio, Monte Carlo for the G23 intercept, constant-fit χ²) assume independent normal errors from half-widths/1.645 and a temperature-independent boundary rate; sensitivities are stated in the claim blocks.
- No search for related work beyond a short Crossref query was made; novelty (C-06) is Supported with Low confidence.
- This is an AI-assisted draft for a qualified person to check.
