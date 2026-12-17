# Review of "Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device"

| | |
|---|---|
| Paper | arXiv:2611.34812, v1 (25 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-17; no ancillary files) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6); Sonnet 5.5 (claude-sonnet-5-5), effort high, separate agent (phase 7) |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial (Phase 7: all sources the review's verdicts rest on were opened and confirmed; [10], [11] and [13] were checked as records only) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Phase 7 (verification) was done by a separate agent that had not seen the reasoning behind the review; its log is in 07_verification.md. Sources are marked in Appendix B.

## 1. Summary

The paper re-analyses published measurements from one fluctuator (a two-level fluctuator, TLF) in one Si/SiGe device [15]: the shift it causes in a sensing dot and its detuning lever arms to five gates. It searches a grid of point-dipole configurations in an electrostatic model and keeps those whose simulated values overlap all six experimental intervals. It reports a surviving cluster of 1 x 31 x 4 nm inside the 15 nm ALD aluminium oxide (z 6 to 10 nm), vertical orientation, dipole 3 to 4 eÅ. The inputs are reproduced faithfully from [15], and the figures show that the sensor shift alone leaves a large volume and the lever arms do most of the constraining. What is not established is that the model-based search recovers the real position: the simulated device is not checked against any measured quantity, the uncertainty allowed covers only permittivity, sensor electron count and mesh error, the synthetic tests use the same simulator that does the inversion, and the search excludes layer interfaces, tilted dipoles and dipoles under 1 eÅ. The result is stated more strongly than that supports ("determine", "identifying the material"), and the 3 to 4 eÅ magnitude is about twice the largest dipole in the source the paper cites for its search range [18]. The most important single reason: all the position information passes through an unvalidated model whose systematic error is not included in the reported region.

**In plain language.** A tiny fluctuating defect in a quantum chip adds noise to qubits. The authors combine earlier measurements of how this defect reacts to six electrical signals with a computer model of the chip, to ask where in the chip a defect could sit that would give all six readings. They find a small set of places in the insulating aluminium-oxide layer. The work is careful about what it takes from the earlier paper, but the computer model is never checked against the real chip, and only simple tests with the same model are shown. So the finding is best read as "in this model, the defect fits only in the oxide", not yet as a measured location.

## 2. What the paper establishes

- The five lever arms and their 95% bounds quoted from [15] match its Table I exactly (B-03, High).
- In the paper's own simulations, the sensor shift alone leaves a large volume and nearly all dipoles, and the detuning lever arms do most of the localizing (C-06, C-07, Figs. 2, 8).
- Among axis-aligned dipoles in 1 eÅ steps and the searched window, only vertical 3 and 4 eÅ configurations pass the six-observable rule, and the accepted cluster lies at 6 to 10 nm depth (Fig. 8, Fig. 2c; this is the narrower form of C-02 to C-04).
- A full-charge trap at the tested locations under P would shift the sensor by at least 2.4 mV against the measured 200 uV, a margin of 12 or more (F-01, F-02; Medium confidence).
- The search and the acceptance rule recover synthetic positions wherever the truth is marked (four cases, Fig. 7), with precision depending on orientation and assumed uncertainty (D-02).
- Background statements and citations to [2], [3], [9], [14] and [16] are supported at the depth I read them (G-01 to G-05).
- The paper states its own limits in places: the generality of the approach and further validation (Conclusion), and that vertical TLFs are localized best.

## 3. Main problems

No finding is rated Critical: a narrower form of every headline claim stands.

### 3.1 Critical

None.

### 3.2 Major

**The simulated device is not validated and its geometry is not specified (A-01, A-05, E-03; headline claims C-01 to C-05 depend on it).** Layer thicknesses agree with [15]'s Si cap and oxide, but the simulated gate voltages, gate thickness and overlaps, other permittivities and fixed charge are not given, and no simulated quantity (for example alpha_P, which is measured to be 0.053 eV/V) is compared with a measured one (p. 2, Fig. 1). [15]'s device has overlapping aluminium gate layers with a thermally formed oxide between them, and the reported cluster lies about 3 nm from a gate-P edge (Fig. 2d). The only convergence test is at a plane 1 nm above the quantum well, and the sensitivity linecut passes through the sensing dot, not the reported region (App. B, Fig. 6). Resolving this needs the simulated and measured alpha_P and lever arms side by side and the search re-run with the real gate stack.

**The region and the oxide assignment are stated as determinations but are model-conditioned (C-02, C-03, C-05, E-01, E-02).** The acceptance rule intersects six intervals and states no confidence level for the result; the "95%" belongs to each input. The intervals come from one fit in [15] with a chi-squared threshold set for 12 parameters, so the net confidence is neither 95% nor stated. The quoted extents (1, 31, 4 nm) are grid differences on a 1 nm grid. The search excludes interfaces between layers, so interface and gate-edge hosts cannot be found, and it covers three axis-aligned orientations and a lateral window of 190 x 140 nm. The real region (1 x 31 x 4 nm) is tighter in z than the paper's own synthetic case with comparable lever-arm uncertainty (Fig. 3b, z 5 to 79 nm); the paper does not explain why. The oxide assignment is plausible but "determine" and "identifying the material" are not shown. Resolving this needs recovery statistics from many synthetic trials with perturbed models and noise, and a search including interface sites.

**The experimental inputs lack uncertainties and carry model systematics (B-01, B-02, B-04, C-08).** The gate-referred shift (about 200 uV, p. 7) and alpha_P (0.053 eV/V, p. 3) have no stated uncertainty, and the interval used for the shift in matching is not given. [15] reports the shift as "approximately 200 uV", notes it varies with measurement settings, and does not (in the text I read) give alpha_P. The lever arms come from a model with sensor heating, a tunnel coupling whose bound reaches zero, and tuning offsets; [15] describes the full rate model's fit as "relatively poor". The five lever arms are one correlated fit, and three of them (T1, S, SS2) are consistent with zero, so "independent constraints" overstates what they add. Fig. 8 shows the five lever arms alone already leave only vertical configurations at 3, 4 and 6 eÅ, and the shift is what removes 6 eÅ (and, with Fig. 2(b) and 2(c), narrows the region to z = 6 to 10 nm). Resolving this needs the shift and alpha_P with uncertainties and a re-run with the lever-arm covariance and temperature systematics.

**The 3 to 4 eÅ dipole magnitude is not placed against measured dipoles (A-04, C-04).** The paper says 1 to 10 eÅ is "consistent with what has been measured experimentally [18]". [18], which I read in full, reports mean dipoles of 0.54 eÅ (polycrystalline) and 0.96 eÅ (amorphous) with a maximum near 1.8 eÅ for the polycrystalline film and 10% of amorphous TLSs above it. The result is about twice that value, and the lower end of the searched range is above most measured values. This is a different system (superconducting-circuit alumina), and the effective dipole of a TLF in the model could differ from a bare charge hop, but the paper does not discuss it. Resolving this needs a comparison with measured dipoles and a search including values under 1 eÅ.

**The validation does not test robustness (D-01, D-05).** Five synthetic TLFs, generated by the same simulator used for the inversion, with no model mismatch or noise, and no coverage statistics; the true position of the circled case in Fig. 3 is not marked. Horizontal TLFs are localized only to tens of nm or worse (Fig. 7a, c, d), so "applicability across ... orientations" and the abstract's "route to determining which materials and interfaces host" fluctuators (G-06) are shown for vertical cases only, and one real TLF in one device with no independent check. Resolving this needs perturbed-model, noisy, many-trial tests.

**"Readily accessible" measurements (G-07).** The inputs are those of one detailed study: gate-by-gate time-resolved reflectometry at 60 Hz, hidden Markov analysis and a heating-dependent temperature model, for a TLF that switched in the measurable range [15]. [15] describes accurate TLF temperature measurement as a challenge and a prerequisite for triangulation.

## 4. Minor and cosmetic points

- Tuning of the simulation (1, 0, 18 electrons) is asserted; voltages and what "consistency with experiment" means are not given (A-02, Minor).
- The explanation that localization is better for vertical TLFs because of larger lever arms is not shown; the cases differ in position and magnitude (D-03, Minor).
- "Much more likely that a vertically oriented fluctuator is measured" uses a 20 uV threshold, not the measured 200 uV, and no prior (D-04, Minor).
- The outlook sentence "our results establish a framework" is stronger than one worked case; nothing else depends on it (G-08, Minor).
- Fig. 7's caption and Appendix D refer to "Fig. 6(a)" and "Fig. 6(b)" where Fig. 3(a) is meant (Cosmetic).
- The formula for the gate-referred shift has "e alpha_P" with alpha_P in eV/V (Cosmetic).
- References [19] to [36] are listed but not cited in the text; no data or code statement (Cosmetic and availability).
- "3 to 4 eÅ" in the abstract suggests a range; the search had two grid values (Cosmetic).
- Fig. 8 excludes 5 eÅ while keeping 4 and 6 eÅ for the detuning-only constraint; not commented on.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[15] (read in full, with its supplement): lever arms and bounds reproduced exactly; the source describes them as fit parameters with caveats, gives the shift as approximate, and I did not find alpha_P in it. Supports in part. [18] (read in full): supports in part; measured dipoles are mostly below the searched range, and the result is about twice the largest. [3] and [14] (read in the relevant passages): support what they are cited for. [16], [2], [9] and [17] were read at abstract level and are consistent with their use. References [10], [11], [13] were checked as records only. [9] has a correction notice and [6] an erratum on Crossref; neither bears on a claim here. The record check found no mismatches.

## 7. Methods

Sound: the lever arms and quoted bounds are faithfully reproduced; the search is deterministic and described; the charge-trap exclusion has a large margin; the paper is open about needing further validation. Gaps: unvalidated and incompletely specified model; numerics tested away from the reported region; acceptance rule without a stated confidence; budget covering three inputs along one linecut; exact-model synthetic tests; search excluding interfaces, tilted dipoles and weak dipoles; no data or code statement. Details are in 05_methods.md.

## 8. What would settle the open questions

Smallest set for the central findings (A-01, C-02, C-03, C-05):
1. Simulated versus measured alpha_P and gate lever arms, with the full gate stack of [15] (overlapping layers, thermal oxide) in the model.
2. A re-run of the search including interface sites, tilted dipoles and values under 1 eÅ, with the sensor-shift uncertainty and the lever-arm systematics (temperature, tuning offsets, covariance) in the acceptance rule.
3. Synthetic trials with perturbed model parameters and noise, reporting the fraction in which the truth lies in the region, at the real data's uncertainty.

Further: the shift and alpha_P with uncertainties; a comparison of 3 to 4 eÅ with measured dipoles in comparable dielectrics; the same analysis on a second TLF or a device with a known defect position; a data and code statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: a triangulation method is demonstrated | established in part (idealised self-test; no model-error test or known real position) |
| C-02: the TLF is in the ALD aluminum oxide | established in part (within the modelled class) |
| C-03: region 1 x 31 x 4 nm | established in part (grid-point set, no stated confidence) |
| C-04: vertical, 3 to 4 eÅ | established in part (only among axis-aligned, 1 eÅ steps; magnitude above measured dipoles) |
| C-05: bulk of ALD oxide, identifying the host material | established in part (interfaces not searched; no independent check) |
| G-06: a route to identifying host materials and interfaces | established in part (one TLF; interfaces excluded; horizontal TLFs poorly localized) |
| G-07: measurements readily accessible | established in part (asserted; [15] describes them as demanding) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Simulated the exact device (Schrodinger-Poisson) | 2 | Partially Supported | Major | Medium |
| A-02 | Tuning: 1, 0, 18 electrons | 1 | Partially Supported | Minor | Medium |
| A-03 | TLF as point charge hopping between two sites | 1 | Supported | none | Medium |
| A-04 | Dipole range 1 to 10 eÅ consistent with [18] | 2 | Partially Supported | Major | Medium |
| A-05 | Meshing and interpolation keep needed accuracy | 2 | Partially Supported | Major | Medium |
| B-01 | alpha_P = 0.053 eV/V | 1 | Partially Supported | Major | Low |
| B-02 | Measured gate-referred shift of 200 uV | 1 | Partially Supported | Major | Medium |
| B-03 | Detuning lever arms and 95% bounds from [15] | 1 | Supported | none | High |
| B-04 | Lever arms from detailed balance and linear fit | 2 | Partially Supported | Major | Medium |
| C-01 | Spatial triangulation method demonstrated | 2 | Partially Supported | Major | Medium |
| C-02 | TLF is in the ALD aluminum oxide | 2 | Partially Supported | Major | Medium |
| C-03 | Region 1 x 31 x 4 nm (x -157..-156, y 230..261, z 6..10) | 2 | Partially Supported | Major | Medium |
| C-04 | Vertical, 3 to 4 eÅ | 2 | Partially Supported | Major | Medium |
| C-05 | Bulk of ALD oxide; identifies host material | 2 | Partially Supported | Major | Medium |
| C-06 | Shift alone does not constrain position | 1 | Supported | none | High |
| C-07 | Detuning lever arms critical to localizing | 1 | Supported | none | Medium |
| C-08 | Lever arms are independent constraints | 2 | Partially Supported | Major | Medium |
| D-01 | Synthetic fluctuators test robustness | 2 | Partially Supported | Major | Medium |
| D-02 | Tighter uncertainties improve synthetic localization | 1 | Supported | none | Medium |
| D-03 | Localization more effective for vertical TLFs (mechanism) | 2 | Partially Supported | Minor | Medium |
| D-04 | Vertical TLF much more likely to be measured | 2 | Partially Supported | Minor | Medium |
| D-05 | Applicability across positions, dipoles, orientations | 2 | Partially Supported | Major | Medium |
| E-01 | Interval-overlap acceptance rule | 2 | Partially Supported | Major | Medium |
| E-02 | Configurations consistent within 95% confidence | 2 | Partially Supported | Major | Medium |
| E-03 | Uncertainty budget along one linecut | 2 | Partially Supported | Major | Medium |
| F-01 | Simulated charge traps shift at least 2.4 mV | 2 | Supported | none | Medium |
| F-02 | Measurements rule out charge-trap model | 2 | Supported | none | Medium |
| G-01 | Background: charge noise limits fidelity | 1 | Supported | none | Medium |
| G-02 | Earlier localization attempts | 1 | Supported | none | Medium |
| G-03 | Location estimates depend on assumptions [3] | 1 | Supported | none | High |
| G-04 | Electrostatic triangulation of donors [14] | 1 | Supported | none | High |
| G-05 | Charge noise vs dielectric thickness, well thickness | 1 | Supported | none | Medium |
| G-06 | Route to determining host materials and interfaces | 2 | Partially Supported | Major | Medium |
| G-07 | Measurements readily accessible | 2 | Partially Supported | Major | Medium |
| G-08 | Framework for quantum dots as local probes | 2 | Partially Supported | Minor | Medium |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [15] F. Ye et al., Phys. Rev. B 110, 235305 (2024); arXiv:2401.14541v2 | full_text | confirmed |
| C-002 | [18] C.-C. Hung et al., Phys. Rev. Applied 17, 034025 (2022); arXiv:2107.04131v3 | full_text | confirmed |
| C-003 | [3] J. S. Rojas-Arias et al., Phys. Rev. Lett. 136, 027001 (2026); arXiv:2505.05875v2 | full_text | confirmed |
| C-004 | [14] S. Asaad et al., Nature 579, 205 (2020); arXiv:1906.01086v1 | full_text | confirmed |
| C-005 | [16] M. Kepa et al., Appl. Phys. Lett. 123, 034005 (2023); arXiv:2303.13968v2 | abstract | confirmed |
| C-006 | [2] E. J. Connors et al., Phys. Rev. B 100, 165305 (2019); arXiv:1907.07549v3 | abstract | confirmed |
| C-007 | [9] B. Paquelet Wuetz et al., Nat. Commun. 14, 1385 (2023); arXiv:2209.07242v1 | abstract | confirmed |
| C-008 | [17] B. Sarabi et al., Phys. Rev. Lett. 116, 167002 (2016); arXiv:1501.05865v3 | abstract | confirmed |
| C-009 | [10] J. B. Varley et al., ACS Appl. Mater. Interfaces 15, 43111 (2023) | metadata | unverified |
| C-010 | [11] W.-C. Hua et al., IEEE Electron Device Lett. 26, 667 (2005) | metadata | unverified |
| C-011 | [13] E. Simoen et al., IEEE Trans. Electron Devices 53, 1039 (2006) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material accompanies the paper; the Appendices A to E are in the PDF. The experimental inputs were taken from [15], which I opened; I did not find the value of alpha_P (0.053 eV/V) in the text of [15] or its supplement, and did not open the processed data archive.
- I could not rerun the simulations or the search; every judgement about the model is from the paper's text and figures. Values read from plots (Figs. 2 to 8) carry the uncertainty of plot reading, stated where used.
- [16], [2], [9] and [17] were read at abstract level only; [10], [11], [13] as records only; [1], [4] to [8], [12], [19] to [36] were not opened (records of [1], [2], [4] to [9], [14] to [18], [22] checked). The remark on inverse-problem tests with the generating model (D-01) is recalled, not from a source I opened.
- The figures are small in the PDF; positions and counts read from them (for example in Figs. 3 and 7) are approximate.
- Phase 7 was done by a separate agent. Sources [10], [11] and [13] remain unverified beyond their records, and the statement in C-02 and C-05 that their titles point to semiconductor-side defects rests on them; no verdict depends on it.
