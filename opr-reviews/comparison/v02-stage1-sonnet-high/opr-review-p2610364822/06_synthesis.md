# Review of "Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties"

| | |
|---|---|
| Paper | arXiv:2610.36482, version v2 (36 pages) |
| Notices on the paper | none found on the arXiv listing (checked in this run; no journal or correction notice was searched for) |
| Review | standard; 2026-12-16 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 4498b87, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Seven outside sources were opened (one in full text, six at abstract level) and six were not opened beyond a record or could not be reached; statements that rest on the latter are marked unverified.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was run by a single agent without sub-agents, as part of a controlled test of the method; no person checked it.

## 1. Summary

The paper reports Cu with 3 to 20 wt % Nb (data for two samples, x = 10 and 20) as a three-dimensional array of Nb Josephson junctions in a Cu matrix. It claims a double superconducting transition seen in magnetization and transport, critical-current oscillations of period 24 Oe attributed to quantum interference, a grain spacing that agrees with the period, a description by an effective-medium model, and a study of "quantum fluctuation properties". What holds: the magnetization and susceptibility curves show a two-step transition, the lower step moving strongly with field, as a granular superconductor would; the critical current has a central peak at 4 K. What does not hold: the transport curves do not show the double transition; the oscillation figure is not in this version (v2), and in the earlier version it is a single unreplicated sweep with no error bars in which the modulation is not distinguished from scatter; the interference attribution uses one order-unity area relation and contradicts the paper's own account of what sets the period; the microscopy numbers conflict with each other; the title's quantum fluctuations are not investigated, and the paper's model is classical; and many derived numbers do not recompute. The single most important reason is that the headline oscillation result has no evidence in the paper that a reader can check.

**In plain language.** The authors made copper containing tiny niobium grains and say the grains behave like a grid of electrical switches that interfere with each other. Their magnetic measurements do show that the sample becomes superconducting in two steps, which is common in such mixtures. But the key evidence for the "interference" idea, a small repeating wiggle in the current the sample can carry, is missing from this version, and where an earlier version shows it, the wiggle is hard to tell from noise. The explanation offered for the wiggle spacing can be made to fit by choices the authors make, and the "quantum" in the title is not tested.

## 2. What the paper establishes

- **A granular-type superconducting response (B-09, F-03).** Both claims are Supported: the paper measures dc magnetization, ac susceptibility, resistance and critical current of Cu-Nb samples, and the response is consistent with superconducting grains in a non-superconducting matrix.
- **A two-step transition in magnetization (narrower form of B-01, B-02).** In M(T) (Figs 1-2) and in ac susceptibility (Figs 3-6) there are two features, and the lower one moves strongly with a small dc field. This stands; the assignment of the lower step to Josephson coupling through Cu, the intragranular nature of the upper step, and the double transition in transport do not (see 3.2).
- **A resistive onset near 8.2 K and a normal-state resistance of 1.56e-4 Ω (D-06 Supported; B-03 in part).** The 8.2 K is a resistive onset, not a magnetic bulk transition (which is 7.3-7.6 K).
- **A central maximum of the critical current at 4 K (E-01 in part).** This is the usual granular behaviour and the one part of the cited model that its source abstract supports.
- **Characteristic fields read from loops (B-05, B-06 in part), and simple arithmetic that recomputes** (C-04 within 3 %, κ = λ/ξ, the conversion of 24 Oe and a flux quantum to 8.6e-9 cm² and 1.047 μm, the order of magnitude of E_J = k_B T in E-10).
- **Practices that are sound.** The raw M(T), χ(T) and R(T) curves are shown with temperatures and fields labelled; the voltage criterion for I_c is stated (1e-7 V); a micro-Hall field calibration was done and its numbers are given; the paper describes ranges and sample dimensions for the two samples.

## 3. Main problems

### 3.1 Critical

**3.1.1 The 24 Oe oscillations are not shown (E-02, with E-04, E-12, E-14).** The I_c(H) figure ("Ref. [XX]", "figure 26") is not in v2. In v1 Fig. 26 (Cu20wt%Nb, 4 K, 5 Oe steps, one sweep, no error bars) the data fall smoothly to 0.29 of I_c0 at 50 Oe, drop to 0.02 in one 5 Oe step at 55 Oe, and then show weak maxima near 65, 85-90, 110, 135 and 150 Oe, 0.03 to 0.05 of I_c0 above neighbouring minima, about 1.5 to 2 times the point-to-point scatter at 150-200 Oe, where none is marked. The period in Eq. 56 is read from a model curve, not from the data. The I_c scale is itself uncertain: Fig. 17 shows 35-40 mA independent of field for the sample and temperature at which Fig. 18 shows 0.16 to 0.10 A (D-03). Alternatives (magnet settling and remanence, heating at the voltage criterion, noise of a single sweep) are not addressed. The claim that oscillations stop exactly at H_c2J (E-12) is not testable because the data end at 200 Oe, and the mechanism (E-04) is asserted. Evidence: p. 30-32; v1 Fig. 26; Figs 17-18. Resolution: repeat sweeps in both field directions with error bars, a fit of the period and its uncertainty, and a second sample.

**3.1.2 The interference attribution is not established (E-03, with E-13, E-07).** The period of 24 Oe is explained twice in incompatible ways: by sample size (R = 0.1 cm, λ_j ≈ 0.06 cm, H1 = 15 Oe) in Eqs 45-55 and by a micrometre contact area in Eqs 57-62. With the model inputs, 2π/ζ is 23 Oe; the printed ζ = 0.065 gives 97 Oe; H1 = 99.93 Oe gives 155 Oe, so the period follows from chosen inputs and the exponent is changed from 1/2 to 2 to enlarge the oscillations (E-07, E-09). The "excellent agreement" between 1.0475 μm and 1.20 μm (13 %) depends on turning an area into a circle diameter; the paper's own grain values give 8 to 18 Oe for other geometries. The SEM numbers in the paper cannot all hold (A-03, A-09), and the Conclusion lists 1.0475 μm, the interference result, as the SEM grain size. The cited model's source abstract mentions the peak at H = 0, not oscillations (C-001). Resolution: period against field orientation and against samples with another grain spacing, with one consistent explanation of the period.

**3.1.3 Quantum fluctuations are not investigated (F-01).** The title and abstract promise "quantum fluctuation properties". The paper's Hamiltonian (Eq. 27) has only the Josephson term; the coupling energy is the classical comparison k_B T = E_J (Eqs 31-37); the paper itself says its large grains are not in the regime where Coulomb effects destroy the coupling. No quantity sensitive to charging energy or quantum phase slips is reported. Evidence: p. 26-27. Resolution: a measurement that tests it (for example the low-temperature behaviour of resistance against normal-state resistance with E_C and E_J estimated) or removing the term.

### 3.2 Major

- **Double transition in transport not shown (B-01).** Figs 14-15 show a single broad transition, and the paper says these resistance measurements were not made to show the double transition. No R(T) at different currents is shown, so the "current" dependence is not shown. The Cu10wt%Nb phase diagram (Figs 7-8, bulk transition near 6.2 K) does not match the transitions of Figs 1-2 for the same sample. Resolution: R(T) at several currents and fields on the sample that shows the magnetic double transition.
- **Assignment of the lower step (B-02).** The "intragranular" T_c moves by 0.33 K between 1 and 5 Oe, compared with 0.51 K for T_cJ, which is not what a grain transition does in the cuprate crystals the paper cites for the analogy (C-003, abstract only). A Cu-Nb study opened (C-002, abstract only) attributes conduction to percolating Nb chains with a small proximity contribution, an alternative the paper does not address, along with a two-phase sample or an Nb surface skin. The paper's T_c(0) = 8.2 K comes from resistance, not from these curves.
- **A three-dimensional Josephson array (E-06).** Not shown: no junction-level evidence, no regular structure (A-05), and the interference test fails (3.1.2). A related Nb-Cu film study reports an Ambegaokar-Baratoff fit of the critical current against temperature as a test of this picture (C-008, abstract only); the paper has none.
- **Microstructure (A-03, A-05, A-09).** Grain size is given as below 1 μm (images of sample 10-01), and above 2.2 μm and 1.0475 μm for sample 11-02, which carries the interference data; the grain density of 1.785 per μm² is 5 to 20 times what the nominal Nb content gives for random sections of such grains, and the spacing of 1.2 μm does not follow from it. In v1 the micrograph of sample 11-02 shows larger particles at about 10 μm spacing. Regularity is asserted, not measured. These matter because the title ("nano", "array") and the interference argument rest on them.
- **Model fit (E-05, E-08).** The model reproduces a decaying central peak; it has no oscillations (exponent 1/2), and the version with oscillations (exponent 2) lies 2 to 3 times above the data. The step at 55 Oe is not reproduced; Eq. 54 as printed is zero at H = 0 and grows with H, so it is not what is plotted; Eq. 45 is stated for H < H1 and used up to 200 Oe with H1 = 15 Oe.

## 4. Minor and cosmetic points

- A-01, A-02: reproducibility and the 2800 K/s cooling rate are asserted; the anneal time is 1-2 h on p. 6 and 48 h on p. 33; constants are mislabelled; Table 1 masses and volumes give densities of 22.5 and 26 g/cm³.
- A-04: "nanometric" grains are about 1 μm or more.
- A-06, A-07, A-08: the Nb "cocoon" migration, Cu dissolved in Nb as the cause of the T_c depression, and the threshold at x = 10 are asserted without data.
- B-03: 8.2 K is a resistive onset; B-04: the stated monotonic trend of χ' with field does not hold across Figs 3-6 (read from the plots); B-05, B-06: fields are given to five figures with no criterion, and the intergranular fields change from 3.61 and 15 Oe to 99.93 Oe between figures; B-07: the claim that the moment is entirely due to coupling ignores grain shielding; B-08: the phase diagram conflicts with the raw curves.
- C-01 to C-07: ξ0 recomputes to 169 nm, not 122 nm; ξ from 15 kOe recomputes to 148 Å (129 Å with the temperature factor), not 187.5 Å; the "21 Å" is 210 Å; κ = 2.86 is 2 to 4 times that of pure Nb, not "very small differences" (C-006); the London λ recomputes to 532 Å, not 600 Å; Eq. 5 gives 2.0 eV, not 1.0 eV, and does not address defects, which the paper elsewhere says depress T_c.
- D-01 to D-05: the field calibration data are not supplied and no calibration is described for the low-field magnetic runs; Figs 14-15 are not like-for-like across angles; the J_c values do not follow from the plotted currents (406 A/cm² would need 0.81 A, the plot reaches 0.18 A); ρ = 1e-24 Ω cm is a literature bound, and Eq. 20 contains a geometry error (5e-23 Ω as printed, 2e-22 Ω with the stated sample); the temperature law in D-04 is asserted.
- E-10 to E-12, E-14, F-02: the temperatures used for E_J are mislabelled; the "typical" R/λ has no source; the novelty claim has no survey; the model's quantitative claim has no fit behind it.
- Labelling and form: Fig. 12 is labelled Cu20 in the panel and Cu10 in the caption; Eq. 61 gives the unit as m for a value in cm; units of the χ axes are missing; the paper contains placeholders ("Ref. [XX]" at least eight times, figures 19, 20, 21, 25, 26 and graphs 15, 25 that are absent), a note in Portuguese to a co-author under "SUPPLEMENTARY MATERIAL", and Portuguese text in figures.

## 5. Concerns raised at intake

Not applicable: standard review with no concerns given.

## 6. References

- **[23] Rosenblatt et al. (item e, Raboutou, Peyral, Rosenblatt):** supports in part. The abstract says the model reproduces the critical-current peak at H = 0 (C-001); it does not mention oscillations. The equations could not be checked. The paper's page and author order differ from the record.
- **[24] Roberge and Fihey:** supports in part. The abstract states a different mechanism for superconductivity in Cu-Nb alloys (percolating Nb chains; proximity effect of little contribution) (C-002), relevant to B-02.
- **[34] Wen et al.:** supports in part. Two transitions in cuprate crystals, with the high-temperature one shifting very slowly with field (C-003).
- **[47] Bean and Livingston:** does not support what it is cited for (the Bean critical-state model); its abstract concerns the surface barrier (C-004). The critical-state papers are the 1962 and 1964 papers of Bean (record only, C-005).
- **[18] Kulkarni et al.:** by title and journal a fuel-cell paper, a topic mismatch with the statements it is cited for (C-009, record only). The paper also writes "Shown in Ref. [18]" under SEM images.
- **[1] Onnes, [16] de Almeida et al., [36] Deutscher and de Gennes:** could not be read (C-011, C-012, C-013). [16] is the paper's only support for the microstructure.
- **[22]** is never cited in the text. **Not cited:** Parab et al. (2017), the closest prior work on Nb-Cu nanocomposites with two resistive transitions (C-008).
- Records of 26 references returned matches on author, year and title; this checks the record only.

## 7. Methods

Eight topics (05_methods.md). Sample preparation and microstructure: gap (inconsistent description and numbers, no images). dc and ac magnetization: partly sound (raw curves shown) with gaps in units, phase-diagram consistency and read-off rules. Field calibration: gap (data not supplied). Transport and critical current: gap (J_c does not follow from plotted I_c; Figs 17 and 18 disagree). The I_c(H) measurement: gap (no error bars, repeats or artefact controls). Model fit: gap (free inputs, exponent changed, printed equations differ from plotted curves). Derived quantities: gap (several do not recompute; Nb parameters away from the ultrapure benchmark, C-006, C-007). Consistency, availability and version state: gap (key figures absent). All 33 checklist items are answered in the close-out table; none was found to comply fully.

## 8. What would settle the open questions

The smallest set that would resolve the three Critical findings is items 1, 2 and 3.

1. I_c(H) at 4 K and at least one other temperature, repeated in both field directions, with error bars, a stated voltage criterion and the fitted period with its uncertainty (E-02, E-12).
2. The period against a controlled variable: field orientation, strip width, or samples with a different grain spacing, with one consistent explanation of what sets it (E-03, E-13).
3. A measurement or calculation that bears on quantum fluctuations (E_C against E_J, resistance saturation), or removal of the term (F-01).
4. R(T) at several currents and fields on the sample that shows the magnetic double transition (B-01, B-02).
5. SEM images with grain-size and nearest-neighbour histograms for the measured strips, and the retained Nb content (A-03, A-05, A-09, A-06).
6. Junction-level evidence: temperature dependence of I_c of the weak-link response (E-06).
7. A fit of the model with free parameters, uncertainties and residuals, and the printed equations checked against the plotted curves (E-05, E-07 to E-09).
8. The raw M(H) loops with a stated read-off rule, axis units for the χ curves, and the calibration data (B-04 to B-06, D-01).
9. Corrected derived values (C-01 to C-07, D-05) with inputs and sources stated.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Magnetization and transport reveal a double transition that depends on field and current | established in part (magnetization yes; transport and current dependence no) |
| B-02: T_c(H) intragranular and a lower T_cJ(H) from Josephson coupling through Cu | established in part (two steps shown; assignment untested) |
| E-02: small oscillations of period 24 Oe | not established (figure absent in v2; weak and unreplicated in v1) |
| E-03: attributed to quantum interference between coupled grains | not established |
| E-06: supporting a 3D Josephson junction array in a Cu matrix | established in part (granular, weakly coupled response; array not shown) |
| F-01: quantum fluctuation properties of 3D arrays of nanometric Nb junctions | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reproducible preparation route | 2 | Unsupported | Minor | High |
| A-02 | Cooling rate of about 2800 K/s | 1 | Unsupported | Minor | Medium |
| A-03 | Mean Nb precipitate size of 1.0475 μm | 1 | Contradicted | Major | Medium |
| A-04 | "Nanometric" Nb junctions | 1 | Contradicted | Minor | Medium |
| A-05 | Very good regularity of grain spacing | 2 | Unsupported | Major | Medium |
| A-06 | Nb migration out of the melt controls granularity | 2 | Unsupported | Minor | Medium |
| A-07 | Cu dissolved in Nb explains the lower T_c | 2 | Unsupported | Minor | Medium |
| A-08 | Granularity differs from nominal composition below x = 10 | 2 | Unsupported | Minor | Medium |
| A-09 | Mean grain spacing of 1.20 μm | 1 | Contradicted | Major | Medium |
| B-01 | Magnetization and transport reveal a double transition that depends on field and current | 2 | Partially Supported | Major | High |
| B-02 | The lower transition is Josephson coupling between grains through Cu | 2 | Partially Supported | Major | Medium |
| B-03 | Bulk critical temperature of 8.2 K | 1 | Partially Supported | Minor | Medium |
| B-04 | The real susceptibility becomes less diamagnetic as the field rises | 1 | Contradicted | Minor | Medium |
| B-05 | H_c1 = 400.03 Oe and H_c2 = 15 kOe for the grains | 1 | Partially Supported | Minor | Medium |
| B-06 | H_c1J = 99.93 Oe and H_c2J = 199.25 Oe | 1 | Partially Supported | Minor | Medium |
| B-07 | In H_c1J to H_c2J the magnetization is completely due to grain coupling | 2 | Unsupported | Minor | Medium |
| B-08 | Well-defined T_cJ in ZFC below 200 Oe | 1 | Partially Supported | Minor | Medium |
| B-09 | The response combines bulk Nb and weakly coupled grains | 1 | Supported | none | Medium |
| C-01 | BCS coherence length of 1220 Å | 1 | Contradicted | Minor | High |
| C-02 | "21 Å" difference | 1 | Contradicted | Cosmetic | High |
| C-03 | ξ(T = 2 K) = 187.5 Å from H_c2 = 15 kOe | 1 | Contradicted | Minor | High |
| C-04 | ξ_J(2 K) = 1248 Å from H_c2J | 1 | Partially Supported | Minor | Medium |
| C-05 | λ0 = 535 Å as the mean of 600 Å and a tabulated value | 1 | Partially Supported | Minor | Medium |
| C-06 | Very small differences from pure Nb | 1 | Contradicted | Minor | High |
| C-07 | Defects have no impact whatsoever on the superconductivity | 2 | Contradicted | Minor | Medium |
| D-01 | Micro-Hall sensor used to calibrate the applied field | 1 | Partially Supported | Minor | Medium |
| D-02 | No evidence of granular anisotropy in magnetotransport | 1 | Partially Supported | Minor | Medium |
| D-03 | J_c from Figs 17-18 for the two samples | 1 | Contradicted | Minor | Medium |
| D-04 | Low-temperature resistivity is cubic by Debye theory, not linear by Maxwell | 1 | Unsupported | Minor | Medium |
| D-05 | Resistivity near 1e-24 Ω cm | 1 | Contradicted | Minor | High |
| D-06 | Normal-state resistance of 1.56e-4 Ω | 1 | Supported | none | Medium |
| E-01 | Central maximum at low field followed by a long tail | 1 | Partially Supported | Minor | Medium |
| E-02 | Small oscillations of period ΔH ≈ 24 Oe | 3 | Unsupported | Critical | Medium |
| E-03 | Attributed to quantum interference between coupled grains | 3 | Unsupported | Critical | Medium |
| E-04 | Flux gradients destroy phase coherence and suppress the oscillations at higher field | 2 | Unsupported | Minor | Medium |
| E-05 | Described by an effective-medium theory | 2 | Partially Supported | Major | Medium |
| E-06 | Supporting a three-dimensional Josephson junction array in a Cu matrix | 2 | Partially Supported | Major | Medium |
| E-07 | Magnetic and transport results related without any change or adjustment | 2 | Contradicted | Major | High |
| E-08 | The adjustment through Eq. 55 satisfactorily follows the data | 2 | Partially Supported | Major | Medium |
| E-09 | The exponent-2 curve gives a clearer idea of the agreement | 2 | Contradicted | Major | Medium |
| E-10 | E_J estimated as k_B T | 1 | Partially Supported | Minor | Medium |
| E-11 | R/λ ≈ 1.5 is typical for granular superconductors | 1 | Unsupported | Minor | Medium |
| E-12 | Oscillations dampen completely exactly at H_c2J | 2 | Unsupported | Minor | Medium |
| E-13 | Excellent agreement of the interference distance with SEM | 3 | Unsupported | Major | Medium |
| E-14 | Unprecedented for this type of arrangement | 3 | Unsupported | Minor | Medium |
| F-01 | Quantum fluctuation properties of 3D arrays of nanometric Nb Josephson junctions | 3 | Unsupported | Critical | High |
| F-03 | The paper investigates superconducting behaviour and phase coherence | 1 | Supported | none | Medium |
| F-02 | The model explains the results quantitatively and qualitatively | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Raboutou, P. Peyral, J. Rosenblatt, Critical currents and penetration depth of a randomly oriented three-dimensional assembly of point contacts, AIP Conf. Proc. 58, 272 (1980) (the paper's ref. [23], item e) | abstract | confirmed |
| C-002 | R. Roberge, J. L. Fihey, Origin of superconductivity in copper niobium alloys, J. Appl. Phys. 48, 1327 (1977) (the paper's ref. [24]) | abstract | confirmed |
| C-003 | H. H. Wen, H. P. Yang, S. L. Li, Z. X. Zhao, Josephson-coupling origin for the upward curvature of the pseudo-upper-critical field in Bi2Sr2-xLaxCuO6+d crystals, Phys. Rev. Lett. 82, 410 (1999) (the paper's ref. [34]) | abstract | confirmed |
| C-004 | C. P. Bean, J. D. Livingston, Surface barrier in type-II superconductors, Phys. Rev. Lett. 12, 14 (1964) (the paper's ref. [47]) | abstract | confirmed |
| C-005 | C. P. Bean, Magnetization of hard superconductors, Phys. Rev. Lett. 8, 250 (1962) | metadata | unverified |
| C-006 | N. E. Alekseevskiy, V. I. Nizhankovskiy, K.-H. Bertel, Superconducting properties of ultrapure niobium, arXiv:2506.01330 (2025) | full_text | confirmed |
| C-007 | R. M. L. McFadden et al., Niobium's intrinsic coherence length and penetration depth revisited using low-energy muon spin spectroscopy and secondary-ion mass spectrometry, Phys. Rev. B (2026) | abstract | confirmed |
| C-008 | P. Parab, V. C. Bagwe, B. A. Chalke, H. Muthurajan, P. Raychaudhuri, Superconductivity in immiscible Nb-Cu nanocomposite films, Supercond. Sci. Technol. (2017) | abstract | confirmed |
| C-009 | A. Kulkarni, F. T. Ciacchi, S. Giddey, C. Munnings et al., Mixed ionic electronic conducting perovskite anode for direct carbon fuel cells, Int. J. Hydrogen Energy 37, 19092 (2012) (the paper's ref. [18]) | metadata | unverified |
| C-010 | R. Fazio, H. van der Zant, Quantum phase transitions and vortex dynamics in superconducting networks, Phys. Rep. 355, 235 (2001) | metadata | unverified |
| C-011 | H. Kamerlingh Onnes, Leiden communications (1911, 1922) (the paper's ref. [1]) | none | unverified |
| C-012 | R. L. de Almeida, J. A. Aguiar, C. A. C. Passos, Investigating the cocoon effect in niobium-copper alloy: metallic nano-precipitate distribution and niobium migration (2024) (the paper's ref. [16]) | metadata | unverified |
| C-013 | G. Deutscher, P. G. de Gennes, Proximity effects, in Superconductivity, ed. R. D. Parks (Marcel Dekker, 1969) (the paper's ref. [36]) | none | unverified |

## Appendix C: Limits of this review

- **Missing from v2 and not supplied:** the I_c(H) figure ("Ref. [XX]", "figure 26"), the Cu20wt%Nb phase diagram, SEM images and grain statistics, figures 19, 20, 21, 25, and graphs 15 and 25, the field-calibration data, EDS/EDX data, and data for x = 3, 5, 15. No supplementary material was supplied (the section so headed holds a note to a co-author).
- **Earlier version (v1, 42 pages):** I used it for the oscillation figure (Fig. 26), the SEM micrographs and the Cu20wt%Nb phase diagram. Values read from its figures were read by eye from rendered pages and are approximate. For v2 alone, the claims that rest on them (E-01 to E-14, A-03, A-05, A-09) would be Cannot Evaluate; I judged them on v1 because it is the same paper's earlier version and its figure is the one the v2 text describes. I did not compare other v1 figures with v2.
- **Figures read by eye:** values read from plots (the χ' magnitudes of Figs 3-6, the I_c values of Figs 17-18, the transition temperatures) are approximate; the claims that rest on them (B-04, D-03) carry Medium confidence.
- **Sources not opened or not reachable:** [1], [36] (no record or text), [16] (SSRN page unreachable, metadata only), [18] (title only), Bean 1962, Fazio and van der Zant (records only). The equations of [23] could not be checked against its full text. Several other abstracts were read through the OpenAlex record only.
- **Recall:** the statements that the low-temperature electron-phonon resistivity of a normal metal follows a T^5 law, and that T_c, H_c1 and J_c of Nb depend on interstitials, dislocations and grain boundaries, are recalled general knowledge and are marked as such in D-04 and C-07; neither supports a Contradicted or Critical verdict.
- **Method limits:** a single agent ran all phases, with no sub-agent or fresh-context check (see 07_verification.md); no person checked the review.
