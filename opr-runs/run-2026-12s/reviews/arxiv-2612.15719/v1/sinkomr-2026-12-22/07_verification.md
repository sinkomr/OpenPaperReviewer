# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | [13] Pechen et al. 1994 | metadata | could not open | — | stays unverified; E-02, E-03 remain Cannot Evaluate |
| C-009 | [14] Basov and Timusk 2005 | abstract | error | unsupported | citation dropped from B-06; sentence marked unverified |
| C-012 | [20] Mogro-Campero et al. 1995 | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-010, C-013 (9 sources; records looked up, abstracts re-read, C-002 preprint text searched). C-002's reference was given its year (1995) after the record check flagged it. A repeat record lookup of C-005 failed once (lookup error); it had matched on the first run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 (draft), C-02: max plotted Tr | 0.47, 3.6, 5.3, 5.8% | 0.47, 3.55, 5.28, 5.79% | red-marker coordinates, panel (b), inset excluded; log panel (a): 0.47, 3.57, 5.30, 5.82% | yes |
| I-1 (draft): "the 28.9 cm⁻¹ difference does not depend on a fit" | 7.3% not reproduced | line value 6.6–7.2% | no points between 28.828 and 28.881 cm⁻¹; flank points (about 5% at ±0.035 cm⁻¹) with width 0.11 imply about 7%; least-squares Lorentzians over ±0.15 and ±0.4 cm⁻¹ | no |
| I-1 (draft): 28.9 width | 0.12–0.19 cm⁻¹ | 0.10–0.12 cm⁻¹ | same fits | no |
| I-1 (draft): 18.05 width | 0.072–0.078 cm⁻¹ | 0.06–0.073 cm⁻¹ | fits with and without baseline, several windows | in part |
| D-03 | 7.2/0.034 ≠ 180; F = 100 implies spacing 3.4 | 212; 3.4 cm⁻¹ | 7.2/0.034; 100 × 0.034 | yes |
| Table I rows | Q = 167, 300, 263, 154 | 167, 301, 263, 154 | ν/FWHM | yes |
| C-06 | Tr = 0.46% at 7.2 cm⁻¹ | 0.46% | 1/(1 + 376.7 × 1.22×10⁶ × 3×10⁻⁸)² | yes |
| Methods Topic 3 | model width at 18.05 ≈ 0.10 cm⁻¹ | 0.099–0.104 cm⁻¹ | film–substrate–film transmission, n = 3.07, 0.45 mm | yes |
| B-03 | λL(0) = 0.306 µm | 0.306 µm | 1/(2π × 5196 cm⁻¹) | yes |
| C-08 | shift −0.29 cm⁻¹ | −0.29 cm⁻¹ | −(6.968 − 6.458)/2π × 3.6 | yes |

Fig. 5 (28.9 cm⁻¹: about 7.3%, 0.11) and Fig. 7 (50 K and 5 K values) were looked at again and agree with the readings used.

## 3. Quotations

All 32 claim texts were matched mechanically: 19 exactly, 10 as words only, 3 not found (B-01, D-04, D-05). The three were checked by hand against the text; they are broken by line or page breaks and are verbatim. The numbers in the words-only matches of headline and resonance claims (C-02, C-04, D-03, B-03, B-04) agree with the paper. The arXiv listing abstract was checked: it omits the sentence on permittivity and loss.

## 4. Consistency

No mismatch between blocks, synthesis table and `claims.json` before the changes; after them `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | Table I gives line-fit values; the 28.9 cm⁻¹ sweep has no point at the apex, and a Lorentzian through the plotted flanks gives about 7% and 0.11 cm⁻¹; other modes agree within sweep scatter | no | verdict changed to Supported | Fig. 4, p. 5 (points at 28.9 cm⁻¹), with Table I, p. 6 and Fig. 5, p. 6: the refit reproduces the quoted end values within about 10%, so the claim stands |
| D-01 (Major) | Same; and even the raw maximum, 5.3%, is over three times MoRe's 1.6% | no | verdict changed to Supported | Fig. 4, p. 5 and Fig. 5, p. 6: Q 235–280 and 6.6–7.2% from refits against 29–30 and 1.6% |

The missing fit procedure and uncertainties remain, and are listed as a minor point and in Methods. Because C-02 and D-01 are headline claims that stand, they carry no severity.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Maximum plotted points at 28.9 cm⁻¹ treated as the line peak although the apex is unsampled; fitted ranges too high in width | Refits reported; issue I-1 removed; summary, sections 2, 4, 7–9 and appendix rewritten | 03_scrutiny/group_C.md, group_D.md, group_E.md, 05_methods.md, 06_synthesis.md, 00_extraction.md, claims.json | C-02, D-01 | yes: Partially Supported / Major → Supported |
| 2 | D-04 lowered on the same 18.05 cm⁻¹ widths, which other fit choices do not support | Block restated with the range | 03_scrutiny/group_D.md, 06_synthesis.md | D-04 | yes: Partially Supported / Minor → Supported |
| 3 | [14] cited for residual absorption, which its abstract does not state | Citation removed | 03_scrutiny/group_B.md, citations.json, 06_synthesis.md | B-06 | no |
| 4 | Reference of C-002 lacked a year | Year added | citations.json | B-04, B-05, B-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than its removed entry in the sources table.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [13] (C-006): E-02, E-03 and the paper's benchmark Q ≈ 180; [20] (C-012): one remark under A-02 that it was not read.
