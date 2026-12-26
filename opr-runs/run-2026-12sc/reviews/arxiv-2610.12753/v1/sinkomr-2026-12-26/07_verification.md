# Verification log

Done in a fresh context: yes (an agent with the phase files and not the reasoning behind them). A container restart interrupted the phase; the review files were restored unchanged, and the phase was resumed.
Web access: yes

## 1. Sources

`verify_citations.py` on `citations.json`: 11 records match; one mismatch, C-002, which is only the year (arXiv 2004, book volume 2005 as cited). Quotations of C-001 to C-012 were matched against the text of the copies read. No Critical finding or Contradicted verdict, and no Major finding, rests on an outside source. All outside sources named in phases 1–6 have an entry.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-012 (12 sources). C-005: the recorded quotation did not bear on junction length; replaced (correction 6).

## 2. Numbers

Recomputed from the vector paths of Figs 1 and 4e and with the RSJ scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-1: V34 at 0.54, 0.55, 0.59 µA | 2.0, 3.1, 7.3 µV | 2.3, 3.1, 7.3 | plot paths minus zero offset | corrected at 0.54 |
| C-07, I-1: V12+V23+V34 vs V14 | within 1 µV | ≤0.3 µV from 0.55 µA; up to 2.7 µV in the jump at 0.535–0.54 | same | corrected |
| C-05, I-2: V14 − V23 up to 0.6 µA | up to 8 µV | 7.8 at 0.59, 9.9 at 0.60 | 24.4 − 14.5 | corrected |
| A-03, A-07: dV23 minimum | −0.177 kΩ at 0.616 µA | same | plot path | yes |
| A-05 | onset 35 nA below dV14 peak | 0.610 − 0.575 = 0.035 µA | | yes |
| C-05: model high-bias dV14 | 0.080 vs 0.057 kΩ | 0.082 (model, 1.15 µA) vs 0.059 (data, 1.3 µA) | | yes |
| C-06, C-12: rms, caption / local-only / free | 3.5 / 5.9 / 2.2 µV | 3.48 / 5.99 / 2.24 | V14, V23, V12, 0.45–0.75 µA | yes |
| C-01: matrix resistances | 71, 11, 30, 30 Ω | same | six-node resistor solve | yes |
| D-07, I-4: central-lobe rms | 0.025 plotted, 0.026 Gaussian; w1 0–0.5 within 3 % | 0.0250, 0.0258; 0.012–0.026 | refit of Fig. 4e points | yes |
| B-09 | 0.64 K; 0.17 K | 0.636; 0.165 | ħvF l/d²; 0.78 ħvF l/3d² | yes |
| D-01, D-06 | 0.115, 0.35 mT | 0.115, 0.351 | Φ0/18 µm², Φ0/5.9 µm² | yes |
| A-08 | 6 and 21 pW | 6.3, 21.3 | V × 0.65 µA | yes |

Fig. 1 was looked at again to confirm which trace is V34 and which V12.

## 3. Quotations

`build_claims.py` against `paper_raw.txt`: 42 claim texts exact, 2 matching as words only (D-02, E-03), 6 not found (A-01, B-06, B-10, C-01, D-05, E-04). All eight were compared in pieces and against the layout text: all are verbatim; the misses come from two-column line breaks and page breaks.

## 4. Consistency

`claims.json` is built from the registry and blocks. The synthesis table was updated for C-05 (verdict, severity) and C-08 (confidence). No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | All pairs have a normal conductance, and the text distinguishes two kinds of nonlocality | yes | none: Josephson coupling of every pair is still not shown | — |
| C-05 | The claim is about the NDLR response only, and agreement is called qualitative | partly | verdict raised to Supported (Major removed) | Sec. II.1, p. 4 ("qualitatively reproduce"); Sec. III, pp. 5–6 (no complete quantitative model). The NDLR is reproduced; other voltages are judged under C-06 and C-07 |
| C-06 | Neighbour-only Josephson networks do not give an NDLR like the measured one | no | answered with evidence: check agrees that they lose V23 or fit far worse; argument rewritten; verdict and severity kept because the modelled sequence differs from the data | — |
| C-07, D-10 | Fig. 3d shows the model; V34 is small; trace labels could be confused | yes, except labels | none: a superconducting region has zero dc voltage, and an end region is resistive with either labelling | — |
| D-02 | V23 carries most of the first voltage, so the central region dominates | no | answered in the block; kept, since both regions switch at the same current | — |
| D-07 | Mode 1 has an independently measured period, and mode 2 dominates for any w1 ≤ 0.5 | yes | none: a mode-1 contribution is not required by the data | — |
| D-09 | A Gaussian represents a distribution of areas, distinct from 5.9 µm² | yes | none: the decomposition is not identified | — |
| B-10, C-13, C-14, C-15 | The data are in the SI | yes | none: the SI is not available and the paper states no caveat that replaces it | — |

Severity changes: C-05 Major to none, for the reason and passages above. All other ratings stand on the rubric's tests.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "The NDLR persists without non-neighbour Ic" omitted that V23 then vanishes, unlike the data | Restated; grid check added | group_C, 05_methods, 06_synthesis | C-06, C-10 | no (C-06, C-10) |
| 2 | C-05 rated Major for a limit the paper states, while C-11 was Supported | Supported; limits kept as notes | group_C, 06_synthesis | C-05 | yes |
| 3 | V34 at 0.54 µA; 1 µV closure | 2.3 µV; 0.3 µV from 0.55 µA | group_C, 05_methods, 06_synthesis | C-07 | no |
| 4 | Gap V14 − V23 "up to 8 µV" | about 10 µV | group_C, 06_synthesis | C-05 | no |
| 5 | A-08 suggested current 0.6–0.7 µA; alternative reading not given | 0.65–0.8 µA; reading added | group_A | A-08 | no |
| 6 | Calado junctions "shorter"; quotation off the point | up to 1.5 µm; new quotation | group_E, ref_30, citations.json | E-02 | no |
| 7 | C-08's removal test is crude | stated; confidence Medium | group_C, 06_synthesis | C-08 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those in the citations table. Published versions were not opened (arXiv copies read). References checked for record only, and [25] and [46], support no statement of the review.
