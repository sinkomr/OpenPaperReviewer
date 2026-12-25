# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Pawbake et al., Phys. Rev. B 107, 075421 (2023), ref. 15 | full_text | error: C-05 attributed to it a view on broad PL emissions that its text does not contain | unsupported | patched: attribution removed; the source stays for B-01 and B-02 context |
| C-009 | Mak et al., Phys. Rev. Lett. 105, 136805 (2010) | abstract | error: "indirect character is normally shown with absorption" is wider than the source | unsupported | patched: narrowed to what was done for MoS2 |
| C-007 | Hamilton, Acta Cryst. 18, 502 (1965) | metadata | could not open (record only) | — | kept as benchmark, marked unverified |
| C-008 | Loudon, Adv. Phys. 13, 423 (1964) | metadata | could not open (record only) | — | kept, marked unverified; the selection rules follow from the point-group character table |

Valid: C-001, C-002, C-003, C-005 (abstract), C-006 (5 sources). Record lookup: all 9 records match; the C-009 title was compared by hand (mathematical markup in the record). Quotations of C-001, C-003, C-004, C-006 matched the downloaded text mechanically; C-002 and C-005 were checked by hand (two-column text; OpenAlex inverted abstract); C-009 against the arXiv abstract page. Publisher pages of APS and ACS were not retried.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09, I-3, 00_extraction: Pmm2 crosses | none between 126 and 196 cm-1 | none between 129 and 198 cm-1 | cross centres located by pixel template on the Fig. 2 image; 4.31 px per cm-1 | No: values corrected |
| B-09: distance of new lines from nearest cross | 9 to 48 cm-1 | about 22 (151 at 7.1 GPa), 24 (153, 174 at 7.5 GPa); many lines within 10 | |line - nearest cross| | No: corrected, verdict re-judged |
| B-05: new lines | about ten | about six at 7.1 GPa, about ten at 9.0 and 10.7 GPa | filled symbols counted in Fig. 2b | In part: verdict re-judged |
| A-05: observed lines at 10.7 GPa | about 13 | about 13-14 | peaks counted in Fig. 2a | Yes |
| B-01: Fig. 2a against 2b at 0 GPa | 122, 255, 347 against 118, 248, 341 | 121.6, 254.4, 346.6 against about 118, 250, 341 | 3.93 px per cm-1 (2a); 4.31 (2b) | Yes, about 4-6 cm-1 |
| B-02: slopes from Fig. 2a | A2 1.1 then 1.2 cm-1/GPa | 1.8 then 1.1 | (256.5-254.5)/1.14; (262-256.5)/5.16 | No: corrected, verdict re-judged |
| B-02: A1, A3 slopes | 4.6 to 0.8; 6 to 2.3 | 4.7 to 0.8; 5.8 to 2.4 | positions at 0, 1.14, 6.3 GPa | Yes |
| A-03, I-2: slope decreases of a, b | about 18%, 40% | 16-18%, 40% | 1 - 3.2/3.9; 1 - 1.5/2.5 | Yes |
| A-03, I-2: compressibility change | about 35% | 35% | 1 - 28.7/(27.1 + 8.4 x 2) | Yes |
| A-05, I-1: observations per parameter | 3.8 | 3.85 | 100/26 | Yes |
| C-01: rise of the broad band | about 50 meV | about 50-55 meV | Fig. 3b: 1.22 to 1.27-1.275 eV | Yes |
| A-06: BM3 check | V(0.19) 130.36; V ratio 0.877 | 130.36; 0.878 | BM3 with the quoted parameters | Yes |
| E-02 | 8.1 and 8.3 GPa; 2.6 uncertainties | 8.10, 8.33; 2.57 | (132-30)/12.6; (135-30)/12.6; 1.8/0.7 | Yes |

Fig. 1a,b values behind A-02 were re-read and agree.

## 3. Quotations

All 33 claim texts were matched against paper.txt: 29 exact; A-04, B-01 and D-01 match apart from numbers and symbols and were checked by hand (verbatim); C-01 is split by the figure and page break (p. 10-11) and was checked by hand (verbatim). The quotations from p. 8, p. 10, p. 13 and p. 16 used in the blocks were checked in the text.

## 4. Consistency

build_claims.py compared blocks and claims.json and reported no problem after claims.json was rebuilt from the blocks. The synthesis table was updated for B-02, B-05, B-06, B-09 and C-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 (Critical) | the model tests are in Tables S5-S7; strain can activate all 15 modes | in part | answered with evidence: the mode-count reply added to the block and I-1; verdict kept at Medium confidence because the supplement was not available | — |
| E-05 (Critical) | no earlier report of a polar phase | yes: novelty does not establish polarity | none | — |
| A-03 (Major) | spot shape and Raman also change near 2 GPa | yes, they do not show a lattice-parameter break | none | — |
| A-04 (Major) | Table 1 refinement; details in the supplement; the paper calls the distortion negligible | yes; the abstract and conclusion state the phase without that caveat | none | — |
| B-02 (was Major) | the spectra themselves show all three modes slowing | no | verdict raised to Supported | Fig. 2a,b (p. 9): all three rates fall; the claim states no cause, which stays under B-10 |
| B-06 (was Major) | the paper explains the new lines within 15 modes and the conclusion says only "symmetry lowering" | no | severity lowered to Minor; verdict kept | p. 10 (15-mode account) and p. 13 conclusion: no conclusion uses the doubling |
| B-09 (Major, was Contradicted) | "largely" allows exceptions; most lines at 7.1 GPa match | no | verdict lowered to Partially Supported, severity kept: the confirmation of Pmm2 must be weakened | p. 10 and Fig. 2b: most lines near onset lie within about 10 cm-1 of a cross |
| B-10 (Major) | two Raman anomalies coincide with the two XRD transitions; extra Ag modes expected weak (p. 8) | in part | block notes the p. 8 explanation; kept, since coincidence does not identify a space group | — |
| C-02 (was Major) | "∼2 GPa" is covered by the step in the broad band, and the exciton line vanishes at 6.5 GPa | no | verdict raised to Supported | Fig. 3b and caption (p. 11): both anomalies visible; the lower one is bracketed within the stated approximation |
| C-05 (Major) | DFT supports the crossover | yes: the narrower statement is a calculation | none | — |
| E-04 (Major) | ref. 7 found reversible magnetic changes | yes: not these phases | none | — |
| E-07 (Major) | three techniques change together | yes: coupled changes credited | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | cross positions and line-to-cross distances misread | re-read values | group_B, 00_extraction, 06 | B-09 | yes: Contradicted to Partially Supported |
| 2 | "more than six" judged without the onset count | about six at onset recorded | group_B, 06 | B-05 | yes: Contradicted to Partially Supported |
| 3 | A2 slope change said to be absent from Fig. 2a | it is weaker, not absent | group_B, 06 | B-02 | yes: Partially Supported to Supported |
| 4 | C-02 narrowed for a tolerance the claim's "∼" already carries | rated as written | group_C, 06 | C-02 | yes: Partially Supported to Supported |
| 5 | doubling statement rated Major | Minor | group_B, 06 | B-06 | severity only |
| 6 | ref. 15 attribution; MoS2 generalization | removed or narrowed | group_C, 05, citations.json, 06 | C-05 | no |
| 7 | DFT relaxation reported as returning to Pmmn exactly | paper's wording "even closer to the ideal Pmmn" | group_A, 06 | A-05 | no |
| 8 | Table 1 said to show a small cell (it lists no cell) | wording corrected | group_B | B-06 | no |
| 9 | Kozlenko's possible transition near 8 GPa omitted | added | group_A, 06 | A-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Hamilton test as the benchmark for accepting a lower-symmetry model: A-04, methods); C-008 (Raman selection rules as the benchmark for the line count: A-05, I-1, methods). No Contradicted verdict or Critical severity rests on either alone.
