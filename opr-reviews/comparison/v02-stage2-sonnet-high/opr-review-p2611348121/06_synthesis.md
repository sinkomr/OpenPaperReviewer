# Review of "Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device"

| | |
|---|---|
| Paper | arXiv:2611.34812, version v1 (25 Nov 2026) |
| Notices on the paper | none found on the arXiv landing page (https://arxiv.org/abs/2611.34812v1, opened in this run); no journal version or DOI yet |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Phase 7 (verification) was done by a separate agent that had the phase files but not the reasoning behind them. Its log is `07_verification.md`; it changed the verdict of two claims (D-02 and D-07) and corrected the wording of a few statements, and the tables below carry the final values. Citation verification: all nine outside sources were opened and are confirmed (two records carry notices whose content is noted in Appendix B).

## 1. Summary

The paper combines two kinds of previously published measurements on one charge fluctuator in a Si/SiGe device (the shift it causes in a sensing dot, and the gate dependence of its switching, summarised as five detuning lever arms) with a three-dimensional electrostatic simulation of the same device. It searches for the positions, orientations and dipole sizes that reproduce all six numbers, and reports a single surviving cluster 6 to 10 nm below the gate, inside the 15 nm aluminium oxide, with a vertical dipole of 3 to 4 eÅ. The method as described is sound in outline, the numbers taken from the earlier work match it, the finding that the sensing-dot shift alone cannot localize anything is shown, and a simple capacitor estimate reproduces the stated dipole size. What is not established is the nanometre-scale accuracy and the assignment of the host material as stated: the uncertainty budget propagates only two inputs of small effect and leaves out the gate geometry (the cluster lies within about 3 to 4 nm of a gate edge), the interfaces were excluded from the search by construction, the orientation and charge are restricted to three axes and one elementary charge, the validation uses data from the same simulator with no model error, and the cluster is the set of configurations passing an overlap test, not a region with a stated confidence. The most important single reason is that the claimed 1 nm and 4 nm extents are at the scale of the 1 nm search grid and of the unmodelled gate geometry, with no propagated geometry uncertainty and no independent check.

**In plain language.** The authors use computer models of a quantum-computer chip to work out where, inside the chip, a tiny electrical defect that disturbs the qubits is sitting. They match the model to earlier lab measurements of that defect and find that only one small region, in the oxide layer under a metal gate, fits. The reasoning is careful as far as it goes, but the model assumes a particular chip layout and a simple type of defect, and it was only tested on defects made up inside the same model. So the "region" shows where the defect could be if the model is right, and has not been shown to be where the defect really is.

## 2. What the paper establishes

- **The inputs match their source.** The five lever arms and their 95 % bounds (B-02) agree with Table I of the cited experimental paper, and the stack in the model agrees with the device description there (A-01, in part).
- **A single sensing-dot shift cannot localize a fluctuator, and the lever arms are what narrow the result** (C-06, C-07). Fig. 2a and Fig. 8 show this clearly.
- **Within the model, the surviving configurations are vertical dipoles of 3 and 4 eÅ** (C-03) and the numbers are reported consistently everywhere (C-05). An order-of-magnitude capacitor estimate from the largest lever arm gives about 3.2 eÅ for a vertical dipole, which agrees.
- **The simple charge-trap model considered in App. A is excluded** by a factor of at least 12 in amplitude (C-08), for the depths and region examined.
- **The procedure is defined and runs** on one experimental and five synthetic fluctuators, and the true location lies in the surviving set for the four synthetic cases where it is overlaid; tighter inputs give smaller regions, and the paper itself states that localization is better for vertical dipoles (D-01, D-02, D-03, D-07).
- **Context statements match their sources** (F-01 to F-05): the reasons for the difficulty of localization, the earlier approaches, the donor-triangulation precedent and the noise trends with oxide and well thickness.
- Methods done well: the use of the excluded potential for the lever-arm calculation (A-05), local mesh refinement, a mesh-refinement test, reporting the progressive constraints (Fig. 8), and a candid conclusion that independent validation is still to be done.

## 3. Main problems

### 3.1 Critical

None. No headline claim was found not to stand in any form.

### 3.2 Major

**M-1. The localization region and the host-material assignment are precisions under a limited model (C-01, C-02, E-02, D-02).**

- *What is wrong.* The quoted extents (31, 1 and 4 nm) are 32, 2 and 5 grid values of the 1 nm search grid. The cluster lies within about 3 to 4 nm of the SS2/P gate edge at x = -160 nm and within about 4 nm of the P/T2 edge at its upper y end (Fig. 2d), where simulated lever arms vary quickly with position. The uncertainty budget (App. B) varies the oxide permittivity (10 to 8) and the sensor electron number (16, 18, 20), whose effect in Fig. 6 is about the line width, and does not vary the gate-edge positions, the overlapping gate layers described for this device in the cited paper, the oxide, cap and spacer thicknesses, the Si and SiGe permittivities or interface charge. The source of the gate edges and gate voltages is not stated. The depth resolution is not reachable from the largest lever arm alone: at the dot centre it changes by about 0.14 µeV/mV per nm for the plotted dipole (about 0.05 for 3 to 4 eÅ), against an interval of about 0.5 µeV/mV. The oxide is chosen over the SiGe spacer only when the sensor shift (whose interval is not stated) is added (Fig. 2b against Fig. 2c). The search excludes the interfaces and the gate metal by construction.
- *Evidence.* Paper: Fig. 2b to 2d, Fig. 6, App. B, p. 2 (search domain). Source: C-001 (overlapping gates, 200 µV approximate and tuning-dependent), C-002 (location estimates depend on distance to screening metal and 2DEG).
- *What would resolve it.* The simulated and measured values of the six observables at the surviving configurations; the search repeated with gate edges shifted by several nm, thickness and permittivity changed, and interfaces included; the sensor-shift interval stated.

**M-2. "Generally more effective" for vertical dipoles rests on five same-model synthetic cases (D-04).**

- *What is wrong.* Two vertical and three horizontal synthetic fluctuators, at different positions and sizes, are the whole basis for "generally more effective" for vertical dipoles (D-04); position and orientation are confounded, and the statement that vertical fluctuators have larger lever arms (D-06) has no data shown. The synthetic data also come from the simulator used to invert them, so geometry, interpolation and permittivity are identical (this is what the caption of Fig. 3 claims and no more: D-02 is Supported, and the missing model-error test is the substance of M-1). In Fig. 3 the circled fluctuator is drawn as an arrow in panel (a) only, not overlaid on the results; in Fig. 7 the horizontal cases leave regions of tens of nm with all dipole magnitudes, which the paper reports (D-07 is Supported as written).
- *Evidence.* Paper: Fig. 3, Fig. 7, App. D, p. 4.
- *What would resolve it.* Localization results for several synthetic positions per orientation with the mean region volume, a table of lever arms per synthetic fluctuator, and synthetic tests with a perturbed geometry or permittivity.

## 4. Minor and cosmetic points

- **Sensor-shift input (B-04, B-01).** The experimental sensor shift is given once, as "200 µV" in App. A; neither its interval nor its tuning is stated, and the cited source calls it "approximately 200 µV" with aliasing and thermal-broadening effects. alpha_P = 0.053 eV/V was not found in the text of the cited paper that was read (B-01 is Cannot Evaluate).
- **Lever-arm intervals (B-03, B-05).** Three of the five intervals (T1, S, SS2) include zero; they are marginal bounds from one joint model fit, treated as independent; the full-rate fit in the cited paper fixes S and T1 at values outside them. "High-confidence" fits only part of the inputs. The sign convention between simulated and measured lever arms is not discussed.
- **Orientation and charge (C-04).** "Determined to be vertically oriented" follows from a three-axis search with an elementary charge; a tilted dipole or fractional charge was not tried. The abstract's "consistent with" is the appropriate strength.
- **Dipole range (A-04).** 1 to 10 eÅ is not "consistent with" the measurements in [18], which top out at about 3.3 eÅ (16 D); 3 to 4 eÅ sits at the top of that range.
- **Confidence of the region (E-01).** Each dataset is tested at 95 %; the intersection has no stated confidence (about 0.74 if six independent 95 % tests were required).
- **Numerics (E-03, E-04).** The mesh test is shown for a plane 1 nm above the well, not for oxide positions near a gate edge; the spline interpolation accuracy is asserted.
- **Detectability statement (D-05).** The counts in Fig. 4d imply about 95 % of vertical and 70 to 75 % of horizontal configurations lie above the threshold, which is a ratio of about 1.3, not "much more likely".
- **Validation (D-02).** Supported as the caption states it (same-model known-answer test and sensitivity to measurement uncertainty); it does not test model error, and the circled fluctuator of Fig. 3 is not overlaid on the results.
- **Outlook claims (F-06, F-07).** "A route" and "readily accessible" omit the requirements (long time traces at several gate settings, sensor-heating modelling, a detailed 3D model).
- **Cosmetic.** The Fig. 7 caption and App. D cite "Fig. 6(a)" and "Fig. 6(b)" where Fig. 3(a) and Fig. 7(b) seem intended; references [19] to [36] are listed but not cited in the text; Fig. 6 does not state the dipole size used; no data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Details are in `04_references/`. [15] (C-001): the numbers cited match; the lever arms are model-fit parameters with stated limits on the model's confidence, and the source reports electron-assisted tunnelling and sensor heating, not discussed in the paper. [3] (C-002), [16] (C-004), [17] (C-005), [14] (C-006) support their uses. [18] (C-003) supports in part: the dipole range searched goes beyond the measured one. [2] (C-007) supports; an erratum on its record (Phys. Rev. B 102, 039902) could not be retrieved, and the arXiv version read (v3, 24 Jul 2020) post-dates it. [9] (C-008) supports at abstract level; the correction on its record was read in Phase 7 and only adds an omitted author. [8] (C-009) was checked at abstract level and no verdict rests on it. Not read: [1], [4] to [7], [10] to [13], [19] to [36].

## 7. Methods

See `05_methods.md`. Sound: the lever-arm values (as quoted), the use of excluded potentials and local mesh refinement, a same-model known-answer test, internal consistency of the reported numbers. Gaps: sensor-shift value and interval, geometry documentation and its uncertainty, discrete orientation and fixed charge, interfaces excluded by design, a pass/fail rule without a stated confidence, interpolation error, validation without model error, and no data or code availability.

## 8. What would settle the open questions

Most decisive first. The smallest set that would resolve the two main Major findings (M-1 and M-2) is items 1 to 3.

1. A comparison of simulated and measured values for all six observables at the surviving configurations, with the sensor-shift value and interval stated.
2. The localization repeated with gate-edge positions shifted by several nm, the oxide, cap and spacer thicknesses and permittivities varied (including permittivities above 10), and the interfaces and gate metal included in the search.
3. A synthetic test in which the data come from a perturbed geometry or permittivity, with the truth marked, including cases near the real position.
4. A continuous orientation angle and an effective charge in the search.
5. A confidence region (likelihood or chi-squared surface) in place of the pass/fail intersection, using the joint lever-arm uncertainty.
6. An independent check on a fluctuator of known position, or the same TLF in a second device geometry.
7. The code or the simulated observable tables.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Localized to 31 x 1 x 4 nm within the oxide | established in part |
| C-02: Identifies the material hosting the TLF | established in part |
| C-03: Consistent with a vertical TLF of 3 to 4 eÅ | established |
| C-06: The sensor shift alone cannot constrain the location | established |
| C-08: The charge-trap model considered is ruled out | established |
| D-01: A triangulation method is demonstrated | established |
| D-04: More effective for vertical fluctuators | established in part |
| D-07: Applicable across positions, magnitudes and orientations | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Exact device simulated (stack matches [15]) | 1 | Partially Supported | Minor | Medium |
| A-02 | TLF modelled as a point charge hopping between two sites | 1 | Supported | none | Medium |
| A-03 | Monopole treatment consistent with refs. [16, 17] | 1 | Supported | none | Medium |
| A-04 | 1 to 10 Å range consistent with measured dipoles [18] | 2 | Partially Supported | Minor | Medium |
| A-05 | Excluded potential accounts for screening changes | 1 | Supported | none | Medium |
| B-01 | alpha_P = 0.053 eV/V | 1 | Cannot Evaluate | Minor | Low |
| B-02 | Five detuning lever arms with 95 % bounds | 1 | Supported | none | High |
| B-03 | Lever arms from detailed balance and a linear fit | 2 | Partially Supported | Minor | Medium |
| B-04 | Measured sensor shift of 200 µV | 2 | Partially Supported | Minor | Medium |
| B-05 | "High-confidence" measurements enable triangulation | 2 | Partially Supported | Minor | Medium |
| C-01 | Localized to 31 x 1 x 4 nm within the oxide | 3 | Partially Supported | Major | Medium |
| C-02 | Identifies the material hosting the TLF | 3 | Partially Supported | Major | Medium |
| C-03 | Consistent with a vertical TLF of 3 to 4 eÅ | 2 | Supported | none | Medium |
| C-04 | "Determined" to be vertically oriented | 2 | Partially Supported | Minor | Medium |
| C-05 | Bounds x, y, z of the region | 2 | Supported | none | Medium |
| C-06 | Sensor shift alone cannot constrain location | 1 | Supported | none | High |
| C-07 | Lever arms critical to localizing | 1 | Supported | none | Medium |
| C-08 | Charge-trap model ruled out | 2 | Supported | none | Medium |
| D-01 | A triangulation method is demonstrated | 2 | Supported | none | Medium |
| D-02 | Validation with synthetic fluctuators | 2 | Supported | none | Medium |
| D-03 | Tighter bounds improve localization (Fig. 3c) | 1 | Supported | none | Medium |
| D-04 | More effective for vertical fluctuators | 2 | Partially Supported | Major | Medium |
| D-05 | Vertical fluctuators "much more likely" measured | 2 | Partially Supported | Minor | Medium |
| D-06 | Larger lever arms for vertical synthetic TLFs | 1 | Unsupported | Minor | Medium |
| D-07 | Applicable across positions, magnitudes, orientations | 2 | Supported | none | Medium |
| E-01 | Consistent with each dataset within 95 % | 2 | Partially Supported | Minor | Medium |
| E-02 | Two inputs not precisely known (uncertainty budget) | 2 | Partially Supported | Major | Medium |
| E-03 | Discretization error from mesh test | 1 | Partially Supported | Minor | Medium |
| E-04 | Unique surviving cluster with sufficient accuracy | 2 | Partially Supported | Minor | Medium |
| F-01 | Charge noise limits fidelity; locating TLFs is hard | 1 | Supported | none | Medium |
| F-02 | Correlations constrain TLFs but depend on assumptions [3] | 1 | Supported | none | High |
| F-03 | Earlier attempts used correlations or chemical-potential shifts [3, 16] | 1 | Supported | none | Medium |
| F-04 | Electrostatic triangulation of donors [14] | 1 | Supported | none | Medium |
| F-05 | Charge noise linked to thinner dielectrics, wells [2, 9] | 1 | Supported | none | Medium |
| F-06 | A route to identifying host materials and interfaces | 2 | Partially Supported | Minor | Medium |
| F-07 | Methodology with readily accessible measurements | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Ye et al., Phys. Rev. B 110, 235305 (2024) [ref. 15]; read as arXiv:2401.14541v2 | full_text | confirmed |
| C-002 | J. S. Rojas-Arias et al., Phys. Rev. Lett. 136, 027001 (2026) [ref. 3]; read as arXiv:2505.05875v2 | full_text | confirmed |
| C-003 | C.-C. Hung et al., Phys. Rev. Applied 17, 034025 (2022) [ref. 18]; read as arXiv:2107.04131v3 | full_text | confirmed |
| C-004 | M. Kepa et al., Appl. Phys. Lett. 123, 034005 (2023) [ref. 16]; read as arXiv:2303.13968v2 | full_text | confirmed |
| C-005 | B. Sarabi et al., Phys. Rev. Lett. 116, 167002 (2016) [ref. 17]; read as arXiv:1501.05865v3 | full_text | confirmed |
| C-006 | S. Asaad et al., Nature 579, 205 (2020) [ref. 14]; read as arXiv:1906.01086v1 | full_text | confirmed |
| C-007 | E. J. Connors et al., Phys. Rev. B 100, 165305 (2019) [ref. 2]; read as arXiv:1907.07549v3 | full_text | confirmed |
| C-008 | B. Paquelet Wuetz et al., Nat. Commun. 14, 1385 (2023) [ref. 9]; arXiv:2209.07242v1, abstract | abstract | confirmed |
| C-009 | F. Ye, A. Ellaboudy, J. M. Nichol, Phys. Rev. Applied 23, 044063 (2025) [ref. 8]; arXiv:2407.05439v2, abstract | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material is referred to; the experimental data are those of the earlier paper [15], read as its arXiv version (v2), not the published PRB version.
- No code or simulated data were available, so no number from the localization could be reproduced; the order-of-magnitude checks in C-01 and D-05 use assumed permittivities (eps of SiGe about 12.5, not stated in the paper) and values read from figures.
- References [1], [4] to [7], [10] to [13] and [19] to [36] were not read, and [8] was checked at abstract level only; erratum and correction notices on [2], [9], [31], [33] were found in the record check; the content of the one on [9] was read in Phase 7 (an added author) and the others were not read. Several opened references were read in the relevant sections only.
- The dipole size used in Fig. 6 and the experimental sensor-shift interval are not stated in the paper; statements that depend on them are marked as estimates.
- Phase 7 was done by a separate agent; see `07_verification.md`. The content of the erratum on [2] could not be retrieved.
