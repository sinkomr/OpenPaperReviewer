# Review of "Moiré based strain analysis in wurtzite GaAs – rock-salt (Pb,Sn)Te core/shell nanowires grown by molecular beam epitaxy"

| | |
|---|---|
| Paper | arXiv:2605.06603, v2 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images (Pb,Sn)Te shells on wurtzite GaAs nanowires and compares misfit-dislocation and moiré spacings with lattice-mismatch formulas to assess shell strain. The growth, the core/shell morphology, regularly spaced interface defects at x = 0.53 and transverse moiré fringes of about 4.5 nm are supported. The quantitative strain analysis is not: the calculated distances for the direction across the wire are ten times too large for the stated inputs (ångström values labelled nm), that table and the PbTe axial row pair the wrong lattice planes, and the conclusions cite dislocation data that the paper says could not be measured and state an inequality opposite to Table 1. The findings are Major, not Critical: a narrower reading (large, though not shown to be complete, relaxation at x = 0.53, and some residual strain) survives.

**In plain language.** The authors coated thin semiconductor wires with another crystal and used the stripe patterns seen in an electron microscope to judge how stretched the coating is. The images are informative. Several numbers and two conclusions built on them do not hold as written, and need to be recalculated.

## 2. What the paper establishes

- Two-chamber MBE growth of (Pb,Sn)Te shells on wz GaAs wires, largely continuous with visible breaks (A-01, A-03, A-05), and the quoted 1.7–4% axial mismatch range from earlier work (A-02). The platform statement is reasonable (A-07).
- HR-TEM, STEM and GPA were applied (B-01).
- The dislocation and moiré formulas are standard (C-02, D-01), and moiré is a sensible substitute where the transverse dislocations cannot be imaged (C-09).
- In the x = 0.53 fragment of Fig. 3a the dislocation spacing rises from about 15 nm at the edge to about 21 nm inward (C-04).
- Transverse moiré periods are much shorter than axial ones (D-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Wrong units and plane pairs in the tables (C-07, C-08, D-02)
Table 2 inputs give 1.995 × 3.23 / (3.23 − 1.995) = 5.22 Å, printed as 5.21 **nm**; the dislocation column is likewise in Å. The agreement with the observed 4.5–4.6 nm therefore does not follow from the calculation (and the text's 5.20–4.75 nm range differs from the table's 5.21–5.33). The 1.995 Å spacing is along the interface normal in Fig. 2a; the transverse plane in the interface is GaAs (10-10), 3.451 Å [C-002]. The PbTe "axial" row uses that 3.45 Å spacing, giving 4.85 nm and a 6.2% mismatch, whereas PbTe has the smallest axial mismatch (1.7%; 19.4 nm expected, 20.2 ± 2.3 nm measured in the cited earlier work [C-001]). Strain columns have no definition, and a PbTe tangential strain is listed with no moiré observed.

Review calculation with 3.451 Å and the Table 1 shell spacings: transverse moiré 4.6 nm (x = 0.53), 4.2 nm (0.63), 5.0 nm (PbTe). The observation therefore survives a corrected analysis for x = 0.53. **Resolve by** republishing both tables with planes, constants, formula, units and uncertainties.

#### I-2: Conclusions on strain do not follow from the results (E-01, E-02, E-03, E-04)
The conclusions cite tangential dislocation spacings, but Sec. 3 states they could not be measured; [001] is the radial direction in Fig. 2a. They say axial values are smaller than calculated, but all three Table 1 values are larger (15.19/15.12, 13.78/11.07, 4.99/4.85 nm). Swapping "axial" and "tangential" would repair the wording but then relies on the faulty Table 2. What remains: the x = 0.53 transverse moiré period is consistent with a largely relaxed shell, and uneven spacing suggests local residual strain. Table 1 compares with the measured, already strained, shell spacing; for a relaxed x = 0.53 shell the axial dislocation distance would be about 11 nm (review calculation), so 15–17 nm points to incomplete axial relaxation.

#### I-3: Dislocation spacings and features (B-02, C-06)
For x = 0.53 the shown images give intervals of 13–21 nm, mean about 17 nm over ten intervals, against a quoted 15.19 nm with no count or uncertainty. For x = 0.63 the only image has eight circled features with a mean interval of 5.8 nm, against 13.78 nm tabulated; counting the four joined ones once gives about 10 nm, and about 13 nm needs the right-hand pair merged too. For PbTe, features 5–6 nm apart along the axis are three to four times denser than a 1.7% mismatch allows, so they are not shown to be a misfit array.

![Fig. 4a: clustered and irregular circled features](figures/fig4a.png)

*Eight circled features in the x = 0.63 sample; note the overlapping cluster. From Fig. 4(a) of Wojcik et al., arXiv:2605.06603v2; CC BY 4.0; cropped from Fig. 4.*

**Resolve by** lattice-resolved Burgers circuits, a counting rule and interval lists.

#### I-4: Moiré method and strain estimate not demonstrated (A-06, D-03, D-04, D-07)
Only one axial period marker (about 15.4 nm, x = 0.53) is shown per panel; no averages or measured axial moiré column exist, and 15.4 nm cannot discriminate 15.19 from 15.44 nm. No strain from moiré is validated against GPA or diffraction, and tabulated strains are not traceably derived from dislocations or moiré. The effect of shell fragments on strain rests on one fragment. Estimating relaxation from moiré spacing is established [C-005]; the paper shows it is feasible on these wires, not how accurate it is. **Resolve by** FFT-averaged periods and GPA strain on the same segments.

## 4. Minor and cosmetic points

- A-04: x = 0.63 looks rougher, but mismatch differs little from x = 0.53; cause not isolated. x = 0.62 in the text vs 0.63 in the caption.
- A-08: ref. 7 is theory; the SnTe observation is Tanaka et al. [C-004].
- A-09: no shell-versus-film defect comparison is shown.
- B-03: a FFT from ~6 nm squares shows matching only to a few percent.
- C-01: 15.19 nm has no count or uncertainty; the paper itself reports a 15–20 nm spread.
- C-03: agreement of 15.1 with 15.19 nm uses the measured (strained) shell spacing and is uncertain (rounding alone: 12.8–17.2 nm); a relaxed x = 0.53 shell would give about 11.1 nm.
- C-05: "less strained near the edge" rests on one fragment.
- D-06: Fig. 2b is viewed along the transverse direction and cannot show the transverse mismatch.
- The axial red bars in Fig. 5 measure about 13.9 nm against the scale bars, labelled 15.4 nm.
- Refs. 5 and 37 are duplicates.

## 6. References

Ref. 12 supports what it is cited for and supplies the values that expose the table errors [C-001]. Ref. 7 does not support the observation attributed to it [C-003]. Refs. 14 and 15 were read as abstracts only [C-006, C-007]; ref. 13 only as a record [C-008, unverified]. Refs. 7 and 8 carry published corrections.

## 7. Methods

Imaging is appropriate and the x = 0.53 images are informative. Gaps: plane pairing, units, defect counting, moiré statistics, strain definition and uncertainty, composition and wire counts, data only on request.

## 8. What would settle the open questions

1. Recalculated tables with correct planes, units, constants, formula and uncertainties (resolves I-1 and much of I-2; smallest necessary set, with item 2).
2. Rewritten conclusions matching those tables.
3. Interval lists and lattice-resolved images for Fig. 4 features.
4. FFT moiré periods and GPA strain on the same segments, several wires per composition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: two-system MBE growth | established |
| A-05: quasi-continuous shells | established |
| A-06: fragments give uneven strain | established in part |
| B-01: TEM, STEM, GPA used | established |
| B-02: dislocations and moiré from mismatch | established in part |
| D-04: moiré as alternative strain estimate | established in part |
| D-07: features used to estimate strain | established in part |
| E-03: tangential relaxation | established in part |
| E-04: residual strain proven | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two-system MBE growth | 1 | Supported | none | High |
| A-02 | Axial mismatch range | 1 | Supported | none | High |
| A-03 | Shell thickness and core diameter | 1 | Supported | none | Medium |
| A-04 | Roughness attributed to mismatch | 2 | Partially Supported | Minor | Medium |
| A-05 | Quasi-continuous shells | 1 | Supported | none | High |
| A-06 | Fragments and uneven strain | 2 | Partially Supported | Major | Medium |
| A-07 | Platform for TCI surfaces | 1 | Supported | none | Medium |
| A-08 | Observation attributed to ref. 7 | 1 | Partially Supported | Minor | High |
| A-09 | Quality beyond thin films | 2 | Unsupported | Minor | Medium |
| B-01 | Techniques used | 1 | Supported | none | High |
| B-02 | Dislocations and moiré from mismatch | 1 | Partially Supported | Major | Medium |
| B-03 | FFT axial matching | 1 | Partially Supported | Minor | Medium |
| C-01 | Mean spacing, x=0.53 | 2 | Partially Supported | Minor | Medium |
| C-02 | Dislocation spacing formula | 1 | Supported | none | Medium |
| C-03 | Relaxation from agreement | 2 | Partially Supported | Minor | Medium |
| C-04 | Spacing varies across a fragment | 2 | Supported | none | Medium |
| C-05 | Edge less strained | 2 | Partially Supported | Minor | Medium |
| C-06 | Residual strain, x=0.63 | 2 | Unsupported | Major | Medium |
| C-07 | Higher mismatch for PbTe | 2 | Contradicted | Major | High |
| C-08 | Correctness of the tables | 2 | Contradicted | Major | High |
| C-09 | Moiré where dislocations are inaccessible | 1 | Supported | none | High |
| D-01 | Moiré spacing formula | 1 | Supported | none | High |
| D-02 | Calculated vs observed transverse moiré | 2 | Contradicted | Major | High |
| D-03 | Axial moiré tracks dislocations | 2 | Unsupported | Major | Medium |
| D-04 | Moiré as strain estimate | 2 | Partially Supported | Major | Medium |
| D-05 | Transverse shorter than axial | 1 | Supported | none | High |
| D-06 | Cause of shorter transverse period | 2 | Partially Supported | Minor | High |
| D-07 | Strain estimated from these features | 2 | Partially Supported | Major | Medium |
| E-01 | Tangential dislocation spacings | 2 | Contradicted | Major | High |
| E-02 | Axial values against theory | 2 | Contradicted | Major | High |
| E-03 | Tangential relaxation | 2 | Partially Supported | Major | Medium |
| E-04 | Residual axial strain | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dad et al. 2024 | full_text | confirmed |
| C-002 | Jacobsson et al. 2015 | full_text | confirmed |
| C-003 | Hsieh et al. 2012 | full_text | confirmed |
| C-004 | Tanaka et al. 2012 | abstract | confirmed |
| C-005 | Haapamaki et al. | full_text | confirmed |
| C-006 | Pollard et al. 1992 | abstract | confirmed |
| C-007 | Sulich et al. 2022 | abstract | confirmed |
| C-008 | Liu et al. 2021 | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists for the paper; raw images and GPA maps are not available.
- Distances read from figures carry about ±0.5 nm per interval.
- Ref. 13 not read; refs. 14–15 abstracts only; refs. 3, 6, 16–36, 39–40 (background) records not checked except as listed in Phase 1.
- Refs. 38–40 (GPA method) not opened.
