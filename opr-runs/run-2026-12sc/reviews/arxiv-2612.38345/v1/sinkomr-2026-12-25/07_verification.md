# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none could not be opened; `citations.json` holds them all.

Valid: C-001 to C-019 (19 sources). Records looked up with `verify_citations.py`: 19 match. Quotations for C-001 to C-007 and C-011 to C-015 were matched mechanically against the texts saved in this run by Phases 1 to 6; the Critical and Major findings' sources (C-001, C-002, C-005, C-011, C-012, C-013) were also read in the relevant passages. C-008 and C-009 rest on the recorded abstract quotations (the C-009 abstract was reopened, including Tc = 2.1 K).

Added in this phase, because the review mentioned these works without a table entry: C-010 (Kong et al.), C-016 (Hu 1994), C-017 (Kashiwaya and Tanaka 2000), C-018 (Xu et al. 2020), C-019 (Liu et al. 2020). Each was opened as an abstract only.

C-011 reference text now gives the preprint year (2009) beside the journal year (2010), which the record check had flagged.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | 3.18 | 3.18 | 2×0.85 / (0.08617×6.2 = 0.534) | yes |
| B-03 | 0.79 at Δ0/2 | 0.785 | N/N0 = πE/(2Δ0) at E = Δ0/2 | yes |
| B-03 | 0.15-0.21 at ±0.43 mV | 0.15-0.21 | Fig. 2b re-rendered: 0.16 and 0.22 over about 1.05 | yes |
| B-04 | 10.4 T | 10.4 T | 0.85 / (1.414×0.05788) | yes |
| C-02 | about 24 nm | 24.5 nm | 8.6 / ln(0.945/0.665) | yes |
| C-02 | 172 and 610 nm² | 172, 610 | Φ0/12 T; 2π×15.4×6.3 | yes |
| C-03 | 3.39 T | 3.39 T | Φ0/(2π×15.4×6.3 nm²) | yes |
| C-07 | E_F about 1 meV | 0.9 meV | 0.85²/(2×0.4) | yes |
| D-05 | misses of about 25-45 % | 24-45 % | (measured − calculated)/measured at ±1.5 mV: red 27-31, black 24-27, blue 40-45; values checked on Fig. 4e,f | yes |
| D-07 | about 3; about 0.04 | 3.1; 0.03-0.05 | 0.2×2/0.13; 0.004/0.13 (rounding of the reading) | yes |
| D-01, I-1 | finite-bias onset near +0.3 mV, zero by 0.35-0.4 | +0.2 to +0.3 mV, zero near 0.37-0.4 | Fig. 4c enlarged from 400 dpi | yes |

## 3. Quotations

All 33 claim texts were matched against `paper.txt`: 23 exact, 3 as words only (D-05, D-07, D-08), 7 not found by the matcher (B-02, B-04, B-05, C-03, D-03, D-04, E-06). Those ten were checked by hand against the text and are verbatim apart from symbols, equation layout, line breaks and reference numbers; C-03 joins two passages with an ellipsis.

## 4. Consistency

Scrutiny blocks, synthesis Appendix A and `claims.json` agree after the D-01 change (`claims.json` is built from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | The sentence says the zero-bias peak emerges with increasing GN, and Fig. 4c,e show exactly that, including the path from finite bias | no | verdict raised to Supported, severity none; the onset at finite bias stays as evidence under D-07 | Fig. 4c,e; Results, p. 6: the claim as written is about emergence with GN, which the figure shows; no narrower statement was needed |
| D-07 (Critical) | Tip approach builds a contact with more chain-direction transport; tilt and tip shape leave the direction unknown, so no peak is expected in tunnelling | partly | answered in D-07 and I-1: no side contact is shown and the finite-bias onset is unexplained; kept | — |
| D-06 (Major) | x is offered as phenomenological because the direction cannot be determined | yes | none: the conclusion on the peak's origin goes on to rely on x | — |
| D-05 (Major) | Offsets come from effects outside a simple BTK model; zero-bias value and shape agree | yes | none: the text says "quantitatively captured" | — |
| E-06 (Critical) | Several observations and earlier work converge on triplet p_z | yes (E-06, I-2) | none | — |
| E-07 (Critical) | Stated as a consequence of p_z pairing, with theory behind it | yes | none: the paper states it as realized, not conditional | — |
| B-03 (Major) | Nodes on a weakly coupled three-dimensional band give a small V | yes | none: no model is fitted | — |
| B-05 (Major) | A triplet state with d along c (C-002) explains Pauli limiting along the chains only | partly (block, not synthesis) | added to I-5; severity kept, since these data take one field direction | — |
| C-02 (Major) | Lengths are effective decay lengths comparable to UTe2 | yes | none: they are quoted as coherence lengths | — |
| C-03 (Major) | The discrepancy is itself the unconventional effect, as in cuprates | yes | none | — |
| E-04 (Major) | Theory also does not favour p_x+ip_y | partly | none: the quoted claim rests on the measurements, which do not test the point-nodal state | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 marked down for an omission that does not make the claim false | Supported, severity none; removed from I-1 heading; headline table "established" | group_D.md, 06_synthesis.md | D-01 | yes |
| 2 | The authors' own explanation for no peak in tunnelling was not addressed | Added and answered | group_D.md, 06_synthesis.md | D-07 | no |
| 3 | I-5 omitted that a d-along-c triplet can give the field anisotropy | Added | 06_synthesis.md | B-05 | no |
| 4 | Mentioned works had no citation entries; [31], [32], [48], [49] unread | Opened as abstracts, entries added, text updated | citations.json, 06_synthesis.md, ref_48.md, ref_49.md, group_E.md, 01_checklist_and_references.md | D-07, E-01, E-07 | no |
| 5 | C-011 year ambiguity | Both years given | citations.json | D-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts only (see `citations.json`).
