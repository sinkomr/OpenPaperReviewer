# Review of "Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device"

| | |
|---|---|
| Paper | arXiv:2611.34812, version v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-16); no journal version; no ancillary files |
| Review | standard; 2026-12-16 to 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high. Sub-agents: same model and effort, Phase 4 and Phase 7 |
| Tool | Claude Code 2.1.351 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done by a separate agent that had not seen the reasoning behind the review; its log is 07_verification.md.

## 1. Summary

The paper takes six published numbers for one charge fluctuator in one Si/SiGe device (a sensing-dot chemical-potential shift and five gate-to-fluctuator detuning lever arms, all from Ref. [15]) and searches an electrostatic simulation of the device for the position, orientation and dipole moment that reproduce them. It reports a surviving region of 1 × 31 × 4 nm inside the ALD aluminum oxide, a vertical dipole of 3 to 4 eÅ, and a method that localizes vertical dipoles better than horizontal ones. What holds: the logic that one observable cannot localize and that the lever arms do, the vertical-dipole magnitude (a rough plate-capacitor estimate gives the same order, about 3 eÅ), the exclusion of full-charge traps in the planes tested, and the self-consistency of the synthetic tests. What does not yet stand as written: the 1 nm width and the stated precision, the "identifying the material" conclusion, and the generality of the method, because the region has no stated confidence level or systematic budget (the width equals the grid spacing; the shift has no uncertainty; geometry, thicknesses and the heating-model temperature are not varied), the validation uses the same model for data and inversion, and nothing independent tests any position. These are Major findings; none is Critical, since the narrower statement, a model-conditional vertical dipole of 3 to 4 eÅ near the P/SS2 gate edge, in the oxide layer, stands.

**In plain language.** The authors use a computer model of a quantum-dot chip to work out where one stray charge, which makes the chip's electrical signals jitter, must sit to give the measurements already published. Their model points to a thin sliver inside the aluminium-oxide layer. That is a reasonable result, but the model's answer is narrower in its error bars than the ingredients allow, and nobody has yet checked the answer against a defect at a known place.

## 2. What the paper establishes

- A single chemical-potential shift leaves a shell of solutions, and the lever arms, not the shift, do the localizing (C-01, C-03, D-05; Figs. 2a, 2b, 8).
- In the nominal model, only a vertical dipole of 3 and 4 eÅ passes all six tests among axis-aligned orientations (D-03). Rough order-of-magnitude check: for a vertical dipole under the middle of the plunger gate the measured λ_P = −5.6 µeV/mV needs p ≈ 3.3 eÅ (2.8 to 3.8; calculation in D-03); at a gate edge, where the paper puts the TLF, this estimate would be low by up to about a factor of 2, so it agrees with 3 to 4 eÅ only to that level and cannot separate 3 to 4 from 6 eÅ. The verdict on D-03 does not rest on it.
- The five lever-arm numbers are those of the source, Table I of [15] (A-03), and the gate-referred shift 200 µV with α_P gives 10.6 µeV, matching the "few to about 10 µeV" of [15].
- Full-charge traps at the planes tested (just below the gates, just above the well) would give at least 12 times the measured shift in the paper's own simulation (D-07; not independently checked).
- The synthetic tests recover the true position in all the cases shown, as far as the 3-D plots can be read (E-01, E-06, E-07), and the orientation trend, vertical better than horizontal, is plausible (E-03).
- The method is explicit and its limits are stated by the authors in the Conclusion (further validation is needed). The prior-work statements about noise correlations and donor triangulation are supported by [3] and [14] (F-04, F-05, F-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**The 31 × 1 × 4 nm region (D-01; blocks D-04, F-01, F-03).** (Basis: Fig. 2c, 2d, p. 3 to 4, App. B; [15].) Five points together: (i) the width in x, 1 nm, equals the 1 nm grid spacing; (ii) no confidence level is stated for an intersection of six tests (six independent 95 % tests would give 0.95^6 = 0.735; the overlap rule loosens this by an unquantified amount; the lever arms come from one joint fit and are correlated); (iii) the gate-referred shift, which pulls the lever-arm solution from the oxide-plus-spacer into the oxide (Fig. 2b), has no uncertainty in the paper or in [15], and α_P (0.053 eV/V) is not printed in [15]; (iv) App. B varies only εr (8 vs 10) and the sensing-dot electron number along one linecut, while the gate geometry comes from a nominally identical device, the P3/P4 occupancy is mirrored relative to [15], and the temperature scaling every lever arm is a fitted model quantity in [15]; (v) at the P/SS2 gate edge, a 1 nm sliver is what a zero-crossing of the SS2 lever arm (0.005 ± 0.05 against −5.6 for P) would give (hypothesis, from Fig. 2d; falsified if a few-nm change in the gate edge moves the x range by less than about 1 nm). The synthetic tests do not settle this: they use the same simulator for data and inversion, and their assumed uncertainties are unlike the real ones (the real data give about 124 nm³ against about 7 × 10^5 nm³ for the high-uncertainty case, unexplained). Narrower statement that stands: in the nominal model a vertical dipole of 3 to 4 eÅ sits at 6 to 10 nm depth near the P/SS2 gate edge, spread over tens of nm along y. Would resolve it: Section 8, items 1 and 2.

**The bulk-oxide identification (D-04).** (Basis: p. 2, Conclusion, Fig. 2c.) The model-best position is in the oxide layer, 5 to 6 nm from its interfaces, but the model's z accuracy is unquantified (the 5 to 6 nm margin has not been tested against the missing systematics), the search skips the planes at the layer boundaries (neighbouring planes 1 nm away are sampled) and does not cover z < 0; no position has been checked independently (the authors say so in the Conclusion). "Identifying the material" is stronger than a model-conditional location. Narrower statement: the oxide is the leading candidate host.

**Generality of the method (F-01, F-03).** (Basis: Figs. 3, 7, App. D, p. 2.) Demonstrated on five self-generated TLFs and one real TLF, without coverage statistics; precision is poor for horizontal dipoles (volumes of tens of nm in every direction, Fig. 7); and no defect at a known interface was tried and the model's z accuracy is untested, so "which materials and interfaces" is narrower than written: a first, unvalidated demonstration for a vertical dipole in this device.

## 4. Minor and cosmetic points

- A-01: "exact device" is a nominally identical device; the P3/P4 occupancy is mirrored relative to [15] (unclear if a labelling difference).
- A-02: α_P has no uncertainty and no value in [15]; ΔV_g,eq = Δµ/(e α_P) carries an extra e if α_P is in eV/V (Q-15, cosmetic).
- A-04: the extraction in [15] is a joint model fit with a fitted temperature, not per-voltage ε and a line; the qualifier "for small values of detuning" is not in [15]; no sign convention for ε.
- A-05: [16] models a two-site point charge; [17] gives only the dipole-as-tunnelling-charge equivalence.
- A-06: interpolation error and a value for "the numerical accuracy required" are not given; mesh error is at one plane.
- A-07: measured alumina TLS dipoles in [18] reach about 3.3 eÅ, not 10; the result of 3 to 4 eÅ sits at the top of the measured range.
- B-02: the confidence level of the final region and the interval used for the 200 µV are not stated. B-03 is Major under Section 3.2 only through D-01's budget.
- C-02: the five lever arms are not independent (one fit, a shared temperature) and three include zero.
- D-02: the 5 to 6 nm margin to the interfaces is untested; D-06: traps tested at three planes over x ≈ −155 to −50 nm, not at the reported x of −157 nm; D-08: "determined to be vertical" is stronger than the abstract's "consistent with", with only axis-aligned orientations and 1 Å steps searched.
- E-03, E-04, E-05, E-06: orientation effect shown on five cases; lever arms of synthetic TLFs not tabulated (E-04, Unsupported); the 20 µV noise threshold in Fig. 4 is unsourced.
- F-02: the lever arms needed 34 minute traces at many settings, a heating model and months of data in [15]: "readily accessible" is generous. F-07: "establish a framework" outruns one unvalidated application.
- References [19] to [36] are listed but never cited in the text; Appendix D cross-references the wrong figures (Fig. 6 for Fig. 3a/7b); the dated line "November 26, 2026" differs from the arXiv stamp of 25 November (cosmetic).

## 5. Concerns raised at intake

Not applicable: this is a standard review.

## 6. References

Seven references were read in full or in text-level depth by sub-agents (Phase 4): [15] Supports in part (values and level match, but no uncertainty on the 200 µV, no printed α_P, mirrored occupancy, joint-fit intervals); [3] Supports; [14] Supports; [16] Supports in part (two-site point charge, but locates nothing); [17] Supports in part (dipole as tunnelling charge, not a hopping monopole); [18] Supports in part (dipoles up to about 3.3 eÅ, not 10); [2] Supports in part (supports the thin-dielectric trend; the correlation clause in F-08 is not from [2]). Background references [1] (abstract) and [9] (abstract) support their sentences; [4] was read at abstract level in Phase 3, and in Phase 7 in full text (arXiv v1): it is a SiMOS device, not Si/SiGe, and supports only the few-TLFs clause of the sentence in part. Errata on [2] and [6] and an Author Correction on [9] exist; the erratum on [2] was read (and re-read in Phase 7) and affects nothing used; the correction on [9] only adds an author to the list, which the printed reference already has. All 19 records checked match the printed reference (the Crossref author list of [9] lacks the author the correction added). The remaining 18 listed references [19] to [36] are not cited in the text.

## 7. Methods

Sound: explicit interval-overlap rule, Fig. 8's step-by-step constraints, a rough order-of-magnitude consistency of the dipole (about 3 eÅ from a plate-capacitor estimate), the trap exclusion at the planes tested, and the choice of a search box around the most strongly coupled gate. Gaps: uncertainty on the shift and α_P, the temperature model behind every lever arm, a systematic budget over the model inputs, the grid-limited width, the search domain (boundary planes skipped, z < 0 not covered), same-model validation, and no data or code availability statement.

## 8. What would settle the open questions

Smallest set for the Major findings, marked *:

1. * A sensitivity and coverage study of the region: gate-edge position (±2 to 5 nm), layer thicknesses, εr (7 to 10), α_P, the interval of the 200 µV, the heating-model temperature, with the region's probability stated and the grid refined below the reported width. Resolves D-01.
2. * An independent location test, a second TLF or a deliberately placed defect, as the Conclusion suggests; and a sensitivity study of the model's z accuracy, with the boundary planes and z < 0 in the search. Resolves D-04, F-01, F-03.
3. Validation with data from a perturbed or different model over many synthetic TLFs at the depth and uncertainties of the real one (E-03, E-06).
4. Report the covariance of the five lever arms from [15] and the shift's interval; state the dot numbering (A-01, C-02).
5. An oblique-orientation and finer-magnitude search (D-08); trap maps over the full oxide and spacer volume (D-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: localized to a 31 × 1 × 4 nm region | established in part |
| D-03: consistent with a vertical TLF of 3 to 4 eÅ | established |
| D-04: in the bulk of the alumina, identifying the host material | established in part |
| F-01: a triangulation method for individual fluctuators in 3D | established in part |
| F-03: a route to determining which materials and interfaces host fluctuators | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Simulation of "the exact device" | 2 | Partially Supported | Minor | Medium |
| A-02 | Plunger-gate lever arm 0.053 eV/V | 1 | Cannot Evaluate | Minor | Low |
| A-03 | The five detuning lever arms | 2 | Supported | none | Medium |
| A-04 | Extraction of the lever arm from rates | 2 | Partially Supported | Minor | Medium |
| A-05 | Monopole moving between two locations | 1 | Partially Supported | Minor | High |
| A-06 | Meshing and interpolation keep accuracy | 1 | Partially Supported | Minor | Medium |
| A-07 | Dipole range "consistent with what has been measured" | 1 | Partially Supported | Minor | High |
| B-01 | Interval-overlap consistency criterion | 2 | Supported | none | Medium |
| B-02 | Consistency "within 95 % confidence" | 2 | Partially Supported | Minor | Medium |
| B-03 | Which modelling inputs are imprecise | 2 | Partially Supported | Major | Medium |
| B-04 | Search restricted near the P gate | 1 | Supported | none | Medium |
| C-01 | Chemical-potential shift alone is underconstrained | 1 | Supported | none | High |
| C-02 | Additional observables are "independent constraints" | 2 | Partially Supported | Minor | Medium |
| C-03 | Lever arms were "critical" to localizing | 1 | Supported | none | High |
| D-01 | The 31 × 1 × 4 nm localization region | 3 | Partially Supported | Major | Medium |
| D-02 | Located in the ALD aluminum oxide (Results statement) | 2 | Partially Supported | Minor | Medium |
| D-03 | Consistent with a vertical TLF of 3 to 4 eÅ | 2 | Supported | none | Medium |
| D-04 | In the bulk of the ALD oxide, identifying the host material | 2 | Partially Supported | Major | Medium |
| D-05 | Lever arms alone place the TLF in the oxide and top of the spacer | 1 | Supported | none | Medium |
| D-06 | The charge-trap model is ruled out | 2 | Partially Supported | Minor | Medium |
| D-07 | Trap shift is at least 2.4 mV | 1 | Supported | none | Medium |
| D-08 | "Determined to be vertically oriented" | 2 | Partially Supported | Minor | Medium |
| E-01 | Tighter bounds leave only 6 eÅ vertical configurations | 1 | Supported | none | Medium |
| E-02 | Volume contracts to z = 16 to 38 nm, x width 2 nm, y width 5 nm | 1 | Supported | none | Medium |
| E-03 | More effective for vertically oriented fluctuators | 2 | Partially Supported | Minor | Medium |
| E-04 | Vertical fluctuators have larger lever arms on average | 2 | Unsupported | Minor | Medium |
| E-05 | A vertical fluctuator is much more likely to be measured | 2 | Partially Supported | Minor | Medium |
| E-06 | Applicability across positions, dipole moments and orientations | 2 | Partially Supported | Minor | Medium |
| E-07 | Large volume under the larger uncertainties | 1 | Supported | none | High |
| F-01 | A triangulation method for individual fluctuators in three dimensions | 2 | Partially Supported | Major | Medium |
| F-02 | Measurements "readily accessible in existing architectures" | 2 | Partially Supported | Minor | Medium |
| F-03 | A route to determining which materials and interfaces host fluctuators | 2 | Partially Supported | Major | Medium |
| F-04 | Noise correlations give constraints that depend on dipole assumptions | 1 | Supported | none | High |
| F-05 | Electrostatic triangulation has located donors in silicon | 1 | Supported | none | High |
| F-06 | Earlier attempts focused on correlations or on chemical-potential changes | 1 | Supported | none | Medium |
| F-07 | A framework for using quantum dots as local probes | 2 | Partially Supported | Minor | Medium |
| F-08 | Charge noise dominated by a few nearby TLFs, distinct per qubit, partly correlated | 1 | Supported | none | Medium |
| F-09 | Thinner dielectrics, better interfaces and thinner wells reduce charge noise | 1 | Supported | none | Medium |
| F-10 | Charge noise is a central obstacle | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ye et al., PRB 110, 235305 (2024), arXiv:2401.14541v2 | full text | confirmed |
| C-002 | Rojas-Arias et al., PRL 136, 027001 (2026), arXiv:2505.05875v2 | full text | confirmed |
| C-003 | Kępa et al., APL 123, 034005 (2023), arXiv:2303.13968v2 | full text | confirmed |
| C-004 | Asaad et al., Nature 579, 205 (2020), arXiv:1906.01086v1 | full text | corrected (the description in D-01 and F-01 was reworded) |
| C-005 | Hung et al., PRApplied 17, 034025 (2022), arXiv:2107.04131v3 | full text | confirmed |
| C-006 | Sarabi et al., PRL 116, 167002 (2016), arXiv:1501.05865v3 | full text | confirmed |
| C-007 | Connors et al., PRB 100, 165305 (2019), arXiv:1907.07549 | full text | confirmed |
| C-008 | Yoneda et al., Nat. Nanotechnol. 13, 102 (2018), arXiv:1708.01454 | abstract | confirmed |
| C-009 | Paquelet Wuetz et al., Nat. Commun. 14, 1385 (2023) | abstract | confirmed |
| C-010 | Dumoulin Stuyck et al., APL 124, 114003 (2024), arXiv:2309.12541v1 | full text (Phase 7) | confirmed (supports only a narrower statement: see F-08) |
| C-011 | Müller, Cole, Lisenfeld, Rep. Prog. Phys. 82, 124501 (2019) | abstract | confirmed |
| C-012 | Wirgin, The inverse crime, arXiv:math-ph/0401050 | abstract | confirmed |
| C-013 | JCGM 101:2008 | none | unverified |
| C-014 | Saltelli et al., Global Sensitivity Analysis: The Primer (2008) | none | unverified |
| C-015 | Groner et al., Thin Solid Films 413, 186 (2002) | metadata | unverified |
| C-016 | Reed et al., PRL 116, 110402 (2016), the paper's [5] | metadata | unverified (record only; not relied on) |
| C-017 | Russ and Burkard, PRB 91, 235411 (2015), the paper's [6]; erratum PRB 92, 239905 on record | metadata | unverified (record only; not relied on) |
| C-018 | Shim and Tahan, PRB 93, 121410 (2016), the paper's [7] | metadata | unverified (record only; not relied on) |
| C-019 | Ye, Ellaboudy, Nichol, PRApplied 23, 044063 (2025), the paper's [8] | metadata | unverified (record only; not relied on) |
| C-020 | Varley, Ray, Lordi, ACS Appl. Mater. Interfaces 15, 43111 (2023), the paper's [10] | none | unverified (record matched in Phase 1 only; not relied on) |
| C-021 | Hua et al., IEEE Electron Device Lett. 26, 667 (2005), the paper's [11] | metadata | unverified (record only; not relied on) |
| C-022 | Lee et al., IEDM 2003, 3.6.1, the paper's [12] | metadata | unverified (record only; not relied on) |
| C-023 | Simoen et al., IEEE Trans. Electron Devices 53, 1039 (2006), the paper's [13] | metadata | unverified (record only; not relied on) |
| C-024 | Albrecht and Jacobson, arXiv:2311.00084, the paper's [22] | metadata | unverified (record only; not relied on) |
| C-025 | Erratum to Connors et al., PRB 102, 039902 (2020) | full text | confirmed |
| C-026 | Author Correction to Paquelet Wuetz et al., Nat. Commun. (2023) | full text | confirmed |
| C-027 | Zenodo data record cited by [15] | none | unverified (A-02 is Cannot Evaluate for this reason) |

## Appendix C: Limits of this review

- The Zenodo data record of [15] was not opened: α_P = 0.053 eV/V could not be traced (A-02 is Cannot Evaluate). The published journal versions of [3], [15] and the other references were not opened; arXiv versions were.
- The simulation could not be rerun: no code, geometry or mesh is available; the sensitivity statements (the zero-crossing hypothesis, margin in z) are reasoning from the paper's figures and are marked as such.
- Checklist benchmarks C-013, C-014 and C-015 (JCGM 101, Saltelli, Groner) were not reached; items P-22, P-24, P-25 are unverified judgement and no verdict rests on them. [4] was read at abstract level in Phase 3 and in full text in Phase 7 (arXiv v1, not the APL version). The Author Correction on [9] was read in Phase 7; the erratum on [6] was not read.
- The review uses a plate-capacitor estimate (D-03) and an unscreened point-charge comparison (D-07). Both are rough: they ignore gate edges and neighbouring-gate screening (the plate estimate would underestimate p at a gate edge by up to about a factor of 2), they are order-of-magnitude checks only, and no verdict rests on them.
