# Verification log

Done in a fresh context: yes
Web access: yes (partly restricted by the network policy)

## 1. Sources

No source in `citations.json` was found in error. One could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Lagoin et al., Phil. Trans. R. Soc. A (2026), ref. [25] | none | could not open | none | stays unverified; no finding rests on it |

Valid: C-001 to C-012, C-014, C-015 (14 sources). C-015 (ref. [11], cited only for its year) was missing from the table and was added.

No Critical or Major finding and no Contradicted verdict rests on an outside source. Checks made: records looked up by DOI with the method's `verify_citations.py` (12 match; C-009 is flagged for the first author only, a two-part surname); quotations of full-text sources matched against the downloaded preprints (C-002 and C-007 checked by hand because of the column layout); abstracts of C-003, C-006, C-010 and C-015 fetched again from OpenAlex and the quotations found in them.

## 2. Numbers

Marker coordinates were extracted again from the PDF vector graphics, and the Fig. 5 densities recomputed with independent code (closed form for the ratio density, numerical integrals for Eqs. 14 and 15).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-09 | source energy 1.5 U_L; 2.0 U_L drawn | same | (1/λ − λ) = 1.5; C1(V/λ − V)(V/λ) / (C1V²) = 2.0 at λ = 0.5 | yes |
| B-06, I-2 | <Q_H> + 2<Q_L> = 0.05 to 3.02, one 6.89 (1e-9 J) | 0.17 to 3.13, one 7.00 | sum of marker values with zero at the drawn zero line | no, offset of about 0.12; corrected |
| B-06, I-2 | one <Q_L> 16.05 above <W> ≤ 15.15 | 16.11 and ≤ 15.21 | same | yes, after the zero offset |
| B-06 | pairing of the two r ≈ 0.91 states | confirmed | Q_H + Q_L + W equals the sum markers (3.85, 3.72) to 0.01 for one pairing | yes |
| B-06 | departures from lines up to 4e-9 J | 4.35 (Q_H), 3.72 (Q_L), 4.10 (W) | marker minus Eqs. (3), (5) | yes |
| B-07 | Fig. 4a ratios −0.32, 0.81, 0.92; plotted 0.27, 0.73, 0.83 | −0.31, 0.81, 0.92; 0.27, 0.73, 0.84 | Q_L/W; marker height in panel b | yes, one value corrected |
| C-08, I-3 | line/correct 1.43, 1.08, 0.65 | 1.44, 1.09, 0.65 | plotted curve over 4 p_z(4(1−η)), μ = 1.5, r = 0.87 | yes |
| C-08 | no μ in 1–2.6 removes mismatch; c ≈ 0.6–1 | same | scan of μ and c | yes |
| C-08 | data/correct 0.8–1.5; data/line 0.6–1.4 | 0.8–1.6; 0.6–1.7 | bin averages; rms ln ratio 0.28 against 0.33 | no; corrected |
| C-09 (added) | counting errors 3–18% | n/a | 1/√(p × 0.406 × 2.7e3), p = 1.02 to 0.028 | new |
| C-05 | curves match "within a few per cent", κkT_H = 9.45e-9 J | ratio 1.000 to 0.1%, 9.34e-9 J | curve over Eqs. (12), (14), (15) | yes, tightened |
| C-01 | rms ln 0.25, 0.43, 0.29 and 0.28, 0.51, 0.26 | 0.26, 0.43, 0.30 and 0.28, 0.51, 0.27 | Fig. 5a symbols against model | yes, within 0.01 |
| A-05 | RC 0.51 or 1.02 ms | same | 51.2 Ω × 10 or 20 µF | yes |
| Topic 1 | J ≈ 4.1e-8 kg m² | 4.2e-8 | α²C1/κ, κ = 9.34e-9/2.16e-6; blade m a²/12 = 4.2e-8 | yes, updated |
| A-04 | 5e14 | 5.3e14 | 2.16e-6 / 4.1e-21 | yes |
| B-06 | about 2.7e3 cycles | 2.68e3 | 1/(histogram level step × bin width), Q_H and Q_L | yes |

## 3. Quotations

All 36 claim texts were run through `build_claims.py`: 20 matched exactly and 2 as words only. The other 14 (A-06 to A-09, B-03, B-05, B-06, B-10, B-11, C-01, C-03, C-04, C-07, D-05) contain symbols or line breaks; all were compared by eye with the PDF pages and agree.

## 4. Consistency

After the corrections `claims.json` was rebuilt from the registry and blocks, and its tier, verdict, severity and confidence were compared with the synthesis table by script for all 36 claims: no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-09 (Contradicted, Major) | p. 2 gives (1−λ)U/λ as a minimum ("at least"), the ideal work on the particle | partly | answered: step (4) and Eq. (5) use it as the work supplied, while step (4) discards C2; kept | — |
| B-02 (Major) | "directly measurable" refers to what the scale permits; V_C is measured and W follows | partly | answered: the branch of G has no series resistor and no current of G is recorded; kept | — |
| B-06 (Major) | only "satisfactory" is claimed; means lie within about 4e-9 J of the lines; sum markers follow Eq. (6); capacitances may differ from nominal | partly | answered: the sum markers do not test <Q_H> = −<Q_L>/λ, and <Q_L> > <W> cannot come from a capacitance value; kept, because the means need recomputing before they can test the theory | — |
| B-07 (Major) | panel b may use another estimator; error bars cover the curve | yes in part | answered: Eq. (8) defines <η> as the ratio of the means; the panel a ratios lie further from the curve; kept | — |
| C-08 (Contradicted, Major) | the line may use another μ or temperature ratio; a corrected line agrees as well | yes for μ | answered: the line needs a ratio of about 3.5–6 against the stated 0.87. A corrected line may agree, but the paper does not show that test; kept | — |
| C-09 (Major) | μ = 1.5 is quoted from the literature (p. 5), temperatures and λ are known, so nothing is adjusted | no | block and synthesis reworded: "no adjustable parameters" is plausible; "quantitatively" is still not shown; kept | — |
| D-01 (Major) | trends agree and Fig. 5a follows the model closely | yes | none | — |

No severity was changed by the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4a values used a zero 0.03 to 0.06e-9 J off the drawn zero line | table and identity values updated | 00, group_B, 06 | B-06, B-07 | no |
| 2 | data/line and data/correct ranges for Fig. 5b were wrong | 0.6–1.7 and 0.8–1.6; "about as well" became "somewhat better" | group_C, 06 | C-08, C-09 | no |
| 3 | B-08 faulted "a suitable choice of the capacitances", but for any colder bath λ can satisfy Eq. (7) (p. 3, p. 4) | verdict Supported, severity removed | group_B, 06 | B-08 | yes: Partially Supported (Minor) to Supported |
| 4 | "Blocked by" was set on claims that also fail for other reasons | removed; the dependencies remain in the registry | group_B, group_C, group_D | B-07, C-09, D-01 | no |
| 5 | C-09 did not credit the literature value of μ | reworded; counting-error estimate added | group_C, 06 | C-09 | no |
| 6 | Small values: κkT_H, J, rms figures | updated | 00, group_C, 05, 06 | C-01, C-05 | no |
| 7 | Ref. [11] record check had no entry in the citations table | C-015 added | citations.json, 06 | none | no |
| 8 | Defence replies added to blocks | one or two sentences each | group_A, group_B | A-09, B-02, B-06, B-07 | no |

Final sweep: no source is marked as an error, so no use of one remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-013 (ref. [25]): only the statement that it could not be checked for μ ≈ 1.5 (C-02 block, synthesis section 6).

Sources confirmed from the abstract only (C-003, C-006, C-010, C-015) support only what their abstracts say. Full-text sources were read as arXiv preprints, not as published. The books [1]–[3] and [9] were not checked and no finding uses them.
