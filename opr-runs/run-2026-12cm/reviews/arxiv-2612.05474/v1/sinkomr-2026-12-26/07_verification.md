# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Cam et al. 2022, ref. [46] | abstract | could not open (full text); record confirmed | none | stays unverified; C-05 stays Cannot Evaluate. Publisher page and PDF tried once more: HTTP 503 |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (13 sources).

- Record lookup (`verify_citations.py`): 14 of 14 DOIs match on first author and year. The four titles it could not compare as text (C-001, C-003, C-006, C-011) differ only by markup or line breaks in the registry record.
- All 13 full-text quotations were matched by program against the text of the preprint Phase 4 read. Published versions were not opened.
- Numbers attributed to C-001, C-004, C-008 and C-013 were also found in those preprint texts.
- No Critical or Major finding remains, and the three Contradicted verdicts (A-03, A-05, E-06) rest on the paper alone.
- A search of the phase files found no outside source cited without an entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, section 4 | MoS2 2s-1s bounded at about 0.14 µeV µm² | 0.139 | 1.39 × 0.1 | yes |
| D-03 | 0.39 µeV µm² | 0.388 | (8π/7) × (1.47e-3 µm)² × 5.0e4 µeV (b/a as read by Phase 3) | yes |
| B-02 | 18.6 meV | 18.62 | 17.5 + 2.1 × 63/118 (points as read by Phase 3) | yes |
| B-04 | 25.1 meV | 25.14 | 24.6 + 0.8 × 44/65 (points as read by Phase 3) | yes |
| D-08 | 0.050 ± 0.008 | 0.0504 ± 0.0077 | inverse-variance mean of 0.071(15) and 0.043(9) | yes |
| D-09 | mean 1.20, χ² about 3.5 | 1.205, 3.53 | weighted mean of 1.19(9), 1.19(8), 1.08(12), 1.39(12) | yes |
| D-13 | 0.65, 0.78, 0.37, 0.43; factors 1.5, 2.0, 2.95, above 4.2 | 0.645, 0.778, 0.374, 0.424; 1.50, 1.99, 2.95, 4.25 | 2 E_B r_B² with Table S2 values, divided by Table I | yes |
| C-09 | errors 0.8, 1.7, 1.2 meV | 0.78, 1.72, 1.22 | quadrature sums | yes |
| C-10 | 8.4 meV | 8.40 | 76.2 meV nm² / (0.70 × 3.6²) | yes |

Figures S9 to S12 were looked at again as page images for the Contradicted verdict E-06 and for E-01.

## 3. Quotations

All 55 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 45 exact, 6 as words only (B-05, D-07, E-01, E-06, E-09, F-02), 4 not found (C-03, C-05, D-12, E-08). All ten were checked by hand against the text. The differences come from symbols, hyphenation, a table splitting a sentence and two-column layout. No claim text was changed. Other quotations from the paper in the scrutiny blocks were not separately matched.

## 4. Consistency

No claim differed in verdict, severity or confidence between its scrutiny block and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks after the changes. The group F summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (was Major) | The MoS2 entry is reported openly as an upper bound, which is a measured result, and the ratio is measured. | no: the block noted that p. 4 says so but rated it Major | verdict lowered to Supported; severity Major to none | p. 4 ("We therefore refrain from specifying a nominal value … we report a conservative upper bound of 0.1 µeV µm2") and Table I ("< 0.1"). The rubric makes a limitation the paper states at most Minor unless the conclusions ignore it. The conclusion (p. 5) quotes no MoS2 value and calls it "particularly low", which a bound supports. |
| F-02 (was Major) | Table I has an entry for every material and quantity; one is an upper limit, and the text says so. | no | verdict lowered to Supported; severity Major to none | Same passages. "Complete" and "comprehensive" (abstract, p. 5) hold with a bound as the MoS2 entry, and no conclusion needs a MoS2 value. |

Both are headline claims, for which the rubric allows Partially Supported only with severity Major, so a severity below Major required the verdict Supported. This is a judgement experts might weigh differently; confidence is set to Medium. The suggestion to state the bound in the abstract is kept in section 4 of the synthesis.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 and F-02 rated Major for a limitation the paper states | Supported, no severity, Medium confidence; issue I-1 removed; summary, section 4, section 8 and headline table rewritten to match | 03_scrutiny/group_F.md, 06_synthesis.md, 05_methods.md (P-8), claims.json | F-01, F-02 | yes |
| 2 | E-01 said the D1 heating rate falls to about a quarter of the 1/δ² line at 53 meV; Fig. S11(c) shows about a tenth to a third | reworded | 03_scrutiny/group_E.md | E-01 | no |
| 3 | C-005 note did not record the Phase 7 retry | added | citations.json | C-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. [46]). The values the paper quotes from it (13–24 meV in Mo-based and about 1.5 meV in W-based monolayers, C-05) are not checked, and the verdict is Cannot Evaluate. The synthesis says so.
