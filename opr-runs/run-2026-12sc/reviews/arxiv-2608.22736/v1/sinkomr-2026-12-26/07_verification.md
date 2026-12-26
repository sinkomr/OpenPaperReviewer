# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Mishra et al., Nature 598, 287 (2021) | full_text | error | unsupported | Cited in D-01, D-04, D-06 and B-03 for a parity alternation of the edge-exchange sign in open chains, which arXiv v1 does not state. Attribution moved to C-002 (full text, states that sign and strength are set by chain length); other uses kept; D-01 to D-06 re-judged |
| C-012 | Vaxevani et al., Nature 658, 617 (2026) | metadata | could not open | none | Not opened by design (the review assesses arXiv v1). Kept only as a notice that a journal version exists; stays unverified |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Quotations were matched against the copies read in Phase 4; C-002, interleaved by the two-column layout, was checked by hand. `verify_citations.py`: 11 records match; C-011 first showed a year mismatch because its identifier was the arXiv one, so the DOI of the published record was substituted (C-010 likewise). Statements in the methods notes and checklist that named C-004 as a benchmark for fitting overlapping peaks with uncertainties were withdrawn: the source as read does not set that out.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1: bands follow calculated J | even N = 12 upper edge 0.18 (calculated J), 0.24 (measured) | 0.177, 0.243 | Eqs. S8-S9, JK = 0.8, J = 0.9 and 0.65 | yes |
| D-03: odd bands | 0.20-0.41 (N = 3) to 0.23-0.49 (N = 13) | 0.202-0.409, 0.229-0.493 | Eqs. S8-S9, JK = 0.4 and 0.8 | yes |
| D-03: JK needed at N = 11 | about 1.3 meV for δE = 0.8 | 1.28 (0.8), 1.13 (0.7) | bisection, J = -1.1 | yes; restated as 1.1-1.3 for δE = 0.7-0.8 |
| D-03: Fig. 3d values | odd points 0.18-0.40; N = 14 at 0.18; one N = 11 off scale | same | read at 600 dpi | yes |
| D-02 limits | JK*/JK to 0 and 2/3 | δE to 0 and JK/2 | J to plus and minus infinity | yes |
| D-05 | 3J*K/4 | ∆ - 3JK/4 | supplement p. 28 | yes |
| B-07 | 0.73; 0.70; 9-13 % | 1.2 - 0.47 = 0.73; 1.18 - 0.48 = 0.70; 0.07/0.8 = 9 %, 0.10/0.8 = 13 % | Fig. S2b peaks read at about -1.99, -1.27, 1.29, 2.05 mV give 0.73-0.76 | arithmetic yes; the figure's own peaks nearly agree with the fit, so the verdict was changed |
| B-09: Fig. 3e | 11.7 at N = 3; N = 9-11 above captions | same | read at 600 dpi; Fig. 3a has no N = 3 feature near 12 mV | yes |
| B-01: Fig. S5b | shift about 0.1 mV one side, little on the other | about 0.12 and 0.02 | curve apexes against substrate at 600 dpi | yes |
| A-02: Fig. 1d | ±2.3 against ±2.85 mV | about ±2.35, ±2.85 | visual read | yes |
| C-02, C-03 | JK = 0.48 from 0.36; JK/∆ 0.3-0.7 | same | 0.36 × 4/3; 0.4/1.2, 0.8/1.2 | yes |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 29 exactly. B-01 was not found because a page break and Fig. 3 split the sentence; it was checked by hand (pp. 5-6) and is verbatim.

## 4. Consistency

No differences between scrutiny blocks and the synthesis table remain after the changes below. `claims.json` was built from the registry and blocks with `build_claims.py`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Major) | The caption says a few cases fall outside; p. 6 says JK varies with site and footnote [48] allows unequal ends; only the parity evolution is claimed to be reproduced | partly | answered with evidence; verdict and severity kept | — (these explain scatter but do not give a test of the model; p. 7 still calls the comparison a validation, and the bands do not use the measured J as described) |
| D-04 (Major) | Excitations test more than energies: even chains show strong ST peaks and odd chains weak TS peaks, as a singlet and a triplet ground state predict; the sign is established for such chains | no: the block treated the alternation as only a hint | verdict lowered to Supported (from Partially Supported); severity Major removed | p. 5 (TS much weaker, Figs. S5-S13), p. 9 (even-odd alternation of intensity) and S4 (factor of three); Figs. S7-S10. The abstract's statement stands because strength comes from the energies and the intensity pattern matches the sign; quantified ratios or a field test would be added checks, which the rubric does not require for a verdict |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 judged as not testing the sign | Verdict Partially Supported to Supported, severity Major to none, confidence High to Medium; finding I-2 removed; summary, sections 2, 8, 9 and Appendix A updated | group_D.md, 06_synthesis.md | D-04 | yes |
| 2 | B-07 called Contradicted although Fig. S2b peaks nearly agree with the fit | Contradicted to Partially Supported (Minor), confidence High to Medium | group_B.md, 06_synthesis.md, 05_methods.md | B-07 | yes |
| 3 | C-001 cited for an alternating sign it does not state | Re-attributed to C-002; status corrected | group_B.md, group_D.md, citations.json, 06_synthesis.md | B-03, D-01, D-04, D-06 | no |
| 4 | C-004 described as showing overlapping dGSJ peaks and as a fitting benchmark | Statement narrowed; benchmark attribution removed | group_B.md, 05_methods.md, 01_checklist_and_references.md | B-01 | no |
| 5 | N = 3 "no spectrum shown": Fig. 3a does show one, without the feature | Reworded | group_B.md, 06_synthesis.md | B-09 | no |
| 6 | N = 11 δE given only as 0.8 meV | Given as 0.7-0.8, with JK 1.1-1.3; authors' caveats added | group_D.md, 06_synthesis.md | D-03 | no |
| 7 | Fig. 3d values for N = 5 not set against the faint shift in S5b | Note added | group_B.md | B-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (the journal version of this paper), used only for the statement in the synthesis header that a journal version exists.
