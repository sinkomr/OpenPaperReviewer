# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Sources were checked against copies fetched in this run (text opened and searched in this phase); records by identifier lookup.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Ref. [20], Connors et al. 2019 | full text (relevant passages) | error | unsupported | B-09 stated a linear rise without the source's qualification (average only, strong dot-to-dot deviations); patched, quotation replaced, verdict unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013, C-014 (13 sources). C-014's recorded quotation (a figure caption fragment) did not show the point cited and was replaced by an abstract sentence; its record lookup first returned HTTP 429 and matched on retry.

Reference-list records (Phase 1): the flags are "year" (the list prints none) and two first-author diacritics ([4], [34]); [19] and [26], rate-limited in the first pass, matched apart from the year on retry.

## 2. Numbers

Vector marker positions and axis ticks were re-read from the PDF independently.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-07 σµ blockade, onset | 3.7-4.9; 6.3-11.3 µeV | same | 9 and 10 markers, 24.95 pt/decade | yes |
| B-07 median S1; rank correlations | 0.43, 0.53, 1.8; 0.87, 0.72 | same | 29 markers | yes |
| A-03, B-01 sweep medians | 4.9, 0.52, 1.9; all 1.38 | same | 85 markers; √1.38 = 1.17 | yes |
| A-03 sweep range in amplitude | 0.65 to 2.2 | 0.72 to 2.2 | √0.524, √4.93 | no, corrected |
| C-05 TMD median, star, ratio | 2.6, 3.6; 1.9-2.6 | 2.56, 3.58; 1.9-2.6 | Fig. 4(f), 16 markers; /1.354 | yes |
| D-01 T1, γ = 1 | 5.1 ns | 5.1 ns | 4ħ²/(1.35/4e9) | yes |
| D-01 T1, γ = 0.97 | 2.5 ns | 2.6 ns | S(4 GHz) = 6.6e-10 µeV²/Hz | no, corrected |
| D-01 ħ²/(πS); γ = 0.8, 1.1 | 410 ps; 60 ps, 50 ns | 409 ps; 62 ps, 47 ns | same formula | yes |
| D-01, D-05 ratio to Ref. [52] | 27 | 27 (19.5 at γ = 0.97) | 0.5/0.0184; 0.5/0.0256 | yes, γ case added |
| D-05 T2* | 383 ps; 670 ps | 383 ps; 672 ps | 1/(1/2T1 + 1/720 ps) | yes |
| D-07 ratios | 18; 39 | 18; 39 | 7000/390; 16/0.41 | yes |
| D-02 Tφ | 148 ps | 148 ps | √2ħ/√(1.35 ln 5e12) | yes |
| B-05 repeat medians | 1.4, 0.3 | 1.38, 0.28 | colour-sorted markers | yes |
| C-03 resonator diamonds | 1.48; 1.22 | 1.48; 1.22 | Figs. 4(b), 2 | yes |
| C-04 correlation | 0.7; 0.5 | 0.72; 0.52 | 1 - S/2.7 | yes |

New in this phase (D-01): Tφ = 140 ps with S1 = 1.35 and √2ħ/σ needs σ² = 44 µeV², γ ≈ 0.99; 410 ps needs γ ≈ 0.89, which would give Tφ ≈ 80 ps.

## 3. Quotations

The claim check matched 31 of 32 claim texts exactly. B-07 is split by the page layout; it was checked by hand against p. 4 and is verbatim. Short quotations in the synthesis were matched against the text: "no reproducible trend" was a paraphrase set as a quotation (corrected); "negligible sensor-induced activation" is split across columns and is verbatim on p. 4. Phase 1 located [52], [22] and [53] on p. 7; they are on p. 6 (corrected).

## 4. Consistency

No verdict, severity or confidence differed between scrutiny blocks, synthesis table and `claims.json` (rebuilt from the blocks).

## 5. Defence pass

No verdict or severity was changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The sensor sweep was run once, so its trend is not a "reproducible" one | no | answered: absence is then not shown either; p. 4 also says no systematic dependence | — |
| B-07 | The spread lies within the full ensemble and may come from gate voltage or drift, not power | yes | none: the plotted dependence on sensor condition remains; cause left open | — |
| B-11 | "Intrinsic" means not an artefact of technique or device environment (p. 5) | partly | answered: supports that reading only; abstract says "semiconductor", p. 3 allows oxide and metal gates | — |
| C-05 | "No measurable" is literally true; a rank test (p ≈ 0.2) resolves no difference | partly | answered: kept Major because the headline needs a stated resolution (median 2.6 times in power) and p. 7 says "significant"; a judgement, confidence stays Medium | — |
| D-01 | A fitted exponent below 1, or the S6 convention, gives 410 ps | partly | answered: the paper's own Tφ implies γ near 0.99; S6 unavailable, confidence stays Medium | — |
| D-05 | "Suggests" is hedged; 0.67 ns is still the same order as lower bounds | yes | answered with evidence: Δ/h = 4 GHz lies inside the range where [52] finds other noise dominant | — |
| D-07 | The GaAs numbers are reported T2* values | yes | none: operating point and bound status differ | — |
| D-08 | BLG viability is backed by coherent oscillations and lifetimes elsewhere | yes | none: the claim says "these results", which are noise results | — |
| D-09 | p. 6: spin and valley qubits couple only indirectly, so outlast charge qubits | no | answered: outlasting a sub-ns charge qubit does not show "no obstacles"; coupling undetermined (p. 6) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [20] linear temperature law overstated | qualified | group_B, ref_20, citations, synthesis | B-09 | no |
| 2 | Sweep range 0.65 | 0.72 | group_A | A-03 | no |
| 3 | T1 at γ = 0.97 given as 2.5 ns | 2.6 ns | group_D, synthesis | D-01 | no |
| 4 | Authors' replies on B-01, B-11, C-05, D-01, D-09 not addressed; D-09 block omitted p. 6's indirect-coupling argument | added | group_B, C, D, synthesis | as listed | no |
| 5 | Factor 27 given only for γ = 1; Δ/h inside [52]'s range not noted | added | group_D, ref_52, synthesis | D-01, D-05 | no |
| 6 | Synthesis listed [25] as supporting wholly, against ref_25; reason for [10], [28] missing | rewritten | synthesis | — | no |
| 7 | Weak quotations for C-012, C-014 | replaced | citations, ref_20, ref_44 | B-09, C-02 | no |
| 8 | Page numbers for [52], [22], [53] | p. 6 | 01_checklist_and_references | — | no |
| 9 | Citation line "partial" although every source the review relies on was opened | "all" | synthesis, run.json | — | no |
| 10 | Paraphrase of the abstract set in quotation marks | reworded verbatim | synthesis | B-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Other entries of the paper's reference list were checked as records only; correction notices on [10], [28], [35], [39], [40] were not read. Ref. [10] (with a notice) is one basis of A-04, which also rests on Fig. 2.
