# Verification log

Done in a fresh context: yes
Web access: yes (records looked up in this phase; sources read from the copies downloaded in this run)

## 1. Sources

List only sources whose result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Mar, Jobic and Ibers, JACS 1992 | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). All 7 records match on lookup. The recorded quotation of each of the 6 was found mechanically in the copy read. For the Major findings, C-002, C-003, C-004 and C-006 were also read at the passages the review relies on. C-003: the indirect constant 4.3 and the "further research" caveat are there.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-2: Rb indirect | 0.30 eV | 0.304 eV | 0.4589 - 4.3×0.03596; dE consistent with Fig. S12 | yes |
| E-02, I-2: Cs indirect | 0.085 eV | 0.085 eV | 0.4542 - 4.3×0.0859 | yes |
| E-04: Cs direct | 0.428 eV | 0.428 eV | 0.4542 - 0.3×0.0859; width read from Fig. S13 about 0.083 | yes |
| E-03: Rb direct | 0.448 eV | 0.448 eV | 0.4589 - 0.3×0.03596 | yes |
| B-08: Te around alkali sites | Rb2 six, next 4.66 Å; K one site six; Cs one site six | 4.661 Å; same pattern | P21/m operations on Tables S2-S4 and Table 1 cells | yes |
| B-06: chains and b | chains cannot run along b | chains lie in ac, but W of adjacent layers coincide in x, z | same script; mirror at y = 1/4 | verdict was wrong |
| D-04: Arrhenius fit | Ea 0.239 ± 0.010; 2Ea 0.477; 0.44-0.58 eV | 0.238 ± 0.010; 0.476; 0.44-0.58 | least squares on seven points 150-300 K, base-10 log | small rounding fix |
| D-05: temperature rise | about 281 K | 281.3 K | 1/(1/250 - k ln(10.3/3.0)/0.239) | yes |
| C-05: d at 9.91° | 8.918 Å | 8.918 Å | 1.5406 / (2 sin 4.955°) | yes |

Figure 11 was re-read at 600 dpi. Its current axis is pseudo-logarithmic below 10 nA, not linear. Allowing for that, it is compatible with Fig. 12 in relative terms; the values read at 1 V above 10 nA (about 150, 58 and 14 nA) were used as checks.

## 3. Quotations

All 44 claim texts were matched against the paper's text: 42 exact, 1 as words only (B-12, subscript), 1 not found (C-05). C-05 was checked by hand and is verbatim apart from a line-break hyphen and the subscript in H2O. D-03's claim text was a figure caption ("The red line is a linear fit...") that does not state the claim judged. It was replaced by the verbatim p7 sentence fragment that states the activated-transport fit.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | n = 4.3 magnifies a batch-dependent width (p9); 0.085 eV for Cs is implausible; the constants are empirical | partly | answered with evidence (Rb gives 0.30 eV; the fault claimed is one of derivation); confidence High to Medium; severity stays Major | — |
| E-03 | p10 already says a rigid direct or indirect assignment is challenging | no | answered with evidence; severity stays Major (headline rule), because p9 still presents direct values as the gaps and cross-checks them | — |
| G-01 | "All synthesized compounds" means K, Rb and Cs (Abstract sentence 1, Conclusions; Li and Na are SI side preparations, p4); DFT and DRIFT cover all three | no: the review counted Li and Na | five-compound argument removed; verdict and severity stand because K and Cs have no transport data; confidence High to Medium | — |
| G-02 | WTe2 being semimetallic is established, and the paper's DFT shows it; a control is not needed | no: the review leaned on the missing control | control recast as a note; verdict and severity stand on the K and Cs transport gap; confidence High to Medium | — |

Severity was re-rated for the four Major findings; none changed. E-02 and E-03 are one problem, as are G-01 and G-02.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 read "along b" as the direction each chain runs. The sentence describes the layer shift bringing chains of adjacent layers into line along b, which Tables S2-S4 confirm | Supported, no severity | group_B, 05, 06 | B-06 | Contradicted (Minor) to Supported |
| 2 | F-02 compared the DFT indirect gap with an experimental direct gap; no experimental indirect K gap exists in the paper, and the DFT direct gap (about 0.5 eV) is above 0.431 eV | Unsupported; block and synthesis bullet rewritten | group_F, 05, 06 | F-02 | Contradicted to Unsupported |
| 3 | D-05 treated heating as removing the support, but a current rise on heating is itself semiconductor-like | Partially Supported: consistent, not clearly independent | group_D, 05, 06 | D-05 | Unsupported to Partially Supported; confidence High to Medium |
| 4 | I-1 and G-01 counted Li and Na among the compounds claimed semiconducting | Rewritten for K, Rb, Cs | group_G, 06 | G-01 | no |
| 5 | I-1, G-02 and the summary treated the missing pristine control as a ground for the verdict | Recast as a note | group_G, 06 | G-02 | no |
| 6 | E-02 and E-03 did not answer the paper's p9-10 caveats | Reply and answer added; E-02 confidence Medium | group_E, 06 | E-02, E-03 | no |
| 7 | D-03 claim text was a caption | Replaced with p7 text; summary "two to four decades" made "about four" | 02, group_D, claims.json | D-03 | no |
| 8 | Ea 0.239 and 2Ea 0.477 | 0.238 and 0.476 | group_D, group_E, 06 | D-04, D-05, E-05 | no |
| 9 | `used_for` lists missed some claims citing C-001 and C-002 | Added | citations.json | A-01, B-01, B-12 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Mar 1992), the original source of the pristine cell and W-W distance. The review takes those values from the paper's Tables 1 and 2; no verdict rests on the source.

Counts after verification: 19 Supported, 13 Partially Supported, 9 Unsupported, 3 Contradicted, 0 Cannot Evaluate; 0 Critical, 4 Major, 21 Minor.
