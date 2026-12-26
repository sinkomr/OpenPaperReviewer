# Verification log

Done in a fresh context: yes
Web access: yes (record lookups for DOIs and arXiv ids; some repository hosts are refused by the session's network policy and were not worked around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Ghazanfari et al., Chem. Mater. (2024) | metadata | could not open | — | stays unverified; E-06 stays Cannot Evaluate |
| C-006 | Guo et al., The Innovation (2025) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-007 | Kobayashi et al., Inorg. Chem. (2016) | metadata | could not open | — | stays unverified; D-05 also rests on C-008 |
| C-009 | Sheath et al., Inorg. Chem. (2022) | none (no identifier) | could not open | — | stays unverified; E-07 rests on the paper's own wording |

Valid: C-001, C-002, C-003, C-004, C-008, C-010 (6 sources). Record lookup: 9 of 10 records match, C-009 has no identifier; the titles of C-003 and C-007 are shortened in the reference text and agree on comparison by hand. Quotations of the six opened sources were found in their texts. No Critical finding or Contradicted verdict rests on an unverified source. Reference 39 was reopened (Figures 3 and 4, rendered).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | µeff ≈ 2.53 µB, Cs4 | 2.53 | Fig. 4d at 600 dpi: 180.6 (200 K), 299.5 (295 K); C = 95/118.9 = 0.80; √(8C) = 2.53; θ = 56 K | yes |
| B-05 | Cs2 3.42, Rb 2.23 from the same lines | 3.42, 2.23 | Cs2 line: 162 at 300 K, θ = 63, C = 1.46; Rb: 243, θ = 149, C = 0.62 | yes |
| B-06 | Cs2 data/fit 62.1/59.7, 75.6/73.4, 82.4/80.2 | 62.0/59.4, 75.5/73.2, 82.5/80.0 | pixel reading, 600 dpi | yes |
| B-06 | crossing near 143 K | about 140 K | data 52.5, line 52.7 at 140 K | no, corrected |
| E-03 | per Cr 0.0012, 0.0014; ratios 2.6, 7 | 0.00126, 0.00137; 2.6, 7.3 | (b + 2ac)/3/7; b = 0.0165, 0.0173; ac = 0.0050, 0.0056; here 1/306, 1/100 | yes |
| E-03 | H∥b agrees within 1.3 | 1.4 | 0.0033 / (0.0165/7) = 1.40 | no, corrected |
| E-03 | unit of reference 39's mole | one formula unit | θD = (12π⁴·21·R / 5β)^(1/3), β = 0.0415: 99.4 K, as they report | yes (inference) |
| E-03, at 0.1 T | — | 2.4 | (1.75 + 2×0.56)e-2/3/7 = 0.00137; 0.0033/0.00137 | supports |
| B-08 | 1.47 (1.72); DFT average 3.0 | 1.47 (1.72); 3.0 | S(S+1) = (µeff/2)²; (2×(2.4+3.1+3.0)+4.0)/7 | yes |
| B-03 | 11 % of Cr in oxytelluride | 10.7 % | 0.05×16/(0.95×7+0.05×16) | yes |
| A-05 | EDS Te 2.9 standard deviations | 2.9 | (6.64−6.44)/0.07 | yes |
| E-05 | 0.41 is under 1 % of 7R ln 5 | 0.44 % | 0.41/93.8 | yes |

## 3. Quotations

All 48 claim texts were matched against the paper's text: 42 exact, 2 as words only (A-13, E-03), 4 not found by the script (C-07, D-01, D-02, D-07). The four, and E-03, were checked by hand and are verbatim; hyphenation and a page break defeat the match.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after all changes; the synthesis table rows of the changed claims (C-05, B-08, B-09, E-03) were updated to match. 48 claims: 20 Supported, 9 Partially Supported, 7 Unsupported, 6 Contradicted, 6 Cannot Evaluate; 0 Critical, 10 Major, 17 Minor, 1 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (was Critical) | The abstract claims neutron order only for A4; for Cs2 order with a small net moment is measured, and only the modulation is inferred by analogy | in part | verdict lowered to Partially Supported, severity lowered to Major | Abstract p. 1 (neutron sentence names A4 only) and Figure 4a, c (pp. 19–20): the Cs2 magnetic claim survives as order near 114 K with a small net moment; the title survives with the modulation limited to A4 |
| A-03 | The paper says "predominant Cr2+ character" and that metal–metal contacts may also stabilize the pyramid | yes (Topic of valence) | none: abstract and conclusion still call the pyramid a fingerprint | — |
| B-03 | An impurity moment only adds, so the intrinsic moment is even further below the ordered one | no | answered with evidence in the block; Major kept because intrinsic moments are not shown and reference 39's crystals have none | — |
| B-06 | Below about 140 K the Cs2 curve does lie below the line, and the departure above is small | in part | answered; reading corrected; claim text narrowed to the Cs sentence | — |
| B-07 | "Is the form expected for" is a suggestion | yes | none | — |
| B-08 | Competing interactions are argued separately from exchange paths and DFT | no | severity lowered to Minor | p. 24 (competing signs from the Cr–Te–Cr geometry and energy mapping): the conclusion on competition does not need the moment value |
| B-09 | The trend is descriptive and no headline uses it | no | severity lowered to Minor | Table 3 (p. 20) differences stand; abstract (p. 1) and conclusion (p. 26) do not use the interlayer-spacing cause |
| C-03 | p. 23 states the Cs vector rests on compatibility | yes | none: abstract and p. 5 drop the caveat | — |
| C-06 | New reflections and a small net moment imply near compensation | yes | none | — |
| C-07 | Reflections at 2 K show the order is magnetic; the 17 K difference is alkali content | yes | none: no onset temperature, no composition of the magnetization specimen | — |
| D-06 | A4 keeps the triangle edges and square diagonals (p. 24) | no | answered with evidence in the synthesis; Major kept | — |
| E-03 | Compare with H∥b alone (within 1.4), or their normalization is off | in part | answered in the block; confidence lowered to Medium; alkali-content proviso added to the quoted claim | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 rated as if nothing narrower stood | Partially Supported, Major, Medium; synthesis issue I-1 moved to Major | group_C, registry, synthesis, claims.json | C-05 | yes |
| 2 | B-08 and B-09 rated Major although every conclusion stands without them | Minor; moved to synthesis section 4; I-5 and I-6 retitled | group_B, synthesis, claims.json | B-08, B-09 | no (severity) |
| 3 | B-06 crossing temperature and readings slightly off; claim text mixed the Rb sentence, which holds, with the Cs one | about 140 K; text narrowed | group_B, registry, synthesis, claims.json | B-06 | no |
| 4 | E-03 quotation cut off before the authors' proviso | full sentence quoted and the proviso answered | group_E, registry, claims.json | E-03 | no |
| 5 | E-03 "within 1.3"; unit assumption unsupported | 1.4; Debye-temperature check added; confidence Medium | group_E, synthesis, claims.json | E-03 | no |
| 6 | A-15 basis cited p. 4, where the paper says Te:Cr correctly | basis is Abstract p. 1 and p. 10 | group_A, claims.json | A-15 | no |

Values checked and left unchanged: B-05, D-04, E-04, A-15 verdicts.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the K2Cr3S4 precedent; A-03 literature line, E-06), C-006 (the database survey of rare lattices; reference triage only), C-007 (direct exchange in layered tellurides; D-05, with C-008), C-009 (CrO5 pyramids in Sr2CrO3CrAs; E-07).
