# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Deger et al., TlSbTe2 thin films (Ref. [41]) | metadata | could not open | none | stays unverified; G-05 keeps saying only the record was confirmed |

Valid: C-001 to C-009, C-011, C-012 (11 sources). Record lookup (`verify_citations.py`): 11 matches; the 1 "not found" is 10.5281/zenodo.18482807, which is the finding of C-011 (lookup repeated on 2027-01-02: HTTP 404, responseCode 100). Passages behind C-001, C-002, C-003, C-004 and C-008 were re-read in the copies opened in this run; for the others the recorded quotation was taken as it stands.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | fit 2.5–8 times the Ref. [45] density | 1–8 over all T; 3–8 at low T | 0.4 to 3.1 over 0.4 (×10¹⁸); 1.25 and 3.1 over 0.4 | no, corrected |
| F-01 | S2 below estimate at 65–100 K; 0.095 against 0.14 at 77 K | below at about 65 and 77 K only; 0.095 against 0.13 | Fig. 8b re-read at 800 dpi | no, corrected |
| F-02 | factors 8, 6, 4; 0.7–3 | same | 0.76/0.09; 0.27/0.045; 0.40/0.10 | yes |
| G-07 | peak about 1 T at 10 K, 5.5 T at 150 K; 0.9 T from Ref. [47] | same; S2 12 K about 1.5 T | Fig. 4a,b; 1/1.15 m²/Vs | yes, S2 added |
| D-03 | n = 1.25×10²⁴ m⁻³ | 1.25×10²⁴ | 2×9.6×10⁴/(1.6×10⁻¹⁹×0.96) | yes |
| D-07 | 0.009 and 0.22 mW/Km; "hundreds of times below" | same; ratio 430–830 at 10 K, smaller at higher T | n e μ² B L0 T; Ref. [48] Table I at 10 K | yes, temperature added |
| E-02, E-03 | Eq. (A13); missing cosh | slope reproduced for Reff = 1, 3, 5 | Galerkin solution of Eq. (A6); regular l = 1 solution is (x cosh x − sinh x)/r³ | yes |
| G-03 | 0.3 meV at 10¹⁷ cm⁻³ | 0.33 meV | e²/(4πε0·200·21.5 nm) | yes |
| A-04 | S2 maximum near 5 K | same | Fig. 2b | yes |
| C-01 | 9% and 23% | same | 4/47; 8.5/37 | yes |
| Wording | 5/2 is 24% below π²/3 | 24% | (3.290 − 2.5)/3.290 | yes |
| D-06, new | Drude form fits χ⊥ for Reff = 1–5 | rms 1.0, 1.5, 1.3, 0.9% of peak; μ_fit/μ 0.21, 0.45, 0.61, 0.77 (Reff = 1, 2, 3, 5) | Galerkin solution of Eq. (A6), least squares over μB = 0.25–8 | added in this phase |

## 3. Quotations

All 42 claim texts were matched mechanically: 35 exact, 3 as words only (A-02, A-04, D-02), 4 not found (A-03, C-02, C-04, D-04). All seven were compared by hand and are verbatim; the differences are line-break hyphens, a page break and symbol rendering. The paper quotations in the Major findings (D-06, G-01, G-02, G-08) match.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the repairs; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | Only "roughly" and order of magnitude is claimed, against a sample called somewhat cleaner | partly | severity lowered, Major to Minor | Sec. IV, "Therefore the order of magnitude of the fitting parameters is consistent with our interpretation": that holds at low T; the temperature range needs a caveat, and the lack of independent n is already counted in G-02 |
| D-06 | Near percolation connected regions are large, and Eq. (1), the large-Reff form, fits very well | no | verdict raised to Partially Supported (percolation does favour large regions); severity kept; fit argument answered with a computation | — |
| F-01 | Measured changes are larger nearly everywhere; the excess is from electron puddles; the 50 K kink is said to be unexplained | partly | verdict Contradicted to Partially Supported; severity Major to Minor | Sec. IV and Fig. 8b: S1 at all T and S2 below about 55 K bear the sentence out; two S2 points differ by about 30%, and no conclusion in Sec. V rests on this test |
| F-02 | Only order-of-magnitude agreement is claimed | no | verdict raised to Supported (was Partially Supported, Major) | Sec. IV, "While the order-of-magnitudes roughly fit, the measured field-induced changes are bigger": all ratios in Fig. 8b are within a factor of ten |
| G-07 | At low T the peaks are at 1–1.5 T, as the Ref. [47] mobility predicts; only a semi-quantitative link is claimed | no | verdict Unsupported to Partially Supported; severity Major to Minor | Sec. V with Fig. 4a,b: "roughly at µB ∼ 1" holds at 10–12 K; with that restriction the sentence stands, and G-08's weakness is counted there |
| G-01 | A nonmonotonic Drude shape is unlike any reported phonon Hall signal | yes (block, I-1) | none | — |
| G-02 | Fitted n and μ are reasonable for puddles, so the magnitude is accounted for | yes (I-1, D-05) | none | — |
| G-08 | Field dependence plus the percolation seen in earlier work on this compound | yes (block, I-1) | none | — |

Headline claims: B-01, B-02, B-03 Supported; G-01, G-02, G-08 hold in a narrower form and are Major, as the rubric requires.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Density ratio "2.5–8" | 3–8 at low T | group_D, ref_45, synthesis | D-05 | no (severity yes) |
| 2 | "Percolation says nothing about puddle radius" overstated | percolation favours large regions, not Reff ≫ 1; computation added | group_D, synthesis | D-06 | yes |
| 3 | S2 points at 86–97 K called below the estimate | below only near 65–80 K | group_F, 05_methods, synthesis | F-01 | yes |
| 4 | F-02 rated against more than the sentence says | Supported | group_F, synthesis | F-02 | yes |
| 5 | G-07 ignored that the statement holds at low T; "simulation at T = 0" wording loose | narrowed form stated | group_G, ref_47, synthesis | G-07 | yes |
| 6 | "The only external density" (Ref. [47] also gives a simulated 10¹⁷ cm⁻³) | "the measured density the paper cites" | group_G | G-02 | no |
| 7 | Ref. [37], not opened, described as if checked | attributed to the paper | group_G | G-09 | no |
| 8 | Checklist P-10 listed F-01 as a wrong number | removed | 05_methods | F-01 | no |
| 9 | ref_50 "claims informed: none" | B-07 | ref_50 | B-07 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Ref. [41]); G-05, on the origin of ε for TlSbTe2. No Critical or Major finding and no Contradicted verdict rests on it. All other cited sources were read as arXiv versions or, for Ref. [44], as an abstract; published versions were not opened.
