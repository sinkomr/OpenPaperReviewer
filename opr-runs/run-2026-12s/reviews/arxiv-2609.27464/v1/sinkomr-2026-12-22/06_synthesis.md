# Review of "Investigation of Hopping Conduction and Its Impact on the Subthreshold and Transition Region Transport in Oxide Semiconductor Transistors by Magneto-Transport Measurements"

| | |
|---|---|
| Paper | arXiv:2609.27464, v1 |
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

The paper compares crystalline 3 nm In2O3 and amorphous 8 nm IZO transistors with gated Hall measurements and 2 K magnetoresistance (MR), and converts the MR into a subgap density of states (DOS) and a localization radius. The device data (transfer curves, subthreshold swing, mobilities, raw MR) largely stand. The DOS, the localization radius and the factor of more than 100 between the materials do not. The most important reason is that the quoted radius and DOS put into the printed eq. 6 give MR far larger than measured, and the IZO energy axis fails gate charge balance. Separately, the points fitted in Fig. 5a,b do not all match the raw MR of Fig. 4 at the stated gate voltages; for IZO this looks like wrong labels.

**In plain language.** The authors measured how two kinds of thin transistor materials change resistance in a magnetic field. They then used a formula to count the defect states in each. The counts do not agree with the printed formula or with how much charge the gate can supply, so they cannot be relied on. Some plotted data also do not match the raw measurements in the same paper. The higher mobility of the crystalline material is well shown.

## 2. What the paper establishes

- In2O3 crystallizes on annealing while IZO stays amorphous (A-01).
- In2O3 has field-effect and Hall mobilities several times those of IZO (A-02, A-03, B-04, B-05, D-03).
- SS saturates near 40 mV/dec below 100 K in both (A-05).
- The Hall measurement uses separate voltage probes and both field polarities (B-01), and In2O3 nHall is linear in gate voltage (B-06).
- The single-carrier bias direction follows from eq. 1 (B-07).
- The measured transition width is 0.91 V (IZO) and 0.61 V (In2O3) for one device each (D-01).
- The raw MR in Fig. 4 is a substantial data set: negative at low field, with a positive high-field part at low gate voltage that is far larger in IZO (C-01, in part). Showing it is what allows the fits to be checked.

## 3. Main problems

### 3.1 Critical

#### I-1: The DOS and localization radius are not established (C-08, C-09, C-14)

Eq. 6 with the plotted a and DOS gives Delta R/R of roughly 85 (In2O3) to 1000 (IZO) at 14 T, against at most about 2 measured (this review's calculation, assuming T0 = 14/(kB DOS a^2) in SI units). For IZO near the DOS peak, rc is about equal to a and a is far larger than the magnetic length, outside the model's regime. The IZO states need more gate swing than was applied (I-3). Even taken at face value the DOS ratio is 160 at the peaks, 46 integrated and about 3 to 300 at fixed energy. The paper's equations may be misprints, but it gives no other expression. Resolution: the expressions actually fitted, all fit parameters with uncertainties, R(T), and an independent DOS method.

### 3.2 Major

#### I-2: Fitted MR data do not all match the raw MR (C-07)

At 14 T the In2O3 points of Fig. 5a differ from Fig. 4 at the same VGS by 0.03-0.09 (reading error 0.01). The IZO points labelled -1.2 to -1.7 V in Fig. 5b do not match Fig. 4g at those voltages (+0.13 against -0.22 at -1.2 V), but at high field coincide with its curves for -1.50 to -1.70 V, so the labels appear wrong. IZO region I agrees. The model curves do follow the plotted points. Resolution: correct the labels, overlay raw curves and fits at identical VGS and release the data.

#### I-3: Printed model and derived quantities are inconsistent (C-06, C-10, C-11)

Eq. 3 equals -1 at zero field. Eq. 6 uses the three-dimensional exponent 3/4 although T0 and rc are two-dimensional; a 2D study writes T0/T [C-002]. 'Total DOS more than two orders larger' conflicts with the annotated integrals (46x). For IZO, the plotted states would need about 1.4-1.6 V of gate swing through eq. S6, against the 0.8 V used; the trapped charge alone exceeds it.

#### I-4: Hopping identification is incomplete (C-03, C-04)

Low-field MR is negative in all regimes; no temperature dependence of resistance or MR is shown, and nothing probes the mechanism at 300 K, where VTR is defined. MR is at 2 K only, although the abstract says various temperatures. A percolation analysis of IGZO, arguing from its high mobilities, finds hopping unlikely to dominate in amorphous oxides [C-013]; it does not address 2 K subthreshold data.

#### I-5: Two-carrier fit is weak support for localized states (B-10)

The plotted free and localized densities with eq. 1 require a mobility ratio near 0.4 (0.31-0.49) at VGS = 3 V, not what hopping carriers at 2 K would show. The ratio is not reported.

#### I-6: Extended states in the amorphous film (C-15)

The claim rests on the unestablished radius. Its cited source [C-007] reports a localization crossover in a-InGaZnO4 alone, with stronger localization at stronger disorder.

#### I-7: Attribution of transition width, VDD and disorder (D-02, D-04, D-05)

Thickness, composition and mobility differ together. SS at 300 K is lower for IZO (66) than for In2O3 (72 mV/dec), which does not indicate a far larger trap density. VDD is not measured. The narrower statement that this In2O3 device has a 0.30 V narrower transition region stands.

## 4. Minor and cosmetic points

- The IZO SS-ID curves at 4 K do differ with channel length (A-04).
- Band tails are not tested quantitatively, and ref. 8 does not address them (A-06).
- Data above 2 K extend below the stated cut-offs (B-03); ASTM F76 compliance is not shown (B-02).
- The error in eq. 1 grows as muLoc/muFree falls, not rises (B-08).
- A two-carrier origin of the Hall nonlinearity is one reading among several (B-09).
- In2O3 region I positive MR grows with gate voltage (C-01).
- Weak localization is not fitted (C-02); the MR is two-terminal with no VDS stated (C-05).
- Fit-function parameters are missing (C-12), no SS is computed from the tail (C-13), and accuracy of the MR route is unvalidated (C-16).
- Priority claim not verifiable (D-06). Refs. 8-10 do not concern Si MOSFET transport and ref. 2 is a Ga2O3 power device (E-01).
- The DOI given for ref. 19 belongs to a different book [C-014, record only].
- Ref. 21 has a published correction, whose content was not read.

## 6. References

Refs. 11 and 24 support their use; 20, 21 and 22 support it in part; 8 and 23 do not; 19 could not be read. Ref. 24 reports transition widths below 80 mV for crystalline-channel FETs, far below 0.61 V here, possibly by a different definition [C-005].

## 7. Methods

Hall measurement and structural characterization are largely sound (Topics 1, 2). The MR lacks VDS, linearity, sweep and temperature information (Topic 3). The fitting and energy conversion have the problems of I-1 to I-3 (Topic 4). The two DOS routes give different shapes for IZO (Topic 5). No data or code statement (Topic 6).

## 8. What would settle the open questions

1. (Resolves I-1 and I-2) Release the raw MR and fitting code; overlay data and fits at identical VGS.
2. (Resolves the Critical findings) Refit with corrected 2D expressions, report a, DOS, V0 with uncertainties and check rc much larger than a.
3. R(T) at fixed VGS from 2 K upward, to test the Mott or Efros-Shklovskii law and give an independent a.
4. Independent DOS (multi-frequency C-V) and charge-balance check.
5. Thickness-matched as-deposited and annealed In2O3 to isolate disorder.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: MR distinguishes mechanisms | established in part |
| C-04: Hopping dominates transition/subthreshold | established in part |
| C-07: VRH model describes regions I-II | established in part |
| C-08: New MR DOS extraction method | not established |
| C-09: DOS over 100x lower in In2O3 | not established |
| C-14: Smaller localization radius | not established |
| D-03: In2O3 higher mobility | established |
| D-04: Lower VDD from lower DOS | established in part |
| D-05: Disorder critically influences operation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In2O3 crystallizes, IZO amorphous | 1 | Supported |  | High |
| A-02 | In2O3 muFE | 1 | Supported |  | Medium |
| A-03 | IZO muFE | 1 | Supported |  | High |
| A-04 | SS independent of Lch | 1 | Partially Supported | Minor | Medium |
| A-05 | SS saturates below 100 K | 1 | Supported |  | High |
| A-06 | Saturation indicates band tails | 1 | Partially Supported | Minor | Medium |
| B-01 | Gated Hall avoids contact resistance | 1 | Supported |  | High |
| B-02 | Hall bar meets ASTM F76 | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Data above turn-on cut-off | 1 | Partially Supported | Minor | High |
| B-04 | In2O3 Hall mobility | 1 | Supported |  | High |
| B-05 | IZO Hall mobility | 1 | Supported |  | High |
| B-06 | In2O3 nHall linear in VGS | 1 | Supported |  | High |
| B-07 | Single-carrier bias direction | 1 | Supported |  | High |
| B-08 | Error grows with muLoc/muFree | 1 | Contradicted | Minor | High |
| B-09 | Nonlinearity means two carriers | 2 | Partially Supported | Minor | Medium |
| B-10 | Fit indicates high localized density | 2 | Unsupported | Major | Medium |
| C-01 | MR sign pattern by region | 1 | Partially Supported | Minor | High |
| C-02 | Region III is weak localization | 2 | Partially Supported | Minor | Medium |
| C-03 | MR distinguishes mechanisms | 2 | Partially Supported | Major | Medium |
| C-04 | Hopping dominates transition/subthreshold | 2 | Partially Supported | Major | Medium |
| C-05 | Two-terminal setup avoids loading | 1 | Partially Supported | Minor | Medium |
| C-06 | MR model equations | 2 | Contradicted | Major | High |
| C-07 | VRH model describes regions I-II | 2 | Partially Supported | Major | Medium |
| C-08 | New MR DOS extraction method | 2 | Unsupported | Critical | High |
| C-09 | DOS over 100x lower in In2O3 | 2 | Unsupported | Critical | Medium |
| C-10 | Total DOS over 100x larger | 2 | Contradicted | Major | High |
| C-11 | DOS and a versus energy | 2 | Contradicted | Major | High |
| C-12 | Exponential plus Gaussian decomposition | 2 | Partially Supported | Minor | Medium |
| C-13 | Tail causes SS saturation | 2 | Unsupported | Minor | Medium |
| C-14 | Smaller localization radius | 2 | Unsupported | Critical | Medium |
| C-15 | More extended states in amorphous | 2 | Unsupported | Major | High |
| C-16 | MR DOS more accurate | 2 | Unsupported | Minor | High |
| D-01 | VTR 0.91 vs 0.61 V | 1 | Supported |  | Medium |
| D-02 | VTR difference from DOS | 2 | Unsupported | Major | High |
| D-03 | In2O3 higher mobility | 1 | Supported |  | High |
| D-04 | Lower VDD from lower DOS | 2 | Partially Supported | Major | High |
| D-05 | Disorder critically influences operation | 2 | Partially Supported | Major | Medium |
| D-06 | First such method | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Si MOSFET contrast citations | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Raikh and Wessels 1993 | abstract | confirmed |
| C-002 | MoS2 2D Mott VRH preprint, arXiv:1801.08932 | full_text | confirmed |
| C-003 | Avci et al. 2013 | abstract | confirmed |
| C-004 | Zeng et al. 2022 | abstract | confirmed |
| C-005 | Jana et al. 2025 | abstract | confirmed |
| C-006 | Beckers 2025 | abstract | confirmed |
| C-007 | Mukherjee and Rao 2017 | abstract | confirmed |
| C-008 | Dill et al. 2025 | abstract | confirmed |
| C-009 | Likovich et al. 2009 | abstract | confirmed |
| C-010 | Jia et al. 2022 | abstract | confirmed |
| C-011 | Xia et al. 2024 | abstract | confirmed |
| C-012 | Huh et al. 2026 | abstract | confirmed |
| C-013 | Nenashev et al., arXiv:1907.05107 | full_text | confirmed |
| C-014 | DOI record given for ref. 19 | metadata | unverified |
| C-015 | Book record for ref. 19 (Shklovskii and Efros 1984) | metadata | unverified |

## Appendix C: Limits of this review

- Values were read from figures; no raw data were available. The reading that Fig. 5b is mislabelled is an inference from matching curves; the labels of Fig. 4g could instead be wrong.
- Most sources were read as abstracts only. Ref. 19 (book) and ref. 20's equations were not read; the erratum of ref. 21 was not read; ASTM F76 was not opened.
- The 3D form of the orbital term rests on this review's scaling argument, not on an opened source.
