# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source had an error or could not be opened. Valid: C-001 to C-011 (11 sources). The record lookup matched nine of ten; C-004 was flagged only because the reference text had no year, which was added. C-007's quotation was changed from "a few per cent" to "a few percent", the wording of the abstract as read now. Abstracts of C-007 to C-010 were reread through OpenAlex. C-011 (the correction to reference [21], previously mentioned but not opened) was added and opened. Preprint versions stand for C-001 to C-005.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05: ZF minus TF onsets | −0.01(9), −0.02(9), +0.07(8) K | same | 1.14−1.15, 1.04−1.06, 1.14−1.07; errors in quadrature | yes |
| I-1, A-05: amplitude ratio | 1.4–1.5 | 1.44, 1.40, 1.49 | Fig. 3 fit values: 0.027/0.0187, 0.031/0.022, 0.041/0.0275 | yes |
| A-05: ZF to TF ratio, static dilute source | 1.33 | 1.33 | (4a/3)/a | yes |
| A-05: A at 1 T against 80 mT, 2 K | 2.6 | 2.6 | 0.037/0.014 | yes |
| C-05: ΔΛ(ZF) | 0.027, 0.030, 0.041 µs⁻¹ | 0.027, 0.030, 0.041 | Fig. 3 fit curves, Λ(0)−Λ0 | yes |
| I-1 support, summary: onsets below Tc, A–C | 0.26–0.44 K | 0.37, 0.44, 0.26 K | Tc − TΛ | yes |
| C-06: stars against Table I | +0.03 to +0.04 K (A–C), −0.09 K (D) | same | 1.17−1.14, 1.08−1.04, 1.17−1.14, 1.04−1.13; stars rechecked on Fig. 1 | yes |
| A-04 (random) | 80 mT is 1.08, 1.12, 1.20 Hc2 | same | 80/74.0, 80/71.7, 80/66.5 | yes |
| D-05 (random) | 2.7 | 2.70 | 200/74 | yes |
| E-01 (random) | 0.04 mT; about 25 | 0.043 mT; 23 | 0.037/851.6 T; 1 mT/0.043 mT | yes |
| E-03 (random) | 3 and about 7 | 3.2 and 6.8 | 0.27/0.085; 0.27/0.04 | yes |
| G-01 (random) | a ≈ 0.025 µs⁻¹ | 0.025 | 851.6 × 9.72e-3 T × 8e-4 × 3.8 | yes (3.8 is recalled) |

B-03 values read from Figs. 2 and 4 were rechecked on the page renders and agree. The legend colours of B and C in Fig. 2 do appear exchanged: the blue points lie on the 66.5 mT fit, which is sample C's.

## 3. Quotations

All 44 claim texts were matched against a text extraction: 41 exactly, A-07 and A-08 as words only, D-05 not found because of the Hc2 symbols; these three were checked by hand (pp.1 and 8) and are verbatim. Page numbers were wrong for 14 claims (C-05, G-01 to G-07, H-01 to H-06) and were corrected. Short paper quotations inside the Major blocks were checked against the text.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Same onset, shape and near-4/3 amplitude in three crystals is the characteristic relaxation; substitution changes the normal state too | yes, I-1 | none; a part-superconducting zero-field rise stays open | — |
| C-08 | The text also says "a substantial part" and "at least in part" | partly | answered with evidence (I-1 now says so); Major kept because this sentence goes further | — |
| B-03 | 80 mT shows no mixed state whatever the figure labels | partly | severity lowered to Minor | Sec. III.C, Fig. 4(b, c): the excess over the 80 mT curve is small by 55 mT (B) and 50 mT (C), so the normal state at 80 mT and every conclusion stand after the figures are corrected |
| C-05 | The headline reading does not need the baseline argument | no | severity lowered to Minor | Sec. III.B, pp.4–5, Fig. 3: the ZF–80 mT comparison carries the conclusion without this sentence |
| D-03 | Trend is worded tentatively and seen in B and in A's higher fields | partly | severity lowered to Minor | Sec. III.C p.6, Fig. 5(a, b), Sec. V "suggesting", "may": no headline claim uses the trend; the finding calls for a caveat |
| G-07 | Offered as the most natural explanation, not a demonstration; alternatives are called open | partly | severity lowered to Minor | Sec. IV.B.1 ("could be associated"), Sec. IV.B.4 p.10 (muon effects open, irradiation test), Sec. V ("may"): the limitation is stated |
| H-02 | Labelled speculative; pressure tracking "remains important" | partly | severity lowered to Minor | Sec. IV.C p.10, Sec. V: the Summary does not rest on the reconciliation; the omitted disorder data are counted under A-05 |

No verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Five findings rated Major leave the headline and main conclusions standing | Lowered to Minor; issues I-2 to I-5 moved to minor points; I-1 narrowed to A-05, C-08 | 03_scrutiny B, C, D, G, H; 06_synthesis; claims.json | B-03, C-05, D-03, G-07, H-02 | no |
| 2 | Wrong page numbers | Corrected | 02_claims_registry; 03_scrutiny; claims.json | C-05, G-01–G-07, H-01–H-06 | no |
| 3 | A-07 block gave C-002's "mainly empirical" without its conclusion that later results strengthen the link | Qualified | 03_scrutiny/group_A | A-07 | no |
| 4 | Correction to [21] mentioned but not opened | Opened, added as C-011 | 01, 06, citations.json | none | no |
| 5 | C-004 year missing; C-007 quotation wording | Fixed | citations.json | none | no |
| 6 | Verification line said partial although every cited source was opened | Set to all; recalled background stays marked as unchecked | 06_synthesis, run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Recalled background without a cited source (surface-superconductivity ratio in A-04, dilute-dipole coefficient in G-01, Ru-inclusion Hc2 in G-05, flux-lattice broadening in A-06) is marked in the blocks; no Contradicted verdict or Major severity rests on it. The Supplementary Information was not available, and figure values are readings from page renders.
