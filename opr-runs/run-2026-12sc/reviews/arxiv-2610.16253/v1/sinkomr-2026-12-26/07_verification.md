# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error without repair or as could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Munafò et al. 2017 | abstract | error | unsupported | patched: the statement in Phase 5 narrowed to what the abstract supports |

Valid: C-001 to C-011 (11 sources). Records looked up with `verify_citations.py` after adding the identifiers found for C-002 and C-005; the published article for C-005 was not opened (read as its preprint).

The registry records behind the reference-list title mismatches (refs 13, 16–19, 21, 22, 26, 27) are lookups used to check the paper's own reference list, not sources relied on as evidence, so they have no entry. Rechecked: 13 (article number eabb6003), 16, 17, 18, 19, 21, 22, 26 and 27 differ from the printed reference as stated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3 table, D-07 | 2.53, 1.74, 1.95, 2.03, 2.19, 2.50, 2.85, 2.96, 3.15, 2.70, 2.74 | 2.53, 1.71, 1.94, 2.02, 2.18, 2.49, 2.85, 2.96, 3.15, 2.70, 2.74 | 2Δavg/(0.086173 × TcA), Δavg reread from Fig. 4b | yes, within reading error |
| D-03 implied Tc | 3.42 … 7.19 K | 3.42, 3.59, 4.60, 4.80, 5.49, 5.24, 5.01, 5.61, 6.21, 6.51, 7.19 K | 2Δavg/(0.086173 × plotted ratio) | yes |
| D-01 ratios | 5.1, 3.6, 4.0, 4.0, 4.1, 3.1; 4.3 at 4.0 K | 5.13, 3.63, 4.03, 4.01, 4.11, 3.07; 4.29 | 2Δl/(kB TcA), Fig. 3 gaps | yes |
| D-02 | 1.8–2.3 | 1.78–2.29 | 2Δs/(kB TcA) | yes |
| D-07, D-08, I-7 | 2.64 with ω = 34% | 2.64 | Δavg = 0.670 meV, TcA 5.9 K | yes |
| C-03 | 0.363; 0.46 meV | 0.363; 0.458 | 0.08 Δl + 0.92 Δs | yes |
| D-04 | 4.3, 1.65 | 4.28, 1.63 | MgB2 7.1 and 2.7 meV, 38.5 K | yes |
| I-8, C-07 | 0.30 against 0.9 meV | 0.30 against 0.89 | 1.02 tanh(1.76 √(6.4/4 − 1)) | yes |
| E-02 | 1.7 mV at 0.98 GPa | 1.66 mV | half-height bar, Fig. 5e | yes |

Also checked against the figures: Fig. 4a ratios, weighted by ω, reproduce Fig. 4b (2.46 at 0.42, 3.35 at 1.19 GPa).

## 3. Quotations

All 33 claim texts compared with `raw.txt`. 21 matched exactly. Of the other 12, B-01, D-01, D-02, D-04, D-06, D-07, D-08 and E-05 match once symbols and spacing are removed; A-04, B-02 and D-03 differ only in how the extraction orders "TcA"/"TcR"; E-01 is split by a figure caption across pp. 4–5 and was checked by hand. None mislocated.

## 4. Consistency

`claims.json` was built from the blocks with `build_claims.py`. Appendix A of the synthesis was updated for A-04 and E-06; no other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 | The peak width grows from 0.9 to 1.8 mV independently of any model, and fitted r falls steadily | yes, I-1 | none; stays Critical | — |
| E-07 | Fig. 5c–f show dips near 2 mV followed by humps | yes, the same structure is in Fig. 5a, b | none; stays Critical | — |
| D-01 | 3.25 and 3.06 are near 3.52; the statement holds elsewhere | yes | none | — |
| D-03, D-08 | A different Tc was used, and Figs. 4a and 4b agree | partly | answered: Fig. 4a and 4b share the lower Tc, which matches no plotted set | — |
| D-07 | A rise remains with TcA | yes | none | — |
| C-02, C-01 | Two-gap fits are clearly better from 0.98 GPa, not only at 1.39 and 1.78 | no, understated | answered: statements corrected from Fig. 3c–f; verdicts and severity unchanged | — |
| C-05 | The rise in ω is visible in Fig. 3 labels whichever value holds at 1.19 | yes; ω carries no uncertainty and feeds D-07 | none | — |
| C-06 | The central peaks are reproduced; dips are a known contact effect | yes, I-4 | none | — |
| C-07 | The fits follow the spectra at every temperature | yes | none | — |
| E-03, E-04 | The group's ambient work shows anisotropy and rules out isotropic two-gap fits | partly | answered in I-9 [C-005]; unchanged | — |
| A-01, A-02 | Soft contacts are standard; the text says spectra are reproducible | yes; no repeat is shown | none | — |
| E-08 | Offered only as "suggests" | yes; it rests on E-07 | none | — |
| A-04 | TcA sits at the resistive onset at 1.58 GPa; coupling ratios use the junction's own TcA | no | verdict lowered to Partially Supported; severity Major → Minor | Fig. 2b: resistance about 85–90% of normal at TcA; Results p. 4: ratios use junction TcA, so they do not depend on the coincidence |
| E-06 | The wrong panel was placed; r(P) does not use it | no (severity) | severity Major → Minor | Fig. 5a–f and Conclusion p. 6: r(P) comes from the 0.30 K fits, so it stands when the panel is replaced |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | TcA said to match neither onset nor zero resistance | It is near onset at 1.58 GPa | group_A, synthesis | A-04 | yes: Contradicted/Major/High → Partially Supported/Minor/Medium |
| 2 | Duplicate panel rated Major | Re-rated; moved to Section 4 with its figure | group_E, synthesis | E-06 | severity only |
| 3 | "Spectra vanish by 5.0 K" at 0.65 GPa | "Nearly vanished at 5.0 K" | group_E, synthesis | E-06 | no |
| 4 | Two gaps said to be clearly preferred only at 1.39 and 1.78 GPa | 0.98–1.78 GPa | group_C, synthesis | C-01, C-02 | no |
| 5 | Reasoning on the Δ jump cited the wrong pressure interval | Reworded | group_E | E-05 | no |
| 6 | 3.6 K at 0.42 GPa relied on an unprinted gap | Removed; added that Figs. 4a and 4b agree | group_D, synthesis | D-03 | no |
| 7 | Ref. 36 preprint recorded as giving a 0.1 meV minimum; it gives 0.15 meV (0.10 is an ARPES value) | Record, verdict on ref. 36 and synthesis corrected | ref_36, synthesis | E-04 (note) | no |
| 8 | Ref. 36 record "not found"; ref. 29 record unchecked | Both found and recorded | ref_36, ref_29, Phase 1, synthesis | — | no |
| 9 | Refs. 21, 22 called consistent without being relied on or read | Statement removed | group_B | B-01 | no |
| 10 | C-012 cited for more than its abstract says | Narrowed | Phase 5 | — | no |
| 11 | Ref. 21 mismatch described as only K against Cs | Described as a title mismatch | synthesis | — | no |
| 12 | Duplicate-panel figure had clipped axis labels | Re-cropped | figures | E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003, C-004, C-006 and C-012 were read as abstracts only.
