# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; source texts were the copies downloaded in this run, re-opened from the scratch folder)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | [12] Zema et al. 2024 | metadata | could not open | | B-02, B-07 stay Cannot Evaluate |
| C-017 | [31] Shera thesis | none | could not open | | B-02, B-07, C-01 stay Cannot Evaluate |
| C-018, C-019, C-021 | theses [32], [33], [38] | none | could not open | | named in the limits; E-08 stays Low confidence |
| C-020 | [36] Gatti and Manfredi | none | could not open | | optimal-filter expression marked as recalled |

Valid: C-001 to C-007 (7 sources): record matches; quotation found in the source text (C-007 in a non-layout extraction, the two-column layout breaks it); versions as noted in citations.json. C-008 to C-010 and C-012 to C-016: record matches only, not opened, left unverified. C-022 (journal version): record only, unverified.

Entries C-008 to C-022 were missing from the citations table and were added. A sentence in the synthesis limits that relied on an unrecorded automated summary of a web page was removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | V(Au) = 6×10⁻¹⁰ m³; table unit wrong by 1000 | V = 6×10⁻¹³ m³; T = 18 mK in µJ/K | 3×10⁻⁶ m² × 2×10⁻⁷ m; 7.7×10⁻¹³ J/K ÷ (71 × 6×10⁻¹³) | **No.** Corrected |
| D-02 | Cu/Au 1.95 vs 1.7 | 1.95; 1.71 | 1.5/0.77; (97×0.25)/(71×0.20) | yes |
| D-02 | 0.17 mm² for Al/Au | 0.17 mm²; 18 mK (23 mK with 0.13) | 0.09 + 0.08; 1.3×10⁻¹³ ÷ (71 × A × 0.6 µm) | yes |
| F-02 | Cu/Au noise 1.4, 45, 250 | 1.36, 41, 245 | of.py | yes (within read error; now "about 40") |
| F-04, I-2 | σ ratios 0.75, 26, 35; factor about 20 | 0.75, 26.2, 34.8; 19.8 | of.py | yes |
| Table 1 ratios | 2.82, 12.4, 4.4 | 2.82, 12.4, 4.40 | 267.2/94.6 etc. | yes |
| E-02, E-03 | 1.94, 1.31, 0.33 keV | 1.94, 1.31, 0.33 keV | fig6.py; plot also viewed | yes |
| D-07 | 10 µs to 1 ms | same | (1 mm)²/D, D = 10⁻¹ to 10⁻³ m²/s | yes |
| D-05 | "larger coupling-related quantity for Cu in DFT" | λ 0.20 vs 0.18 (DFT), 0.14 vs 0.15 (exp.) | Table 2 of [35]; the 17.6/19.6 columns are phonon thermal conductivity | wording corrected |

## 3. Quotations

All 40 claim texts were matched against a non-layout extraction: 37 exact. B-03 (words only), D-02 (table row) and E-08 (sentence split across pages) were compared by hand with the layout text and are verbatim.

## 4. Consistency

claims.json was built from the registry and blocks with build_claims.py; synthesis Appendix A was updated for the four changed rows. Blocked-by entries on B-04, F-03 and F-04 were removed: each fails on its own grounds.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Fig. 3 shows both hit types faster; [12, 31] found the same | yes (bridge detector undescribed; [12, 31] unread) | none | — |
| B-04 | If only the port changed, faster decay with a larger W heat capacity implies conductance wins; §5 says "consistent with" | yes (the premise is not shown; no estimate) | none | — |
| B-05 | §5 limits the port result to pulse decay | yes (scope sentence still includes resolution; headline rule gives Major) | none | — |
| D-01 | Area and thickness are part of the collector; p. 9 states noise differs | no | answered with evidence; Major kept because §5 does not return to the noise limitation | — |
| F-03 | Cu is better despite worse noise | yes (one device each; Au assembly unrepresentative) | blocked-by removed | — |
| F-04 | Noise limitation stated on p. 9; templates differ | partly | answered with evidence | — |
| F-05 | "Consistent with" is hedged; Al/Au has the lowest C | partly | answered with evidence | — |
| D-05 | Explains only the Cu pulse shape; not in any conclusion | no | severity lowered Major → Minor | Abstract and §5 (p. 11) do not use the clause; the collector results they state come from Table 1 |
| E-02 | Widths may be one fit component | no | answered with evidence (Au left half-width); severity lowered Major → Minor | §5 (p. 11) rests on the Table 1 baseline resolutions, obtained by the procedure of p. 9, not on these widths |
| F-02 | "Slightly worse" refers to the signal band | no | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 5: below about 30 Hz the noise ratio is 1.4 to 3, where the slow templates carry most signal; Cu noise is still worse, so the sentence's direction stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Au film volume off by 1000, leading to a false finding that the heat-capacity unit was wrong | Recomputed; µJ/K is consistent with 18-21 mK | group_D, 05_methods, 06_synthesis, claims.json | D-02 | yes: Contradicted → Partially Supported (Minor) |
| 2 | "Slightly worse" judged on the whole band only | Signal-band reading considered | group_F, 06_synthesis, claims.json | F-02, F-03 | yes: Contradicted Major → Partially Supported Minor |
| 3 | Severity of D-05 and E-02 above the rubric test | Lowered | group_D, group_E, 06_synthesis, claims.json | D-05, E-02 | severity only |
| 4 | Noise/template/resolution mismatch was filed under F-02 | Moved to F-04 (main problem I-2); note added to E-06 | group_F, group_E, 06_synthesis | F-04, E-06 | no |
| 5 | D-05 summary named a quantity the source does not give | Reworded | group_D | D-05 | no |
| 6 | Citations table incomplete; statuses unset | 15 entries added; statuses set | citations.json, 06_synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [12] and [31] (B-02, B-07, C-01, all Cannot Evaluate); [1], [2], [11], [17], [18], [20], [22], [23] (standard background in A-03, A-05, A-06, A-07, judged on established knowledge at Medium confidence); theses [32], [33], [38] (limit of the E-08 literature search); [36] (optimal-filter expression, recalled); the journal version (existence only). No Major finding and no Contradicted verdict rests on an unverified source.
