# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-012 (12 sources). All 12 records matched the identifier lookup (`verify_citations.py`). Titles of C-010 and C-011 compared by hand with the record. Quotations of the seven abstract-only sources (C-005 to C-011) were found in the abstracts in the OpenAlex records; those of the five full-text sources were found in the texts fetched in this run's earlier phases. The quotations of C-003 and C-012 matched but did not show what the source is cited for, and were replaced (section 6).

Limits on C-010 and C-011: the abstracts support the review's general statements, not the peak-at-2Δ rule or the ratio formula that the paper takes from them. Refs. [10] and [31] were not read and no statement of the review rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-2: Isw at H = 0 | about 51 µA | 50.5 and 50.4 µA | Fig. 6(b) vector markers; x from grid lines, I = 35 + (445.21 − y)/3.619 from axis tick marks | no, corrected |
| D-08, I-2: Isw at ±0.5 H0 | about 52.8 µA | 52.1–52.4 µA | same; mean over ±0.15 H0 | no, corrected |
| D-08: point scatter | about 0.5 µA | 0.5–0.7 µA | error-bar lengths, 1200 dpi view | yes (roughly) |
| D-08: folded phase | lowest at fraction 0–0.125 | same | period-1 fold of detrended data, abs(H/H0) ≤ 3; the two polarities mirror each other | yes |
| D-08: self-field as candidate | offered as possible cause | about 0.6 Oe | µ0 × 50 µA / (2 × 500 nm) = 6×10⁻⁵ T, against H0 = 4220 Oe | no, removed |
| D-09 | 50.5–51.5 µA | about 50.5 µA | Fig. 6(b), H = 0 and ±3 H0 | narrowed |
| D-06 | ΔTC 30–70 mK | 31–70 mK | 12.2 K × (ξ0/39.5 nm)²/4, ξ0 = 4–6 nm | yes |
| D-06 | shift 0.08–0.2 K | about 0.14 K (11.25 K), 0.2 K (11.5 K) | excess R at H0/2 over integers ÷ dR/dT between neighbouring curves | yes (order) |
| F-01 | 1.5× spread in Isw | 1.5 | 63/42 | yes |
| D-04 | 4220 Oe | 4220 Oe | 2.068×10⁻¹⁵ Wb / (70 nm)² | yes |
| D-03 | about 45 µA | 45 µA | (504 − 7×48)/504 × 135 | yes |
| E-06 | 0.87, 0.70 | 0.87, 0.70 | (1 − f)/(1 + f), f = 0.071, 0.174 | yes |
| E-02 | 4.1 meV | 4.14 and 4.22 meV | h × 1 THz; 3.5 kB × 14 K | yes |
| E-05 | ratio 0.645 | 0.645 | 0.653/1.012, Fig. 7(e) markers | yes |

## 3. Quotations

All 34 claim texts were compared with `paper_raw.txt`. 25 match exactly and 2 (A-03, A-07) as words only. Of the 7 not found by the script, A-08, B-01, D-03 and D-07 match once hyphenation and line breaks are removed; C-02, D-02 and E-06 are split across a page break by figure text, and both halves were found in order. A-03 and A-07 numbers agree. No claim text was found to be altered.

## 4. Consistency

The synthesis appendix table was compared by program with `claims.json`: no difference in tier, verdict, severity or confidence after the change to B-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Critical) | Sec. III.A reports delamination on bare NbN and preserved features with Si; [32] agrees; the Introduction says the HSQ process uses Si, and its grids came out well. It is a process note, so perhaps not a headline claim. | partly | answered with evidence: Introduction sentence added; headline flag kept (own sentence in the abstract, a finding "was found"); no data on the comparison exist, so no narrower form of "significantly improve" is shown | — |
| D-08 (Major, Contradicted) | The claim says only "consistent with"; the period follows the pitch; the field dependence is weak; another effect could move the phase. | mostly | answered with evidence: values corrected, self-field ruled out as too small, weakness of the dips away from H = 0 stated. The H = 0 minimum remains, and Sec. III.D uses the Isw data for the pinning-landscape conclusion, so the statement must be narrowed | — |
| D-06 (Major) | Minima at integer fields to 5 H0 in NbN hole arrays have been attributed to pinning [C-004]; the abstract hedges with "consistent with". | yes, in I-3 | none; summary no longer calls the Little-Parks size "similar" (30–70 mK against 80–200 mK) | — |
| F-01 (Major) | Sec. III.A calls the process reproducible; several chips and three devices gave working structures. | partly | answered with evidence: added to the block. "Robust" still has no yield or dimension statistics, and a headline claim that stands only in a narrower form is Major by the rubric | — |
| B-03 (was Major) | The spots are declared as charging; transfer is visible; the diameter is used in no conclusion. | no | severity lowered to Minor; verdict unchanged | Sec. III.B (p. 6) gives the resist diameter, 47–52 nm, and the array after strip; Sec. III.E's "far larger than the estimated area reduction" holds for either diameter (38% against 7–21%); the abstract and Sec. IV state no NbN hole size |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 6(b) values read about 0.5 µA high (axis calibrated on label text) | 50.5 and 52.2 µA | 00, group D, synthesis | D-08, D-09 | no |
| 2 | Self-field offered as a cause of off-integer maxima | ruled out by estimate | group D, synthesis | D-08 | no |
| 3 | Dips away from H = 0 not described as shallow | stated | group D, synthesis | D-08 | no |
| 4 | D-08 basis lacked the source for "pinning gives maxima" | C-004 added | group D, claims.json | D-08 | no |
| 5 | "Does not say which devices carried the cap" omitted the Introduction's statement that the HSQ process uses Si | reworded; reason for the headline flag and the lack of dependent claims stated | group A, synthesis | A-02 | no |
| 6 | B-03 rated Major | Minor; moved from main problems to minor points; I-5 renumbered I-4 | group B, synthesis, claims.json | B-03 | no (severity only) |
| 7 | D-06 summary called the Little-Parks effect of similar size | reworded | group D | D-06 | no |
| 8 | F-01 did not mention the paper's reproducibility statement | added | group F | F-01 | no |
| 9 | Quotations of C-003 and C-012 did not show the cited point; C-010 and C-011 lacked E-07 in used_for | replaced; added | citations.json | A-08, E-07 | no |
| 10 | Limits did not say the 2Δ rule behind E-02 is unverified | added | synthesis, group E | E-02 | no |
| 11 | Citation verification marked partial while every listed source is confirmed | all | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all (changed from partial: all 12 outside sources the review cites are confirmed for the statements it attaches to them, seven of them on their abstracts).
Sources still unverified and the statements that rest on them: none in the table. Separately, the rule that the transmission maximum marks 2Δ, which the paper takes from its Ref. [33], was not checked in that source (abstract only); E-02 rests on it as recalled theory, at Medium confidence.
