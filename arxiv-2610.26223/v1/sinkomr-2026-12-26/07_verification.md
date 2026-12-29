# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 9 of 9 records match. C-006 and C-007 were re-opened; the quotations for C-001 and C-002 were matched against the arXiv copies.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Kizu et al. 2020 [16] | none | could not open | n/a | kept as unverified; no verdict rests on it |
| C-009 | Liu et al. 2008 [63] | metadata | could not open | n/a | kept as unverified; B-04 takes the paper's own statement of the radius |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The open-copy search for C-008 and C-009 is logged in their notes.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | printed factor low by 1.19 to 2.03 | same, for walls between θ and 90° to the substrate | substrate at 50° (Figs. 1b, 6); wall at φ: δX = δz cos(φ − 50°)/sin φ; φ = 90°: 0.766 δz; φ = 50°: 1.305 δz; each over cos 50° = 0.643 | yes; scope added |
| B-04 | probe 16.7 to 21.7 nm, or at most 8.5 nm | same | convex image radius = probe + sample; 21.7 − 5 = 16.7; u = 21.7/(2√3) = 6.3; 10.9 ± 6.3 = 4.6 to 17.2 | yes; uncertainty overlap added |
| C-01 | 0.8-2.5 nm; 3.9-12.9 nm | same within reading error | Fig. 3f, 3h | yes |
| C-05 | 65% | 65% | mean(6.9, 6.4) = 6.65; mean(10.6, 11.4, 11.0, 11.0) = 11.0; ratio 1.65 | yes |
| E-02 | SD 21, 20, 5, 3% | 20.6, 19.9, 5.3, 3.0% | sample SD / mean, devices 8, 9, 11, 12 | yes; the "12 points, not 10" set was one choice among several |
| E-02 (added) | about 10%; about 4.3% | 9.6% (pooled 12%); 4.3% | devices 8, 10, 11, 12 (10 points): mean of 20.6, 5.3, 3.0; Probe 3 repeats on 9, 11, 12: mean of 4.5, 5.3, 3.0 | new |
| E-05 | 11, 34, 60, 9% | 11.2, 33.7, 60.3, 8.8% | root-sum-square of Table II and 3% calibration | yes |
| E-05 | Rρ probe term 3-23% | 3.3-22.9% | 5/151; 8/35 | yes |
| D-02 | about 4 nm per pixel | 3.9 nm, for 16 µm scans | 16000/4096; the block had said 8 µm scans | value yes; scan length corrected |

Fig. 3h was re-read for E-02 and Fig. 4d for D-02.

## 3. Quotations

All claim texts were matched by `build_claims.py` against the plain-text extraction except A-03, B-02, B-08 and E-02. Those four were checked by hand against the layout extraction: all are verbatim; they are split by a column or page break, a hyphenation, the arXiv margin stamp or equation symbols.

## 4. Consistency

Before the changes below, the scrutiny blocks and synthesis Appendix A were compared by reading. `claims.json` was rebuilt from the blocks after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The refinement is the specification: ISO filters and height averaging, which the cited precedent does not fix | partly | answered with evidence (printed projection is part of the descriptor, B-03) | — |
| B-03 | "Substrate normal" is a slip for "sidewall normal", or SPIP applied the right conversion | partly | answered in the block | — |
| B-04 | 10.9 nm carries u = 6.3 nm, and App. C.3 counts the sample radius within it | no | verdict lowered to Unsupported; severity stays Major | App. C.2, Eq. (C5), and App. E.1: the uncertainty reaches the edge of both intervals, so the value is not strictly inconsistent with either; it is still not established, because the two exclude each other |
| C-01 | The plotted values are right and the sentence is a slip | no | severity lowered Major to Minor | Fig. 3f-h gives the per-device values; Sec. V and the Abstract quote no range, so every conclusion stands once Sec. III.A is corrected |
| D-02 | Descriptors are defined with probe and settings; Table II gives the probe term | partly | answered in the block; Major stays, since cutoff and floor dependence are not covered | — |
| E-02 | The 4% is the residual with a single probe (Table II) | no | answered with evidence: App. G says three probes; the matching 10-point set gives about 10% | — |
| E-05 | 15-30% is an engineering estimate lying between the mitigated and unmitigated sums | yes (block gives both) | none; no calculation is shown | — |
| F-02 | "Foundation" claims no tested comparability; Sec. V defers a full analysis | no | answered in the block; confidence High to Medium | — |
| F-03 | Large contrasts are consistent across devices | yes | none | — |
| F-04 | Fig. 5 medians are average angles | no (block said none was reported) | wording corrected; confidence High to Medium | — |

Severity changes: C-01 only (above). Headline claims B-01, F-02, F-03 and F-04 are Partially Supported and Major, as the headline rule requires.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 verdict ignored the stated uncertainty | Contradicted to Unsupported | group_B, synthesis, methods, ref_54 | B-04 | yes |
| 2 | C-01 rated above the severity test | Major to Minor; moved to minor points | group_C, synthesis | C-01 | no |
| 3 | B-06 listed a correct Eq. (C4) branch condition as an error | removed | group_B | B-06 | no |
| 4 | B-03 range held only for steeper walls; alternative reading of θ not considered | scope and alternative added | group_B, synthesis | B-03 | no |
| 5 | E-02 treated one 12-point selection as the four samples | 10-point set and Probe 3 reading added | group_E, synthesis | E-02 | no |
| 6 | F-04 and synthesis said no average angle is reported | medians of Fig. 5 acknowledged | group_F, synthesis | F-04 | no |
| 7 | D-02 gave the linear scans as 8 µm | 16 µm | group_D | D-02 | no |
| 8 | Device 6 electrode Rρ at 0 nm not noted; Fig. 4c against 4a labelling | added | group_D, synthesis | D-01, D-02 | no |
| 9 | Step heights called unexplained without the tilt factor | 1/cos 50° noted as a possibility | methods, synthesis | B-03 | no |
| 10 | B-01 lacked its dependence on B-03; F-02 confidence | dependence recorded; confidence Medium | registry, group_B, group_F, synthesis | B-01, F-02 | no |
| 11 | C-03 wording | clarified | group_C | C-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [16] (C-008), cited only as prior tilted-AFM line-edge work in B-01's literature line; [63] (C-009), the source the paper gives for the characterizer radius below 5 nm, which the review takes as the paper's own statement. No verdict rests on either.
