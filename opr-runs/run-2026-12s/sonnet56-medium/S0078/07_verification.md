# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No citation was found wrong. Records checked with verify_citations.py: 14 match; C-013 has no identifier. Missing table entries were added for [39], [58], [59], [27], [29] (C-011 to C-015). One wrong citation id in the reference notes was fixed (correction 7).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Šimurka 2018 | metadata | could not open | none | stays unverified (D-10, Minor) |
| C-012 | van Hattum 2006 | metadata | could not open | none | stays unverified; content not relied on |
| C-013 | Tomozeiu 2002 | none | could not open | none | stays unverified; content not relied on |
| C-014, C-015 | Banerjee 2022, Mehonic 2018 | metadata | record only | none | unverified; no statement rests on them |

Checked against source text in this phase: C-001 (quoted passages, Table 2, the radial-trend passage and the immobile-Cu passage, in the preprint's text), C-006 (quote, preprint text), C-002, C-003, C-005, C-007, C-008, C-009, C-010, C-011 (abstracts). Valid: these 10.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-4 (125 W, 50 s) | arithmetic 0.8 / 2.6; geometric 0.12 / 1.1 nm^-3 | 0.815 / 2.59; 0.118 / 1.10 | Fig. 5 band heights (pixels) weighting Fig. 6a values; Σw·n and 10^(Σw·log n) | yes |
| C-06 (200 W, 50 s) | 0.9 / 1.8; 0.11 / 0.57 | 0.91 / 1.80; 0.11 / 0.567 | same | yes |
| C-06, E-03 (Fig. 6b) | 0.13 to 1.0; 0.11 to 0.55 | 0.129 to 1.03; 0.105 to 0.554 | colour matched to colour bar | yes |
| E-03, summary | rise "five to nine times" | 8.0 and 5.3 at 50 s; 3.5 to 8 over all times | ratios of the readings above | no, corrected |
| E-03, I-2 (Fig. 8a) | V_O 0.67 (x=1.7), 0.82 (x=1.25) at ratio 1; 0.36 at 0.01 | 0.67, 0.82, 0.36 | colour matched to colour bar; 0.82/0.67 = 1.22 | yes |
| B-04 | 200 W, r=50: memristive 62 to 58 %, capacitive 7 to 21 %; r=30: 45 to 56 % | 63 to 59; 7 to 21; 47 to 55 | Fig. 5 band heights | yes, within reading error |
| B-04 | inversion only at mid radius | holds at centre too (23 to 29 %, capacitive 51 to 52 %); fails near r=40-50 | Fig. 5 band heights | no, corrected |
| C-02 | error about 12 % (n_min 0.02), 2.4 % (0.025) | 12.2 %, 2.4 % | mean of relative errors of Eq. (1) at the seven points | yes |
| D-05 | diffusivity 7.9e-7 and 6.6e-6 m^2/s | same | 1.3/(2200·750); 10/(2130·710) | yes |

Figures viewed again: 5, 6, 7, 8, 9, S5. Fig. 5, 6, 7, 8 and S5 support the Critical and Major readings and D-04, D-05.

## 3. Quotations

All 38 claim texts matched by build_claims.py: 31 exact, 3 ignoring numbers and symbols (A-01, A-04, D-04; numbers checked by hand, correct), 4 not found. B-04, D-07 and E-03 are split by a page break, figure caption or line-break hyphen; C-02 has mangled mathematics. All four were compared with the page text or render and are faithful. Quotations from [32] agree with its text.

## 4. Consistency

claims.json was rebuilt from the blocks. The synthesis table and group summaries were updated for C-01, E-03 and E-04; validate_review.py confirms agreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | transition zones show mixed characteristics | yes | none | — |
| A-04 | the figure shows the curves behind the deviations | yes | none | — |
| B-04 | the inversion holds over most of the radius | partly | wording corrected; Major kept | — |
| B-05 | "cascade" summarises measured spread and simulations | yes | none | — |
| C-01 | the densities are effective values "required by" the model | no | verdict lowered to Unsupported; Major kept | Fig. 6a caption; V B, p. 25-26. The objection (chosen inputs) stands, but nothing shows the quantities are independent, so the claim is unshown rather than contradicted |
| C-03 | [31], [45] support redistribution | yes | none | — |
| C-04 | the coordinate is defined as an effective compression (III, p. 17) | yes: nothing relates it to disorder or topology | none | — |
| C-05 | [31] observes Cu redistribution in this stack | yes: not coupled to the descriptor | none | — |
| C-06 | a log-space average is meant | partly | answered with evidence: II B says densities are weighted; arithmetic ratios added | — |
| C-08 | literature [33, 34] links vacancy density to regimes | yes: the window itself is built from the yields | none | — |
| D-06 | only qualitative consistency is claimed | yes: ranges overlap, trends do not | none | — |
| D-08 | Si-Si bonding appears below 1.7 | yes | none | — |
| D-09 | "consistent with" refers to composition control | yes: the sentence names density reductions | none | — |
| E-01 | two complementary pathways are the framework | yes | none | — |
| E-02 | O2 insensitivity is a poisoned-mode effect (V B, p. 25) | no | answered: rests on citations, not tested here | — |
| E-03 | the descriptor is not a vacancy count; Si-Si/Si-O rises about fivefold in the same direction | no | verdict lowered to Unsupported, confidence Medium; headline, so Critical | III, p. 17 and V B, p. 25-26; Fig. 8b. MD does not contradict a qualitative origin; none is demonstrated |
| E-04 | the reconstructed map does differ with power | partly | verdict raised from Unsupported to Partially Supported; Major kept | II B, p. 11; Fig. 6b (C-07) |
| E-05 | dominant conductive paths are mentioned | partly | text now says so; Critical kept | — |
| E-08 | the yield maps guide process choice | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 called contradicted though nothing is inconsistent with it | Unsupported | group_C, synthesis, claims.json | C-01 | yes |
| 2 | E-03 did not answer the effective-descriptor reply | reply added; Unsupported, Medium | group_E, synthesis, claims.json | E-03 | yes |
| 3 | E-04 rejected a part supported by C-07 | Partially Supported | group_E, synthesis, claims.json | E-04 | yes |
| 4 | "five to nine times" | five to eight at 50 s | group_E, 05_methods, synthesis | E-03 | no |
| 5 | B-04 "mid radius only" | fails at outer radii, holds inside about 35 mm | group_B, synthesis | B-04 | no |
| 6 | Authors' replies missing | added for C-06, E-02, E-05 | group_C, group_E, synthesis | C-06, E-02, E-05 | no |
| 7 | [30] listed as C-009, [41] missing from the notes table | C-010; [41] row added | ref_other | none | no |
| 8 | Sources cited without table entries; [39] unread | C-011 to C-015 added; [39] read at abstract level | citations.json, ref_other, synthesis | D-10 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 ([38], the range comparison in D-10); C-012, C-013 ([58], [59], none: listed only as unread); C-014, C-015 (record check only). No Critical or Major finding rests on an unverified source.
