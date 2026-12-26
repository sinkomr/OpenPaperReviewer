# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Gawarecki et al., arXiv:2311.18682 | full_text | error | misattributed (year 2024 for 2023; title shortened). Also, the compressive-strain statement attached to it is not in the source | reference corrected; strain statement detached and marked as recall; verdicts unchanged |
| C-005 | Tanuma, Powell, Penn 1994 | metadata | could not open | | stays unverified; B-02 also rests on the paper's figures and C-003 |

Valid: C-001, C-002, C-003, C-006, C-007 (5 sources). C-001, C-002, C-006: abstracts re-read through OpenAlex. C-003: full text re-read. C-007: full text opened in this phase (Europe PMC). Records of the DOIs and arXiv ids match by `verify_citations.py` after the C-004 correction.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | nine Kraut values; means 0.29, 0.39, 0.57 eV | same | e.g. 29.06 - 98.88 + (99.79 - 29.68) = 0.29; 29.43 - 98.88 + (99.77 - 29.73) = 0.59 | yes |
| C-01 | with Fig. 6 values 0.55, 0.57, 0.58 eV | same | 29.43 - 98.88 + 70.00 = 0.55; 24.42 - 98.88 + 75.04 = 0.58 | yes |
| C-02 | bare core-to-VBM 29.06, 29.19, 29.43; interface separation 70.11, 70.08, 70.04 eV | same | 29.31 - 0.25; 29.41 - 0.22; 29.57 - 0.14; Si 2p - Ge 3d at interface | yes |
| C-02 | expected change about 0.04 eV | about 0.04 eV | 0.55 x 0.036 = 0.020, plus 0.02 to 0.03 from strain (b recalled) | yes |
| B-01 | Si references differ by 0.09 eV | same | (99.49 - 0.61) - (99.46 - 0.67) = 98.88 - 98.79 | yes |
| B-02 | exp(-188/3.2) about 3e-26; exp(-188/10) 7e-9; exp(-17/3.2) 0.5 % | 3e-26; 7e-9; 0.5 % | exp(-58.75); exp(-18.8); exp(-5.3) | yes |
| B-02 | first-step Ge at "a tenth to a quarter" of Si | about 6 % (h) to 30 % (m), 20 % (l) | positions on the log axes of Figs. S4(d), S5(g), S6(g) | no, corrected |
| D-03 | CBO 0.30, 0.25, 0.12; 0.40 eV with VBO held | same | 1.12 - Eg - VBO; 1.12 - 0.43 - 0.29 | yes |
| E-03 | VBM moves 0.11, VBO 0.28 eV | same | 0.25 - 0.14; 0.57 - 0.29 | yes |
| A-05 | surface Sn lower by 0.7 to 1.4 at.% | same | 10.2 - 8.8; 11.7 - 10.9; 13.1 - 12.4 | yes |

## 3. Quotations

All 29 claim texts were matched against `paper.txt`: 26 exactly. A-04, C-02 and E-02 did not match because of hyphenated line breaks; checked by hand, verbatim (pp. 1, 9). Quoted phrases from the SI ("partial strain relaxation", "the band gap is taken to be 0.53 eV from the recent literature", "nearly relaxed line") are present. "SI p. 24 calls the pseudomorphic line nearly relaxed" misdescribed the passage (it places the Ge buffer on a "nearly relaxed line (R = 0)"); corrected.

## 4. Consistency

No claim differed between its scrutiny block and the synthesis table before this phase. `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | pinholes or local thinning give early Ge signal; offsets are unaffected | yes, in the B-02 block (alternatives not excluded by anything shown) | none; stays Major because exposure through defects would leave C-01 needing evidence that the analysed interface is intact | — |
| B-04 | the Al2O3 layer is deliberate, SiOx is labelled, offsets are stated as effective | partly | severity lowered to Minor | p. 17 (effective alignment across Si/Al2O3/GeSn) and Figs. 4-6(h) (SiOx labelled); interface core-level separation changes by at most 0.11 eV (Table 1), so the offsets and the trend stand as far as this finding goes. The SI "oxide-free" sentence remains Contradicted |
| C-01 | three core-level pairs agree; Kraut's method is good to 0.02 eV | yes, C-01 block (shared VBM; fitted edge not used) | none | — |
| C-02 | monotonic, all core pairs agree, one platform and method | yes, C-02 and F-03 | none | — |
| D-02 | SI says the l-GeSn gap is from the literature; CBOs are called first-order | yes, D-02 block | none; main text still calls the gaps experimental | — |
| D-03 | type I holds and the trend follows from the inputs | yes, D-03 block | none | — |
| E-02 | the mechanism is offered as an attribution and its direction is physical | yes, E-02 block | none; compressive-strain support now marked as recall | — |
| E-03 | the sentence is qualitative; the Kraut calculation includes core levels | yes, E-03 block | none | — |
| F-02 | a first composition series with effective offsets | yes, F-02 block | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 rated Major | Minor (see section 5); issue I-3 moved to section 4 of the synthesis, later issues renumbered | group_B, synthesis, claims.json | B-04 | severity only |
| 2 | E-03 listed as blocked by C-02, although it fails on its own numbers | Blocked-by removed | group_E, claims.json | E-03 | no |
| 3 | Compressive-strain effect on the valence edge attributed to C-004 | attributed to recall | group_E, synthesis, citations | E-02 | no |
| 4 | C-004 year and title | corrected | citations, synthesis | — | no |
| 5 | Kraut abstract said to describe a fitted valence-band model and a 3d centroid | marked as recall | group_C, synthesis, ref_25, citations | C-01, C-02 | no |
| 6 | C-007 read only as abstract | full text read: no 0.53 eV or 8.8 % in the text | group_D, synthesis, ref_27, citations | D-02 | no |
| 7 | Depth-profile intensity ratios | 6 to 30 % | group_B | B-02 | no |
| 8 | SI "nearly relaxed line" description | reworded | group_A, synthesis | A-04 | no |
| 9 | C-05 wording implied the interlayer alone was varied | reworded to bonded versus grafted junctions | group_C | C-05 | no |
| 10 | Limits list: SI [1] listed as unread; "preprints" for one preprint | corrected | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (inelastic mean free path formula), used for the attenuation estimate in B-02 and issue I-2, and checklist item P-13. Recalled, with no source: the Kraut edge-fit procedure and centroid convention, the valence-band deformation potential, and the effect of compressive strain on the heavy-hole edge. The literature search behind F-01 was not repeated.
