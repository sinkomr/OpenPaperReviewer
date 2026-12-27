# Review of "Measuring a buried Bi2Te3 epitaxial film through a protective Te cap: an exact three-layer terahertz analysis"

| | |
|---|---|
| Paper | arXiv:2611.34847v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper gives a three-layer (cap/film/substrate) terahertz transmission model, shows that a product of single-layer Fabry-Perot factors is wrong for two adjacent thin films, and applies the model to six Bi2Te3/GaAs films with and without a Te cap. The algebraic points hold, and the ordering of the capped films with thickness is visible in the plotted data. The quantitative statements about the cap are weaker than written: the witness is not shown to be optically indistinguishable from the substrate, and the paper's own Fig. 8 has errors above the quoted 3.6 %. The single most important reason is that systematic effects of the size of the cap signal (substrate-thickness differences, reference choice) are not controlled or reported. Curves reconstructed from the figures also show that the capped-film values in Fig. 6 and Table II omit the cap term. The orderings with thickness survive the reviewer's tests.

**In plain language.** The authors measured thin films through a protective coating using terahertz light. Their basic optics is right, and the coated films do behave in an orderly way. But the claim that the coating barely matters is not measured as precisely as stated, and some plots do not match the described calculations.

## 2. What the paper establishes

- A-01, A-02, A-03, A-04: the transfer-matrix model, its limits, and the failure of the cascaded product (reproduced: 34 % at 1 THz with a Drude-only film).
- A-06, A-07, E-05: the thin-film inversion and cap-neglect expression.
- B-01, B-05: the matched sample set; flat null curves near 0.5 THz.
- C-05: the cited Te shunt value.
- C-07, E-01: reference-switch and 90 nm Re-shift numbers, reproduced.
- D-02: within this set, the Lorentzian descriptors of the capped films vary monotonically with thickness and those of the uncapped films do not.

The amplitude data in Figs. 3, 5 and 6 are consistent with each other to plotting precision, and Table II medians are reproduced from the curves.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Cap transparency and the neglect-error bound are overstated (C-01, C-02, C-03)

The witness admittance has a median modulus of 1.2 mS (Sec. VII), 2.4 times the 0.5 mS floor. |T| has mean 1.03 and reaches 1.11 (Fig. 4), so "1.00 ± 0.04 over the whole band" does not describe it. The 3.6 % figure uses the floor, not the measured admittance; Fig. 8(b) shows Re deviations up to about 9 % for the 90 nm film, and the complex error is up to about 18 %. At 60 nm the complex bias is near 20 %. Resolve with a thickness-corrected witness measurement and a bound computed from the measured complex admittance.

#### I-2: The noise floor does not cover substrate-thickness or mounting errors (B-03)

The floor comes from two scans of one piece. A sample-reference thickness difference of 1 um shifts Gs by 0.68 mS at 1 THz (calculation, Eq. 1); Table I differences reach 5.6 um, and a correction is described only for A642. The witness is 1.4 um thinner than its reference, which alone predicts 0.95 mS at 1 THz, close to its measured 1.2 mS median and matching the sign of its Im Gs. That suggests (hypothesis, assuming the Table I differences are real and uncorrected) that the witness phase signal is mostly substrate, not cap. A thickness-corrected witness that still showed about 1 mS would falsify it.

#### I-3: Capped-film conductances still carry the cap term (B-09, D-01)

The capped curves of Fig. 6 are the thin-film formula applied to the witness-referenced transmission without the witness admittance. The exact form is (K + Gw)(1/T2 - 1), with K = (1+N)/Z0; the plotted values differ by about 10 % (complex), and the Re medians change from 13.8, 6.0, 1.05 mS to 12.8, 5.7, 1.5 mS. The thickness ordering survives.

#### I-4: "Essentially zero conductance" from the cascaded model depends on a witness-fitted cap index (E-04)

The near-zero curve is reproduced (0.06 mS rms) with a cap index of modulus about 32, fitted to the witness admittance. With a real cap index of 3, 5 or 6 the reviewer's inversion of Eq. (9) gives a peak of about 32-39 mS against 43 mS exact. Cascading is still wrong; it is not shown to destroy the measurement for a physical cap.

#### I-5: "No obstacle" and "more reproducible" go beyond the data (D-05, D-06)

One film per cell means reproducibility was not measured; the 25 nm film needs a tuned correction and has a cap term comparable to its signal.

## 4. Minor and cosmetic points

- A-05: no citation shows the cascaded construction is commonly used.
- A-08: Fig. 2(b) cannot be recomputed; cap model parameters are not listed.
- A-09: cap thickness and film conductance matter as much as a cap resonance.
- B-04: the A642 phase criterion is one-sided; the 25 nm median can be 1.05 to about 2 mS. The orderings survive, and Sec. VII says the correction dominates there.
- B-02: the stated delays give D = 505.15 um, not 504.7 um.
- B-06: parametric fits not shown.
- B-07: "6-12 % rms" depends on an unstated window and normalization.
- C-04: "the cap may be neglected" at 60 and 90 nm holds for Re Gs; the complex bias is about 10-20 %.
- C-06: a Te-on-GaAs witness lacks the Te/Bi2Te3 interface conduction the paper cites [C-001]; the paper puts it at 0.25 mS.
- E-02: with the measured witness term, Eq. (12) puts the Fig. 8 "exact" curve above the two-layer one above 0.55 THz; it lies below. A cap forced to be passive (not stated) would give the plotted curve. The size of the shift is unaffected. The curve also differs from Fig. 6(a) for the same film by up to about 5 mS.
- B-08: the capped curves of Fig. 5 are witness-referenced, not bare-referenced.
- D-03: no independent measure of disorder.
- D-04: correlation values depend on the window.
- D-07: SnTe statement not checkable from the abstract.
- E-03: "stays below the bound" holds for the Re part only.
- F-01: decapping does not necessarily destroy the surface (the paper's Sec. I says so).
- F-02: the inversion is sheet addition; capped/uncapped THz studies exist [C-002].
- Not a registry claim: the sign of Im Gs in Fig. 6(b) appears opposite to the stated e^(-iwt) convention (Methods, Topic 4).

## 6. References

Ref. 12 supports its use. Ref. 18 could not be judged from its abstract. Ref. 33 was not opened. Other records checked match; their content was not checked.

## 7. Methods

The model is sound. Gaps: substrate-thickness handling, noise floor, figure-to-equation consistency, phase sign, replication and data availability. See 05_methods.md.

## 8. What would settle the open questions

Smallest set for the Major findings:

1. Release raw waveforms and inversion code.
2. Re-invert all films with Eq. (5) using each piece's measured D and the complex witness admittance.
3. Measure two different bare pieces against each other for a real floor.

Further: state eta and delta for Fig. 8; vary Te thickness on Bi2Te3 or compare capped and decapped pieces; grow replicates.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: exact three-layer formulation | established |
| A-03: cascaded product fails for two thin films | established |
| C-01: cap indistinguishable from substrate | established in part |
| C-02: transmits 1.00 ± 0.04 | established in part |
| C-03: neglect error 3.6 % at 90 nm | established in part |
| D-01: capped conductance ordered, uncapped not | established in part |
| D-02: capped lineshape ordered, uncapped not | established |
| D-05: cap no obstacle | established in part |
| D-06: more reproducible response | established in part |
| E-04: cascaded result essentially zero | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | exact transfer matrix | 1 | Supported | none | High |
| A-02 | two-layer limits | 1 | Supported | none | High |
| A-03 | cascaded product is not exact | 2 | Supported | none | High |
| A-04 | size of the synthetic error | 1 | Supported | none | Medium |
| A-05 | the construction is commonly used | 1 | Unsupported | Minor | Medium |
| A-06 | thin-film inversion accuracy | 1 | Supported | none | Medium |
| A-07 | cap-neglect criterion | 1 | Supported | none | High |
| A-08 | criterion against exact model | 1 | Cannot Evaluate | Minor | Medium |
| A-09 | when three layers matter | 1 | Partially Supported | Minor | Medium |
| B-01 | matched sample set | 1 | Supported | none | Medium |
| B-02 | substrate index and thickness | 1 | Partially Supported | Minor | High |
| B-03 | systematic floor | 2 | Unsupported | Major | High |
| B-04 | path correction for A642 | 2 | Unsupported | Minor | High |
| B-05 | maximum is not instrumental | 1 | Supported | none | Medium |
| B-06 | parametrization not unique | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | Lorentzian fit quality | 1 | Partially Supported | Minor | Medium |
| B-08 | Fig. 5 reference | 1 | Contradicted | Minor | High |
| B-09 | Fig. 6 gives the film alone | 2 | Partially Supported | Major | High |
| C-01 | cap indistinguishable from substrate | 2 | Partially Supported | Major | High |
| C-02 | witness transmission 1.00 ± 0.04 | 2 | Partially Supported | Major | High |
| C-03 | bound on the neglect error | 2 | Partially Supported | Major | High |
| C-04 | cap negligible at 60 and 90 nm | 2 | Partially Supported | Minor | Medium |
| C-05 | Hoefer shunt | 1 | Supported | none | High |
| C-06 | witness replaces handbook values | 2 | Partially Supported | Minor | Medium |
| C-07 | reference switch | 1 | Supported | none | Medium |
| D-01 | conductance ordering | 2 | Partially Supported | Major | Medium |
| D-02 | lineshape ordering | 2 | Supported | none | Medium |
| D-03 | disorder ordering | 1 | Unsupported | Minor | Medium |
| D-04 | lineshape correlation | 1 | Partially Supported | Minor | Medium |
| D-05 | cap no obstacle | 2 | Partially Supported | Major | Medium |
| D-06 | more reproducible response | 2 | Partially Supported | Major | High |
| D-07 | SnTe literature | 1 | Cannot Evaluate | Minor | Low |
| E-01 | size of Re shift | 1 | Supported | none | Medium |
| E-02 | direction of the shift | 1 | Contradicted | Minor | Medium |
| E-03 | shift within bound | 1 | Partially Supported | Minor | High |
| E-04 | cascaded result on data | 2 | Partially Supported | Major | Medium |
| E-05 | witness admittance suffices | 1 | Supported | none | High |
| F-01 | transport needs decapping | 1 | Partially Supported | Minor | High |
| F-02 | what was missing | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Hoefer, C. Becker, S. Wirth and L. H. Tjeng, Protective capping of topological surface states of intrinsically insulating Bi2Te3, AIP Advances 5, 097139 (2015) | full_text | confirmed |
| C-002 | M. Salehi, M. Brahlek, N. Koirala, J. Moon, L. Wu, N. P. Armitage and S. Oh, Stability of low-carrier-density topological-insulator Bi2Se3 thin films and effect of capping layers, APL Materials (2015) | full_text | confirmed |
| C-003 | W. P. do Prado et al., Comparative analysis of SnTe films: Protecting topological surface states with BaF2 cap layer, Phys. Rev. Materials 9, 054203 (2025) | abstract | unverified |
| C-004 | Y. Okuyama, Y. Sugiyama, S.-I. Ideta, K. Tanaka and T. Hirahara, Appl. Surf. Sci. 398, 125 (2017) | none | unverified |
| C-012 | P. U. Jepsen, Phase Retrieval in Terahertz Time-Domain Measurements: a how to Tutorial, J. Infrared Millim. Terahertz Waves 40, 395 (2019) | metadata | unverified |

## Appendix C: Limits of this review

- Raw data and code were not available. All numerical checks use curves taken from the figures' vector paths.
- Reviewer's inversions assume thin films and N = 3.634. Transfer functions are rebuilt from the plotted Gs; how the sign of Im Gs is taken matters little for the real-index cap sweep.
- How the Fig. 8 cap term and any substrate-thickness correction were built is not stated; the readings above are inferred from the figures.
- The cascaded test assumes delta = 25 nm and real cap indices 3-6; no measured THz index of Te was opened.
- The substrate-thickness estimate is first order and assumes no correction was applied where none is described.
- Refs 33, 10, 11, 13, 14, 16, 19, 27, 31, 32, 38 were not read in full; most background references were not record-checked. Some publisher and repository hosts were not reachable.
- An attempt to read refs 33, 14 and 11 through a page-fetching helper failed and contributed nothing.
