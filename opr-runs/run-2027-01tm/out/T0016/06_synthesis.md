# Review of "Universal Negative Correlation between Nonreciprocity and Superconducting Transition Width in FeTe-Based Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.07116v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that, in FeTe-based heterostructures, the magnetochiral anisotropy coefficient gamma falls as the superconducting transition width ΔT grows, whatever the top layer, and explains this by interfacial disorder. A downward trend is present in the compiled points, and bare FeTe films clearly respond far more weakly. The stronger statements (universality, ΔT as the dominant and unifying parameter, top-layer independence, disorder as the cause) are not established. The most important reason is that the compared quantity, the largest measured gamma, diverges near TBKT and scatters widely at fixed ΔT, while cited data show changes of several-fold when only the top layers change (I-1, I-2).

**In plain language.** Some layered superconductors let current pass slightly more easily one way than the other. The authors say this effect is stronger when the material becomes superconducting over a narrower temperature range. That tendency is visible, but it is loose, and the data do not show that it is a general law or that disorder causes it.

## 2. What the paper establishes

- A range of films was measured, and the second harmonic has the expected angle and field-parity behaviour in the one film shown (A-01, A-05, A-03).
- Bare FeTe films show gamma more than an order of magnitude below a heterostructure of similar ΔT, also at equal T − TBKT (C-01, C-02).
- In three SnTe/FeTe films the maximum gamma falls from 23 to 2.4e-3 A^-1 T^-1 m as ΔT rises from 1.4 to 7.3 K (B-03, B-04, B-05).
- The Pb1-xSnxTe series keeps ΔT below 2.5 K with gamma within a factor of about four (D-01); the new 4-TL CrTe2 film is comparable to earlier ones (D-04).
- The clean limit of Eq. (4) matches prior theory (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The trend is real but loose, and depends on how "maximum gamma" is chosen (E-01, E-03, E-04)

Digitized from Fig. 4a (reading uncertainty about ±0.05 K, ±0.5e-3): the rank correlation of the 27 heterostructure points is about −0.84, but for the 15 points with ΔT < 2.6 K it is −0.65, and gamma there spans 15 to 56e-3. Gamma diverges as (T − TBKT)^-1.5, so its maximum is set by how close to TBKT a usable signal exists. In [19] one film gives 64e-3 at 11.15 K and 42e-3 at 11.20 K [C-002]. Fig. 4b rescales by (T − TBKT)^1.5, but at ΔT of 1.4 to 1.8 K it still spreads by a factor of 2.4, and Sample #3's flat gamma does not obey that law. TBKT, resistance, composition and current vary with ΔT, with no multivariate analysis. What would resolve it: prefactors with uncertainties for every film and a regression on all recorded variables.

![Fig. 4 of the paper](figures/fig4.png)

*Look at the vertical spread at fixed ΔT, and at the two orange diamonds at ΔT = 3.2 K. From Fig. 4 of Wang et al., arXiv:2611.07116v1; cropped and rescaled.*

#### I-2: Top-layer independence conflicts with cited data (E-02, G-01)

The two "ZrTe2/FeTe" points (about 6 and 24e-3 at one ΔT) are different structures: [23] obtains the higher value by adding a monolayer of CrTe2 [C-003] (arXiv v4). [18] finds about a tenfold drop on thinning Bi2Te3 from 15 to 1.5 nm at almost the same TBKT [C-001]; the paper assigns these two films different ΔT, which could not be checked without [18]'s supplement. The narrower statement that stands is that no monotonic top-layer effect is visible within the paper's own Pb1-xSnxTe films. The reconciliation claim holds only for part of the earlier results.

#### I-3: Disorder is inferred, not measured, and interfacial quality is not tested (F-03, G-02)

No film has a disorder or interface-quality measure other than ΔT itself; STEM is shown for one film. Films #1-#3 differ in Sn/Te flux ratio and normal resistance. No diode measurement is reported. Controlled, independently measured disorder at fixed composition would settle it.

#### I-4: The model curve does not discriminate (F-04)

Eq. (4) with the quoted parameters gives R^2 of about 0.48 against the digitized Fig. 4b, no better than a two-parameter power law (0.49) or a + b/ΔT (0.51). Parameters have no uncertainties or independent values, and the derivation is not supplied.

#### I-5: Bare FeTe is not a pure inversion-symmetry control (C-03)

A film on SrTiO3 already lacks inversion symmetry, has non-zero gamma, and differs from the heterostructures in more than one way. The top layer matters; the mechanism is not isolated.

#### I-6: Figs. 1d, 1e and 1f do not reconcile in magnitude (B-02)

At 12.10 K and 1 T, Fig. 1d gives R2w = 1.05 mOhm and Fig. 1f gives Rw = 2Rxx of about 1.3 Ohm, so R2w/Rw is about 0.8e-3; Figs. 1e and 1g imply 10e-3 to 12e-3. The factor is about 14 (5 to 25 across the width of the plotted line). A temperature offset of about 0.2 K between the run of Fig. 1f and that of Figs. 1d-1e would remove it, but none is stated, and no current is given for Fig. 1f. It matters because every gamma rests on this ratio.

#### I-7: The 10-TL CrTe2 comparison is contradicted by its source (D-05)

The new film gives 16.61e-3; the film in [19] it is called comparable to reaches 64.3e-3 [C-002]. That value, measured 0.11 K above TBKT, is not plotted (the paper's R^2 rule might exclude it, but it does not say so), and the [19] points that are plotted (33 to 44e-3) are still at least twice 16.61e-3.

## 4. Minor and cosmetic points

- The cited data DOI was not registered on 2027-01-02 (A-06) [C-012].
- x = 0.72 is a calculated value in [51], not an ARPES result; bulk crystals are inverted at x = 0.4 [C-005], [C-009] (D-03), which also loosens the topology comparison (D-02).
- The plotted Eq. (4) curve is about half the computed value at ΔT = 7.5 K; alpha must be 0.41 kB, not 0.41 J/K; the curve extends below ΔT_clean (F-05).
- Fig. 4a has 16 Pb1-xSnxTe circles against 15 films listed; a CrTe2-capped point is labelled ZrTe2/FeTe (E-05).
- The Bi2Te3 comparison omits that [18]'s own spread is a thickness effect (D-06).
- The diode-device framework is outlook only (G-03).
- Not evaluable for want of the supplement: RHEED, interdiffusion, Aslamazov-Larkin fits, the SnTe thickness series, the derivation (A-02, A-04, B-01, B-06, F-01).

## 6. References

[16] supports its use [C-004]. [18] supports the plotted value in part, but its thickness effect runs against the general claim [C-001]. [19] supports the 3-TL/5-TL comparison as far as plotted and not the 10-TL one [C-002]. [23] supports the values, not the single label [C-003]. [51] supports a transition, with 0.72 from theory [C-005]. [49] (as preprint) supports FeTe superconductivity [C-008].

## 7. Methods

Sound: angle and field-parity checks on the second harmonic; a broad film set; a bare-FeTe control compared at similar ΔT. Gaps: no geometry, current-linearity test or uncertainties; "maximum gamma" as the compared quantity; BKT and Aslamazov-Larkin fit details; literature points measured at different currents; no independent disorder measure; no fit statistics for the model.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Publish a table of all films: TBKT, Tc,m, ΔT, sheet resistance, width, current, gamma(T), with uncertainties and sources.
2. Reconcile Figs. 1d-1f with raw R1w and R2w.
3. Compare fitted prefactors at equal T − TBKT and run a multivariate analysis.
4. Vary disorder deliberately at fixed composition and measure it.
5. Use a symmetric-structure control for inversion breaking.
6. State what was fitted in Eq. (4), and supply the derivation and supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: 25-UC FeTe film values | established |
| C-03: inversion breaking confirmed essential | established in part |
| E-01: negative correlation of gamma with ΔT | established in part |
| E-02: insensitivity to top-layer properties | established in part |
| E-03: ΔT is the dominant parameter | established in part |
| E-04: universality | established in part |
| F-03: interfacial disorder controls gamma | established in part |
| F-04: model agrees with data | established in part |
| G-01: unifying parameter and reconciliation | established in part |
| G-02: interfacial quality over material choice | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | family of heterostructures | 1 | Supported | none | High |
| A-02 | crystalline quality | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | sharp interface in STEM | 1 | Supported | none | High |
| A-04 | no interdiffusion | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | field-odd, angle-dependent second harmonic | 1 | Supported | none | High |
| A-06 | data availability | 1 | Contradicted | Minor | High |
| B-01 | Sample #1 transition temperatures | 1 | Cannot Evaluate | Minor | Medium |
| B-02 | Sample #1 gamma near TBKT | 2 | Partially Supported | Major | Medium |
| B-03 | no signal below TBKT | 1 | Supported | none | High |
| B-04 | Samples #2 and #3 values | 1 | Supported | none | Medium |
| B-05 | trend across three SnTe films | 2 | Supported | none | High |
| B-06 | SnTe thickness series | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | 25-UC FeTe film values | 2 | Supported | none | High |
| C-02 | other FeTe films | 2 | Supported | none | Medium |
| C-03 | inversion breaking confirmed essential | 2 | Partially Supported | Major | Medium |
| D-01 | Pb series range | 2 | Supported | none | High |
| D-02 | topology and lattice constant not primary | 2 | Partially Supported | Minor | Medium |
| D-03 | topological transition near x = 0.72 | 1 | Partially Supported | Minor | High |
| D-04 | 4-TL CrTe2 comparable to [19] | 2 | Supported | none | Medium |
| D-05 | 10-TL CrTe2 comparable to [19] | 2 | Contradicted | Major | Medium |
| D-06 | Bi2Te3 against prior study | 2 | Partially Supported | Minor | Medium |
| E-01 | negative correlation of gamma with ΔT | 2 | Partially Supported | Major | High |
| E-02 | insensitivity to top-layer properties | 2 | Partially Supported | Major | Medium |
| E-03 | ΔT is the dominant parameter | 2 | Partially Supported | Major | Medium |
| E-04 | universality | 3 | Partially Supported | Major | Medium |
| E-05 | compilation of all studied films | 1 | Partially Supported | Minor | Medium |
| F-01 | disorder broadens ΔT in the model | 2 | Cannot Evaluate | Minor | Medium |
| F-02 | clean limit matches prior theory | 1 | Supported | none | High |
| F-03 | interfacial disorder controls gamma | 2 | Partially Supported | Major | Medium |
| F-04 | model agrees with data | 2 | Partially Supported | Major | High |
| F-05 | curve drawn with quoted parameters | 1 | Partially Supported | Minor | Medium |
| G-01 | unifying parameter and reconciliation | 2 | Partially Supported | Major | Medium |
| G-02 | interfacial quality over material choice | 2 | Partially Supported | Major | Medium |
| G-03 | framework for diode devices | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Yasuda et al. (doi:10.1038/s41467-019-10658-3) | full_text | confirmed |
| C-002 | Z. J. Yan et al. (doi:10.1002/adma.202520598) | full_text | confirmed |
| C-003 | S. Islam et al. (arXiv:2504.20393) | full_text | confirmed |
| C-004 | S. Hoshino et al. (doi:10.1103/PhysRevB.98.054510) | full_text | confirmed |
| C-005 | Z.-J. Yan et al. (arXiv:2607.17539) | full_text | confirmed |
| C-008 | Z.-J. Yan et al. (doi:10.1038/s41586-026-10321-0) | full_text | confirmed |
| C-009 | S.-Y. Xu et al. (doi:10.1038/ncomms2191) | full_text | confirmed |
| C-010 | L. Benfatto (doi:10.1103/PhysRevB.80.214506) | full_text | confirmed |
| C-012 | DOI handle registry lookup for the data deposit cited as [63] (doi:10.5281/zenodo.22035622) | full_text | confirmed |

## Appendix C: Limits of this review

- The paper's Supplemental Material (a placeholder, "at XXXXX") and its data deposit were not available.
- [18] supplement not reachable; [23], [16], [49], [55], [62] read as arXiv versions.
- Values from figures were digitized by eye from renders of 300 dpi or more; the embedded figures are about 200 to 220 ppi.
- References [1]-[14], [17], [20], [24]-[48] and others without identifiers were not checked; [21] and [22] had only their records checked, so no statement here rests on them.
- All phases ran with web access; some hosts were blocked.
