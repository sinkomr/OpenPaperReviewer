# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the drafting reasoning)
Web access: yes (some publisher hosts blocked or refusing)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Wang et al., Nature (2018) | abstract | could not open | — | stays unverified; A-02 remains Cannot Evaluate |
| C-011 | Raju et al., Laser & Photonics Reviews (2025) | abstract | could not open | — | stays unverified; D-03 does not rest on its values |
| C-016 | Wilkinson et al., Scientific Data (2016) | metadata | not opened | — | stays unverified; general data-practice standard only |
| C-017 | Hu et al., Nature Reviews Physics (2025) | full_text (preprint, in part) | value not located | — | stays unverified; A-02 remains Cannot Evaluate |

Valid: C-001, C-003 to C-010, C-012 to C-015, C-018 (14 sources).

Record lookup (`verify_citations.py`): 17 of 17 entries matched; C-018, added here, matched on its own lookup. Notices seen on records: C-016 addendum, C-017 correction; neither was opened.

Opened or re-read in this phase: C-006, C-007, C-013 (statements used by D-05, E-02, E-03 found in the text); C-003 and C-004 (basis of the Contradicted verdict A-03; arXiv copies 2510.13256v1 and 2603.23486v1 found and read in part, around the comparisons with bulk); C-018 (abstract). Quotations of C-006 to C-009 and C-013 match the source text mechanically; C-001's does not only because subscripts are lost in text extraction, and was compared by eye. Abstract-only quotations (C-005, C-010, C-012, C-014, C-015) were not fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | 1/Vπ = 0.264 V^-1, 1.8 times Fig. 4c maximum | 0.264; 1.78 | 1/3.79; 0.264/0.148 | yes |
| E-02 | Vπ ≥ 6.8 V, VπL ≥ 2.6 V cm; ≤ about 2.9 if axis doubled | 6.76; 2.57; 2.88 | 1/0.148; ×0.38; 2×3.79×0.38 | yes |
| E-02 | other branch at −7 V about 0.02 | about −0.03 | linear between +0.028 (−10 V) and −0.073 (−5 V), zero at −8.6 V | no, corrected |
| E-03 | Γ = 0.41; 74 and 65 pm/V | 0.413; 73 to 74; 66 | λg/(n^3 r VπL), n = 2.28; 132×1.44/2.6 and /2.9 | yes |
| D-05 | n_g < 1.99; n_g 2.0–2.3 gives 0.35–0.40 dB/cm | 1.99; 2.0–2.28; 0.35–0.40 | own effective-index solve, n = 2.20–2.35, with and without dispersion; 4.343·2πn_g/(Qλ) | yes |
| D-05 | median 0.46–0.53 dB/cm | 0.47–0.53 | same at Q = 0.76e6 | yes |
| D-05 | best-gap rings about 0.35–0.4 (synthesis) | 0.27–0.38 | same at Q = 1.06e6 and 1.29e6 (points read from Fig. 3b) | no, corrected |
| E-06 | 14 kV/cm; about 200 times | 14.2 kV/cm; 202 | 8.5 V / 6 µm | yes |
| A-05 | ≤ 82 nm/h | 82.3 nm/h | 3.6e13 × (3.99 Å)^2 × 0.399 nm × 3600 | yes |
| E-01 | 409 and 439 pm/V, 6.9 % | 408.7; 439.3; 6.9 % | angular projection of r33, r13, r51 | yes |
| A-01 | ratio above 40 | 42 | 1300/31 | yes |
| B-04 | 2.3 times smoother | 2.30 | 385.5/167.2 | yes |
| 4 (ref. 10) | about 0.9 V cm at 6 µm | 0.90 | 0.54×6/3.6 | yes |

Figures looked at again: Fig. 4b and 4c (E-02), Fig. 3b (D-05).

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 34 claim texts exact, 1 as words only (B-01, value 3.989 Å checked by hand), 5 not found (A-02, B-02, B-04, C-09, D-04). Their registry texts were read against the paper's raw text: the differences are words hyphenated across lines and, for D-04, a sentence split by Figures 3 and 4. None belongs to a Major finding. The phrase quoted from p. 6 in I-1 is verbatim.

## 4. Consistency

No difference in verdict, severity or confidence between blocks and the synthesis table before repair. F-05 was changed in the block, the group summary, the table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | Fig. 4c is a small-signal (0.4 V) hysteresis probe, not the Vπ calibration; a ferroelectric can respond more to a 6 V swing that reaches the switching region | partly (alternative iii) | reply added to E-02 and I-1; Major kept: the paper says 4c extracts Vπ at "the maximum EO response" (p. 6) and gives no reconciliation | — |
| E-03 | reff = 132 pm/V lies in the range of other etched BaTiO3 devices, so it is credible | yes (Literature; strongest reading) | none; Major kept: plausibility does not establish the input Vπ | — |
| D-05 | The body restricts the estimate to the 1 µm-gap rings; intrinsic loss includes bend loss; at those rings' own Qi the excess over 0.35 is at most about 0.03 dB/cm | partly (restriction and size not stated) | answered with evidence; verdict and Major kept | — |

Severity re-rated on the rubric's tests. E-02 and E-03: a headline value must be weakened and the modulation result survives, so Major. D-05 is the closest call. The numerical excess is small and rests on an approximate n_g, which alone would suggest Minor. It stays Major because the claim is a headline one judged Partially Supported (rubric: a narrower headline form is Major), and because the Abstract states the bound for "etched waveguides" without the best-ring restriction of p. 5, while the typical ring is near 0.5 dB/cm. No finding meets the Critical test.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Kormondy et al. used in F-05 with no citations entry and marked not read | record checked, abstract opened, added as C-018; F-05 sentence cites it (ref. 37), so the general dependence is established | group_F, citations, synthesis | F-05 | yes: Unsupported to Partially Supported (Minor) |
| 2 | Narrower loss statement "0.35 to 0.4 dB/cm for best-gap rings" did not match the rings' own Qi | "0.3 to 0.4"; per-ring values and the p. 5 restriction added | group_D, synthesis | D-05 | no |
| 3 | Orange branch value at −7 V misread as about 0.02 | about −0.03 | group_E | E-02 | no |
| 4 | Refs. 5 and 6 reported as not readable although open copies exist | arXiv copies read; C-003, C-004 now full_text; new C-004 quotation; "factor of about two" now "1.5 to 3" | group_A, ref_5, citations, synthesis | A-03 | no |
| 5 | Small-signal versus large-swing reply not stated | added | group_E, synthesis | E-02 | no |
| 6 | E-06 did not mention the likely unit slip | added | group_E, synthesis | E-06 | no |
| 7 | Triage said no claim depends on a value from ref. 2 | reworded: A-02 cites refs. 1 and 2 for a value | 01_checklist_and_references | A-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 and C-017 (the thin-film lithium niobate value, A-02, Cannot Evaluate); C-011 (ref. 33's Q values, which D-03 does not rely on); C-016 (the data-deposit standard in methods Topic 6). No Major finding and no Contradicted verdict rests on an unverified source.


Added after this log by the reviewing agent: a cosmetic note under C-05 and in synthesis section 4 that the Fig. 2e caption colours (Ti red, O green) are swapped against the panel labels. No verdict changed; checked against the rendered figure only.
