# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

Record lookup (verify_citations.py): 13 of 13 records match. Supporting quotations were matched mechanically against the copies read for C-001 to C-010 and C-013 (all found); C-011's abstract sentence was re-opened at iopscience.iop.org. Every outside source in phases 1 to 6 has an entry. No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Heißenbüttel et al. 2021 | metadata | could not open | — | stays unverified; no verdict rests on it (C-04 rests on the paper) |
| C-013 | Zhang et al. 2019 | full_text | opened; cited passage (type-II alignment) not located | — | stays unverified; C-005 carries A-03 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). C-011 is confirmed from its abstract only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | 38 % (V_G = 0), 24 % (1.6 V) | 39 %, 25 % | Fig. 4c vector paths, re-read: 2.92/2.10; 2.81/2.25 | yes, within reading error |
| D-01, I-1 | about 55 % | 54-56 % | 2.94/1.90 | yes (V_G = 0 only; 1.6 V gives 2.83/1.88 = 51 %) |
| D-01 (added) | 48 %, 43 % | — | 2.94/1.98; 2.83/1.99 (mean below D = -0.1 V/nm) | added |
| D-01, I-1 | 2.86, 3.37 meV, 18 % | 2.85, 3.35 | Fig. 2d by eye: (2.5+3.2)/2; (2.85+3.85)/2 | yes |
| D-01, A-01 | time-reversed states differ by 0.65 meV | about 0.7 | 3.2 - 2.5 | yes |
| E-03, I-2 | separation grows 3 to 4.7 times; ΔE 1.3 to 1.4 | 2.9, 4.7; 1.3, 1.4 | 0.94/0.32, 0.94/0.20; 2.7/2.1, 2.7/1.9 | yes |
| E-03 | a ΔV + b reproduces ΔE | 2.05, 2.66 meV | 0.98×0.32+1.74; 0.98×0.94+1.74 | yes |
| C-04, I-3 | tens of meV for a pure interlayer state | about 70 meV | 0.7 nm × 0.1 V/nm, order of magnitude only | yes (estimate) |
| C-01 | about 6 meV redshift | 5.7, 5.4 meV | 1.7138-1.7081; 1.7160-1.7106 | yes |
| F-04 | 8.7 T | 8.7 T | 2/0.23 | yes; the 9-13 T range mixes the cited works' calibrations |
| E-02 | 0.94 V at 0.38 V/nm | about 0.95 V | Fig. 5a by eye | yes |

## 3. Quotations

build_claims.py on all 37 claim texts: 32 exact, 1 as words only (D-01), 4 not found (A-01, D-04, E-01, E-02). The five were compared by hand with the text and page images: verbatim and correctly located; the mismatches come from hyphenation, symbols and breaks across figures and pages. The texts behind the Major findings are D-01, C-03 and C-04.

## 4. Consistency

claims.json was built from the registry and the verdict blocks. The synthesis table was updated for D-01 (confidence), E-01 and E-03; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The negative-D level is a flat 2 meV, so 2 to 3 meV is 50 % of tuning; sample 2 agrees | partly | answered with evidence (48 % and 43 % from that level); Major kept because the Results give 0 to 0.5 V/nm, where 1.6 V gives 25 %; confidence High to Medium as experts may weigh this differently | — |
| C-03 | CrI3-order and valley dependence exclude an effect within WSe2; a CB shift would blueshift | no | answered in the block: it ties the response to CrI3 but does not separate VB from screening or binding energy | — |
| C-04 | Shoulder visible in Fig. 3a, amplitude rises, wording is hedged | partly | answered in the block; verdict and severity kept | — |
| E-01 | Two further observables follow the two lines; the assignment is worded as an association | no | verdict raised to Supported (severity removed) | Fig. S6a,b and its caption (Sec. S8): E0 derivative follows the red line (clearly up to about 0.1 V/nm), amplitude fall follows the blue. The unstated criterion affects placement, not the existence of two features. |
| E-03 | The comparison is stated to be qualitative and offered only as complementary evidence | no | verdict raised to Supported (severity removed); confidence Low | Results p. 7 and Sec. S7: "does not provide a quantitative determination of the VB splitting or its contribution". The free slope and offset are what the paper discloses; the widening seen in Fig. 5a and Fig. S6b supports a qualitative contribution. The missing threshold criterion stays noted in the block, I-2 and Methods Topic 6. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 rated Major without answering Fig. S6 | Supported | group_E.md, 06_synthesis.md | E-01 | yes: Partially Supported / Major to Supported |
| 2 | E-03 rated Major on a limitation the paper states | Supported, Low | group_E.md, group_C.md, 06_synthesis.md | E-03, C-03 | yes: Partially Supported / Major to Supported |
| 3 | D-01 did not give the gain from the negative-D level, the authors' best reply | added; confidence Medium | group_D.md, 06_synthesis.md | D-01 | no |
| 4 | I-2 listed E-01, E-03 as Major | rewritten around C-03 | 06_synthesis.md | C-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (the theoretical prediction of the charge-transfer exciton, used in C-04; not a basis of its verdict); C-013 (type-II alignment as cited to ref. 33; ref. 17 carries the statement).
