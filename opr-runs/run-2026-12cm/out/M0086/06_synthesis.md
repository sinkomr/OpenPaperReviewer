# Review of "Resistance spot weldability of a 770 MPa TRIP/TWIP medium Mn steel"

| | |
|---|---|
| Paper | arXiv:2612.34940v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistance spot welding of a 1.5 mm Fe-6.3Mn-2.2Al-1.0Si-0.22C steel: a current sweep with dynamic resistance, sections, a hardness traverse, microscopy and three cross-tension tests. The welding window and the hardness profile are shown by the data. The headline comparison with DP600 and DP780 steels is not: the cited benchmark [16] measured tensile shear, while this paper measured cross tension. The failure energies are printed in kJ but Fig. 9a gives joules, and two of the three numbers are energies to the first large load drop, not to the peak load as the method states. The statements that martensite is finest in the fusion zone and that tempering produces the hardness gradient have no measurement behind them.

**In plain language.** The authors welded thin sheets of a new steel and pulled the welds apart. The welds could be made and became much harder in the welded spot. The claim that they do better than two common car steels compares two different kinds of pull test, so it is not shown. The energy figures are a thousand times too large as printed.

## 2. What the paper establishes

- The base sheet has about 30 % austenite (A-01), the stated composition (A-05), and more than 50 % elongation with a tensile strength near 770 MPa for the specimen geometry used (A-03).
- Under the stated schedule, expulsion appears at 6.2 kA and not in the 6.0 kA welds (B-01, B-03); the resistance maximum moves earlier with current (B-07). The resistance traces are a direct and well-presented record of this.
- Hardness rises from about 260 HV to about 500 HV across a narrow HAZ (C-01); the fusion zone is martensitic (C-02, C-06), with visible Al and Mn redistribution (C-04, C-05).
- Three cross-tension welds reach 2.4-2.8 kN and 7-11 mm, with all curves shown (D-01), and partial interfacial fracture with partial pull-out in two (D-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The comparison with DP steels is between different tests (E-01, E-02)

The paper's energies come from cross-tension tests (Sec. 2). The abstract of its benchmark [16] says it investigated "Quasi-static tensile shear mechanical properties" of DP600, DP780 and DP980 spot welds [C-001]. The two tests load a weld differently, so their loads and energies are not interchangeable. The text also quotes no DP value, compares at a 5.8 mm fusion zone although the 6.0 kA nugget of the current series measured 6.29 mm (Fig. 3a; the tested welds were not measured), and states that the alloy's peak load is considerably smaller, yet the abstract says it "performs favourably". Only the abstract of [16] was read, so its thickness and energy values are unchecked; the test type is stated there. Resolution: cross-tension data for DP600 and DP780 at matched thickness, nugget size and energy definition, measured or cited. Until then the comparison should be removed.

### 3.2 Major

#### I-2: Failure energies: unit and definition (D-02)

A 2.8 kN load over 11 mm cannot exceed 31 J, so 13.3-15.9 kJ is impossible. Integrating the curves of Fig. 9a (about +/- 0.3 J):

| Weld | To global peak load (J) | To first large drop (J) | To end of curve (J) | Printed |
|---|---|---|---|---|
| CT-1 | 12.6 | 12.9 | 13.3 | 13.3 kJ |
| CT-2 | 9.3 | 13.3 | 14.7 | 13.3 kJ |
| CT-3 | 15.6 | 15.9 | 19.3 | 15.9 kJ |

CT-2 and CT-3 match the energy to the first large load drop; CT-1's 13.3 is its total (12.9 J up to its drop at 6.76 mm). None follows from one stated rule, and CT-2 does not fit "energy absorbed at the peak load" (Sec. 2), which gives 9.3 J. Resolution: print J, state the limit, and report total energy as well.

![Cross-tension load-displacement curves of the three welds](figures/fig9a.png)

*The area under each curve is the absorbed energy; the whole plot spans only 3 kN by 12 mm (36 J). From Fig. 9a of Rogers et al., arXiv:2612.34940v1; rendered from page 6 of the PDF and cropped to panel (a); nothing else changed.*

#### I-3: TWIP is not demonstrated (A-02)

No twinning observation or stacking-fault estimate appears. The cited source for this composition calls it "a novel low C TRIP-type medium Mn steel", while also estimating an austenite SFE inside the TWIP+TRIP range [C-002]. TWIP may occur; it is not shown, and it is in the title. Resolution: post-deformation EBSD or TEM.

#### I-4: The HAZ hardness gradient is explained without measurements (C-03, C-09; related C-07, Minor)

No lath or grain size is measured, and the BSE fields do not show the HAZ to be coarser than the fusion zone (Fig. 6). A hardness that runs continuously from base metal to fusion zone argues against full austenitisation across the whole HAZ. Tempering is supported only by substitutional diffusion, which is not a signature of it, and the base metal has little pre-existing martensite to temper. The simpler reading, a graded fraction of fresh martensite from intercritical heating, is a hypothesis this review has not tested either; position-resolved EBSD would separate the two (a tempered, fully martensitic HAZ shows no retained austenite or ferrite and has carbides).

## 4. Minor and cosmetic points

- A-04: Fig. 2a gives a 0.2 % proof stress near 530 MPa, not 590 MPa.
- A-06: the Charpy value is from a 4 mm plate in [5], not the 1.5 mm strip.
- B-02: the slopes are 1.95, 0.30 and 0.72 mm/kA, so the rate does not fall steadily.
- B-04, B-06: step heights in Fig. 4 do not support the expelled-volume arguments; the total step at 8.0 kA (about 100 uOhm) is the largest.
- B-05: the 6.0 kA weld had no expulsion, so expulsion does not explain its porosity. Sec. 3.2 elsewhere speaks of expulsion "At welding currents of 6.0 kA and above", which conflicts with Imax = 6.0 kA and should be corrected.
- C-08: Fig. 7k, l show segregation in the HAZ; Fig. 7 element colours swap between rows.
- D-04: CT-1 already differs from the others well before fracture.
- D-05: the 15 uOhm difference is in the initial contact peak, within the spread of the current sweep.
- D-06: the text puts the pull-out on the right of Fig. 10; the figure labels it on the left.
- D-07: the failure order is not established by a post-mortem section.
- E-03: the DP failure mode at 5.8 mm could not be checked. E-04: "guaranteed" plug failure is untested.
- D-01 note: the conclusions give 6.7 mm for CT-1, its displacement at peak load, beside final displacements for CT-2 and CT-3.
- Figs. 6 and 7 are from a 5.2 kA weld, not the 6.0 kA used elsewhere; Fig. 3a's axis reads "diamter".

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

[16] does not support the cross-tension comparison (abstract read). [5] supports the Charpy number for a plate of the same composition (preprint read). Other references were checked as records only; no retraction or correction was reported.

## 7. Methods

The resistance traces and the dense hardness traverse are sound, and all cross-tension curves are shown. Gaps: one weld per current; no uncertainties; cross-tension specimen and fixture under-described; nugget size of tested welds not measured; qualitative EDS; no data statement.

## 8. What would settle the open questions

1. Cross-tension benchmarks for DP600 and DP780 on a like-for-like basis (resolves the Critical findings, together with item 2).
2. Corrected energy units and a stated integration limit, with raw curves.
3. EBSD across one 6.0 kA HAZ with phase fractions, block sizes and carbide check.
4. Post-deformation microscopy of the base metal for twins.
5. Repeated welds per current; nugget size on the cross-tension welds.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: TRIP and TWIP | established in part |
| A-03: ductility and UTS | established |
| B-01: Imax and expulsion | established |
| C-01: hardness to about 500 HV | established |
| C-02: martensite hardening | established |
| C-03: martensite size gradient | established in part |
| C-04: re-segregation | established |
| D-01: maximum load and displacement | established |
| D-02: failure energies | established in part (as joules; limits not as stated) |
| E-01: comparable to DP600 and DP780 | not established |
| E-02: performs favourably | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 30/70 phase fractions | 1 | Supported | none | High |
| A-02 | TRIP and TWIP | 2 | Partially Supported | Major | Medium |
| A-03 | >50 % ductility, 770 MPa UTS | 1 | Supported | none | Medium |
| A-04 | 590 MPa yield | 1 | Contradicted | Minor | Medium |
| A-05 | composition | 1 | Supported | none | High |
| A-06 | Charpy values | 1 | Partially Supported | Minor | High |
| B-01 | Imax 6.0 kA | 1 | Supported | none | Medium |
| B-02 | growth at decreasing rate | 1 | Partially Supported | Minor | High |
| B-03 | 6.2 kA drop from expulsion | 1 | Supported | none | Medium |
| B-04 | less expelled at 6.8 kA | 2 | Partially Supported | Minor | Medium |
| B-05 | porosity from expulsion | 2 | Contradicted | Minor | High |
| B-06 | fewer defects at 8.0 kA | 2 | Unsupported | Minor | Medium |
| B-07 | earlier nugget formation | 1 | Supported | none | Medium |
| C-01 | hardness to 500 HV | 1 | Supported | none | High |
| C-02 | martensite hardening | 1 | Supported | none | High |
| C-03 | martensite size gradient | 2 | Partially Supported | Major | High |
| C-04 | re-segregation | 1 | Supported | none | Medium |
| C-05 | FZ segregation | 1 | Supported | none | Medium |
| C-06 | FZ EBSD | 1 | Supported | none | High |
| C-07 | full austenitisation of HAZ | 2 | Partially Supported | Minor | Medium |
| C-08 | no HAZ segregation | 1 | Contradicted | Minor | Medium |
| C-09 | tempering in HAZ | 2 | Unsupported | Major | High |
| D-01 | 11 mm, 2.8 kN | 1 | Supported | none | High |
| D-02 | failure energies | 2 | Partially Supported | Major | High |
| D-03 | fracture modes | 1 | Supported | none | Medium |
| D-04 | mode controls curves | 2 | Partially Supported | Minor | Medium |
| D-05 | resistance peak explains CT-1 | 2 | Unsupported | Minor | Medium |
| D-06 | pull-out on right | 1 | Contradicted | Minor | High |
| D-07 | failure sequence | 2 | Unsupported | Minor | Medium |
| E-01 | energies comparable to DP steels | 2 | Unsupported | Critical | Medium |
| E-02 | favourable vs DP steels | 2 | Unsupported | Critical | Medium |
| E-03 | DP welds failed interfacially | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | plug failure guaranteed | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pouranvari & Marashi, STWJ 15, 149 (2010) | abstract | confirmed |
| C-002 | Kwok et al., Metall. Mater. Trans. A 54, 4128 (2023), read as arXiv:2301.01190v1 | full_text | confirmed |

## Appendix C: Limits of this review

- Citation verification is "all" for the two sources the review relies on; one of them, [16], only at abstract level.
- Full text of [16] not reached (OpenAlex, arXiv, web search, ResearchGate, publisher); thickness, energies and failure modes there are unchecked.
- [5] was read as its preprint.
- [15], [18], [22], [23] and other references were not read; VDEh SEP1220-2, ISO 14272 and the specimen-geometry question were not checked. The ad hoc checklist items are unverified judgement.
- Curve values are digitised from the figures; raw data are not available.
