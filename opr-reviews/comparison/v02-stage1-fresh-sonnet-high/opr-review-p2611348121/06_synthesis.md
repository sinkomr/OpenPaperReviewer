# Review of "Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device"

| | |
|---|---|
| Paper | arXiv:2611.34812, version v1 (25 Nov 2026) |
| Notices on the paper | none found (the arXiv abstract page was opened on 2026-12-17; no correction, expression of concern or retraction, no ancillary files) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 3f77e34), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial. Nine cited sources and two literature benchmarks were opened and confirmed (C-001 to C-009, C-011, C-012). Two benchmarks for ad hoc checklist items could not be opened (C-010, Oberkampf and Trucano; C-013, JCGM 101) and two correction notices were seen only as records (C-014, C-015). The checklist judgements on forward-model validation (P-22) and on the coverage of the acceptance region (P-25) rest on the unopened benchmarks and are marked as unverified judgement. The whole method was run in one agent, so Phase 7 was not done in a fresh context (see Appendix C).

## 1. Summary

The paper combines five gate-to-fluctuator detuning lever arms and one sensor-dot chemical-potential shift for a single charge fluctuator in a Si/SiGe device (data from Ye et al. [15]) with a high-resolution electrostatic simulation. It reports that, among 1 nm grid positions, three axis-aligned orientations and 1 to 10 Å displacements, only a vertical dipole of 3 to 4 eÅ inside a 1 nm by 31 nm by 4 nm region at depth 6 to 10 nm survives, and concludes that the fluctuator sits in the bulk of the ALD aluminum oxide. What holds: the experimental inputs are reproduced faithfully from [15], the sensor shift alone cannot localize a fluctuator while the lever arms can, the charge-trap alternative in Appendix A is excluded by a factor of about 12 within its stated scope, and the procedure is explicit and new. What does not hold as written: the localization is the surviving set of one unvalidated forward model, with an incomplete uncertainty budget, an unstated tolerance on the sensor shift (which decides the final dipole range), an acceptance rule with no stated coverage, and validation only against the same simulator. The oxide assignment also rests on a search that excluded interfaces and gate-side material. The most important reason is that no step shows that the region contains the real fluctuator at the stated precision; the paper itself says deliberately positioned defects could provide further validation. No headline claim is judged Critical, because a narrower, model-conditional form of each stands.

**In plain language.** Researchers watched one defect that flips between two charge states next to a silicon spin-qubit device, and asked where it sits. They computed, for many possible positions and strengths, how such a defect would affect each gate and a nearby charge sensor, and kept the positions whose effects matched the earlier measurements. The surviving positions lie inside the insulating aluminum oxide on top of the chip. The matching and the computer model are sensible, but the paper does not show that the model is accurate to the nanometre, nor test whether a defect at a layer boundary or in the metal gates would have given the same answer, so the exact position and the material remain a well-motivated hypothesis rather than a measured fact.

## 2. What the paper establishes

- The experimental inputs are as reported in [15]: the five detuning lever arms and their 95% bounds match Table I of [15] (A-04). Three of the five intervals include zero, so those gates give upper bounds.
- The chemical-potential shift alone cannot fix position, orientation and magnitude, and the detuning lever arms are what make a localization possible (C-01, C-02, Fig. 2 and Fig. 8). The progressive-constraint chart (Fig. 8) is a transparent way to show this.
- The modelling choices are standard and clearly stated: a point charge moving between two close sites, as in [16] and [17] (B-01); a finite-difference detuning lever arm (B-03); an excluded potential to account for screening (B-04); a search centred on the most strongly coupled gate (B-02).
- The simulated gate-referred shift for a charge trap that exchanges an electron with a gate or reservoir at the three tested depths is at least 2.4 mV, about 12 times the measured shift of about 200 µV, so that trap model is excluded within its stated scope (E-01, E-02).
- The context statements cite sources that say what they are cited for (F-01 to F-05).
- Within the model, the surviving configurations satisfy all six interval-overlap tests (C-03, C-04, narrower forms): a vertical dipole of 3 or 4 eÅ at x = -157 to -156 nm, y = 230 to 261 nm, z = 6 to 10 nm, which is in the depth range of the oxide.

## 3. Main problems

### 3.1 Critical

None. Each headline claim that does not stand as written has a narrower form that stands (the model-conditional statement above), so the rubric rule gives Major.

### 3.2 Major

**M-1. The region is the surviving set of one forward model; its physical accuracy is not shown (C-03, C-04, C-07; A-01, B-05, B-06, B-07).** The geometry is called "exact" but no simulated quantity is compared with a measurement of the device (A-01); the quoted α_P cannot be traced and the sensor occupation is an estimate (A-02, A-03). The uncertainty budget varies only the oxide permittivity (8 against 10) and the sensor-dot electron number along one linecut, adds a mesh test, and has no combination rule; gate-stack geometry, other permittivities, interpolation error and the thermal model behind the lever arms are not varied (B-06, B-05). The acceptance rule matches each observable to its own interval, so the final region has no stated coverage (B-07). The 1 nm x extent is one grid step and the 3 to 4 eÅ range is the 1 Å dipole step. Evidence: Simulation Framework p. 2 to 3, Appendices B and C (p. 7 to 8), Fig. 6; C-001, C-011 (abstract). What would resolve it: a validated simulation with a full budget and the region recomputed with a joint treatment and the tolerance dependence.

**M-2. The sensor-shift constraint has no stated value, uncertainty or tolerance, yet it decides the final dipole range (A-05, C-04).** Only "200 µV [15]" appears, in Appendix A. [15] gives "approximately 200 µV" without an uncertainty, and describes amplitude variation with sensor-peak slope, temperature and aliasing. In Fig. 8 this observable removes the 6 eÅ solution that survives the five lever arms. What would resolve it: the measured value with its uncertainty and the region as a function of the tolerance.

**M-3. "within the bulk of the atomic layer deposited aluminum oxide" was not tested against interface or gate-side hosts (C-05, C-06, F-06).** The search excludes "the interfaces between layers" and begins at z = 0, so it cannot return an interface site or a site in the overlapping aluminum gates and thermally grown inter-gate oxide that [15] describes. The reported depth (6 to 10 nm) is 5 to 6 nm from each boundary, so "bulk" follows only if the model's vertical accuracy is a few nanometres. What would resolve it: extend the search to interface planes and the gate-side materials, and show what the method returns for a synthetic interface source.

**M-4. Validation uses the same simulator and does not show the true position inside the region (D-01, D-04, C-07).** Five synthetic fluctuators; no model mismatch (an "inverse crime", C-012); one tolerance for all observables; for three of the five the allowed volume is large; whether the true position of the Fig. 3 source lies inside the region is not stated (Fig. 7 marks the true positions). The method has not been applied to a defect of known position. What would resolve it: many synthetic sources generated with a perturbed model, and a known-position defect.

**M-5. The detuning lever arms, and with them the dipole scale, depend on a thermal model that is not carried through (A-06, B-08).** In [15] the lever arms come from a joint 12-parameter fit with a local temperature model with fixed heating exponent β = 3, and three of the five intervals include zero. The dipole scale follows the lever-arm scale. What would resolve it: the lever-arm covariance and a sensitivity run on the thermal model.

## 4. Minor and cosmetic points

- A-02: the paper puts 1 electron under P3 and 0 under P4; [15] states 0 in dot 3 and 1 in dot 4. Possibly a labelling difference; the 18 electrons in the sensing dot is an estimate.
- E-03: [18] reports dipole projections of about 0.1 to 3.3 eÅ in amorphous alumina films (evaporated or oxidised, not ALD); the searched range of 1 to 10 eÅ and the result of 3 to 4 eÅ lie mostly at or above this. Because the projections are lower bounds on the dipole, values above 3.3 eÅ are not excluded, but the paper does not say where its result falls.
- D-02 and D-03: "generally more effective" for vertical fluctuators rests on two vertical against three horizontal synthetic sources confounded with position; on the counts in Fig. 4 and the stated grid, undetectable configurations are about 5% (vertical) against 28 to 33% (horizontal), a detectability ratio of about 1.3 to 1.4, not "much more likely".
- B-08: the five lever arms are described as "independent constraints" but come from one joint fit.
- Fig. 6 does not state the dipole used; Appendix D and the Fig. 7 caption cite "Fig. 6(a)" and "Fig. 6(b)" where Fig. 3 and Fig. 7 appear to be meant.
- References [19] to [36] are listed but not cited in the text provided.
- The energy splitting ΔE = sqrt(t² + ε²) is the general two-level splitting in [15]; the paper's qualifier "for small values of detuning" is unnecessary.
- The notices on [2] (an erratum, PRB 102, 039902) and [9] (an Author Correction) were seen as records only; the content was not read.
- The paper has no data or code availability statement.

## 5. Concerns raised at intake

Not applicable: this was a standard review and no concerns were given.

## 6. References

Opened in full (arXiv versions): [15] supports the lever arms exactly and the 200 µV only as an approximate value; it does not give α_P in the text read and labels the main-side dots 0 and 1 (dot 3, dot 4), the reverse of this paper (04_references/ref_15.md). [18] supports the dipole range only over about 0.1 to 3.3 eÅ (ref_18.md). [17] supports the dipole-equals-charge-times-separation equivalence (ref_17.md). [16], [3], [14], [2], [9] and [1] support the statements they are cited for (ref_16.md, ref_3.md, ref_14.md, ref_2.md, ref_9.md, ref_1.md). Not opened: the Zenodo data of [15], the erratum of [2], and the correction of [9].

## 7. Methods

Sound: explicit formulas for the lever arm and the excluded potential; a clear acceptance rule; a straightforward demonstration that the sensor shift alone is underconstrained; a quantified exclusion of the charge-trap model; explicit synthetic tests with two tolerance settings. Gaps: forward-model validation and geometry (Topic 1); sensor tolerance, α_P and the thermal-model dependence of the lever arms (Topic 2); search space and sign and orientation sampling (Topic 3); interpolation accuracy (Topic 4); uncertainty budget and the meaning of the final region (Topic 5); same-simulator validation (Topic 6); no data or code statement (Topic 8). See 05_methods.md.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings, most decisive first:
1. Release the simulation inputs (gate stack with heights and permittivities) and show the simulation reproduces α_P and at least one more measured quantity of the device (M-1).
2. State the measured Δμ with its uncertainty and the tolerance used, and show the surviving region as a function of that tolerance and of the full uncertainty budget (M-1, M-2).
3. Recompute the region with a joint likelihood or correlated intervals and state its coverage (M-1).
4. Extend the search to interface planes, gate-side materials and tilted orientations with both signs, and run a synthetic interface source (M-3).
5. Validate with synthetic data generated by a perturbed model, at the depth and tolerances of the real fluctuator, and report the fraction of sources recovered inside the stated region; ideally also a defect of known position (M-4).
6. Report the lever-arm covariance and a sensitivity run on the thermal model of [15] (M-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: localized to x = -157 to -156, y = 230 to 261, z = 6 to 10 nm | established in part (the surviving set of the stated model; the physical position at that precision is not shown) |
| C-04: vertically oriented, 3 to 4 eÅ | established in part (axis-aligned grid only; tilt, sign and tolerance dependence untested) |
| C-05: the TLF is in the ALD aluminum oxide | established in part (within the searched domain; interface and gate-side hosts not searchable) |
| C-06: within the bulk of the oxide | established in part (interfaces excluded by construction) |
| C-07: a spatial triangulation method is demonstrated | established in part (an explicit new procedure; validated only against its own simulator) |
| F-06: a route to determining hosting materials and interfaces | established in part (plausible for vertical sources in layers; interface discrimination not shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Simulated device is the exact device | 2 | Partially Supported | Major | Medium |
| A-02 | Electron occupations 1, 0, 18 | 1 | Partially Supported | Minor | Medium |
| A-03 | alpha_P = 0.053 eV/V | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Experimental detuning lever arms | 1 | Supported | none | High |
| A-05 | Sensor chemical-potential shift matched | 2 | Partially Supported | Major | Medium |
| A-06 | Lever-arm extraction | 2 | Partially Supported | Minor | Medium |
| B-01 | Point-charge TLF model | 2 | Supported | none | Medium |
| B-02 | Search near the P gate | 1 | Supported | none | High |
| B-03 | Finite-difference lever arm | 1 | Supported | none | Medium |
| B-04 | Excluded potential and screening | 2 | Supported | none | Medium |
| B-05 | Spline interpolation accuracy | 2 | Partially Supported | Major | Medium |
| B-06 | Uncertainty budget | 2 | Partially Supported | Major | Medium |
| B-07 | Consistent within 95 % confidence | 2 | Partially Supported | Major | Medium |
| B-08 | Independent constraints | 2 | Partially Supported | Minor | Medium |
| C-01 | Sensor shift alone underconstrained | 1 | Supported | none | High |
| C-02 | Lever arms critical | 2 | Supported | none | Medium |
| C-03 | Localized to 1 x 31 x 4 nm | 3 | Partially Supported | Major | Medium |
| C-04 | Vertical, 3 to 4 eA | 2 | Partially Supported | Major | Medium |
| C-05 | TLF is in the ALD oxide | 3 | Partially Supported | Major | Medium |
| C-06 | Within the bulk | 2 | Partially Supported | Major | Medium |
| C-07 | Triangulation method demonstrated | 2 | Partially Supported | Major | Medium |
| D-01 | Synthetic vertical TLF localized | 2 | Partially Supported | Major | Medium |
| D-02 | Vertical localized better | 2 | Partially Supported | Minor | Medium |
| D-03 | Vertical much more likely measured | 2 | Partially Supported | Minor | Medium |
| D-04 | Applicable across positions and orientations | 2 | Partially Supported | Minor | Medium |
| E-01 | Charge-trap model ruled out | 2 | Supported | none | Medium |
| E-02 | 2.4 mV against 200 uV | 1 | Supported | none | High |
| E-03 | Dipole range matches [18] | 2 | Partially Supported | Minor | High |
| F-01 | Charge noise obstacle | 1 | Supported | none | High |
| F-02 | Noise vs dielectric and well thickness | 1 | Supported | none | Medium |
| F-03 | Correlation localization assumptions | 1 | Supported | none | High |
| F-04 | Donor triangulation | 1 | Supported | none | High |
| F-05 | Earlier approaches | 1 | Supported | none | Medium |
| F-06 | Route to materials and interfaces | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Ye, A. Ellaboudy, D. Albrecht, R. Vudatha, N. T. Jacobson, J. M. Nichol, Characterization of individual charge fluctuators in Si/SiGe quantum dots, Phys. Rev. B 110, 235305 (2024) | full_text | confirmed |
| C-002 | C.-C. Hung, L. Yu, N. Foroozani, S. Fritz, D. Gerthsen, K. D. Osborn, Probing hundreds of individual quantum defects in polycrystalline and amorphous alumina, Phys. Rev. Applied 17, 034025 (2022) | full_text | confirmed |
| C-003 | B. Sarabi, A. N. Ramanayaka, A. L. Burin, F. C. Wellstood, K. D. Osborn, Projected dipole moments of individual two-level defects extracted using circuit quantum electrodynamics, Phys. Rev. Lett. 116, 167002 (2016) | full_text | confirmed |
| C-004 | M. Kepa, N. Focke, L. Cywinski, J. A. Krzywda, Simulation of 1/f charge noise affecting a quantum dot in a Si/SiGe structure, Appl. Phys. Lett. 123, 034005 (2023) | full_text | confirmed |
| C-005 | J. S. Rojas-Arias et al., Inferring charge-noise source locations from correlations in spin qubits, Phys. Rev. Lett. 136, 027001 (2026) | full_text | confirmed |
| C-006 | S. Asaad et al., Coherent electrical control of a single high-spin nucleus in silicon, Nature 579, 205 (2020) | full_text | confirmed |
| C-007 | E. J. Connors, J. Nelson, H. Qiao, L. F. Edge, J. M. Nichol, Low-frequency charge noise in Si/SiGe quantum dots, Phys. Rev. B 100, 165305 (2019) | full_text | confirmed |
| C-008 | B. Paquelet Wuetz et al., Reducing charge noise in quantum dots by using thin silicon quantum wells, Nat. Commun. 14, 1385 (2023) | full_text | confirmed |
| C-009 | J. Yoneda et al., A quantum-dot spin qubit with coherence limited by charge noise and fidelity higher than 99.9%, Nat. Nanotechnol. 13, 102 (2018) | full_text | confirmed |
| C-010 | W. L. Oberkampf, T. G. Trucano, Verification and validation in computational fluid dynamics, Progress in Aerospace Sciences 38, 209 (2002) | metadata | unverified |
| C-011 | M. C. Kennedy, A. O'Hagan, Bayesian calibration of computer models, J. R. Stat. Soc. B 63, 425 (2001) | abstract | confirmed |
| C-012 | J. Wirgin, The inverse crime, arXiv:math-ph/0401050 (2004) | abstract | confirmed |
| C-013 | JCGM 101:2008, Evaluation of measurement data - Supplement 1 to the Guide to the expression of uncertainty in measurement - Propagation of distributions using a Monte Carlo method | metadata | unverified |
| C-014 | E. J. Connors et al., Erratum: Low-frequency charge noise in Si/SiGe quantum dots, Phys. Rev. B 102, 039902 (2020) | metadata | unverified |
| C-015 | B. Paquelet Wuetz et al., Author Correction: Reducing charge noise in quantum dots by using thin silicon quantum wells, Nat. Commun. (2023) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material accompanies the paper; the experimental inputs are in [15], whose Zenodo processed data and raw data were not opened. α_P = 0.053 eV/V could not be traced.
- The simulation was not reproduced: no inputs, code or simulated observables are available, so no result was recomputed beyond the arithmetic in 07_verification.md. The assessment of what the model omits comes from the paper's description and [15].
- Reference texts were read as arXiv versions (C-001 to C-009), not publisher versions; the erratum to [2] and the Author Correction to [9] were not read.
- Benchmarks C-010 and C-013 for two ad hoc checklist items could not be opened; C-011 and C-012 were read as abstracts only.
- Figures 2, 3, 4 and 7 are 3D perspective plots; values for them are taken from the text, and the counts read from Fig. 4(d) have a reading uncertainty of about 0.5 x 10^6.
- The whole method was run in a single agent with no sub-agents; the verification phase was not done in a fresh context.
