# Verification log

Done in a fresh context: yes
Web access: yes (limited by the network policy)

## 1. Sources

No source cited in phases 1 to 6 was found to be misattributed, misdescribed or nonexistent. The sources below were not opened; each is listed because it is named in the review.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Mendioroz et al. 2009 | metadata | could not open (not attempted beyond the record; no finding rests on it) | — | added to the table as unverified |
| C-012 | Horai 1971 (ref 39) | metadata | could not open (not attempted beyond the record) | — | added as unverified; B-05 stays Cannot Evaluate |
| C-013 | Clauser and Huenges 1995 (ref 40) | none | could not open (book) | — | added as unverified |
| C-014 | Gray and Uher 1977 (ref 41) | metadata | could not open (not attempted beyond the record) | — | added as unverified |
| C-015 | Chen and Decker 1992 (ref 42) | metadata | could not open (not attempted beyond the record) | — | added as unverified |
| C-016 | Ho, Powell and Liley 1972 (ref 7) | metadata | could not open (not attempted beyond the record) | — | added as unverified; E-01 does not rest on it |

Sources C-004 (ref 23) and C-006 (ref 45) stay unverified at abstract level, as Phase 4 logged; no Major finding or Contradicted verdict rests on them.

Valid: C-001, C-002, C-003, C-005, C-007, C-008, C-009, C-010 (8 sources). Record lookup: 15 records match; C-013 has no identifier. C-010 carries an addendum notice, noted in the table. Supporting quotations of C-001, C-002 and C-003 were matched in the full-text copies; those of C-005, C-007, C-008, C-009 and C-010 against the OpenAlex abstracts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: MegKe k⊥ three ways | 0.30, 0.39, 0.50 | 0.302, 0.388, 0.500 | ρc_pD; e√D; e²/(ρc_p), Table S1 | yes |
| B-03: implied over measured ρc_p | +12, +10, +29, −3 % | +12, +11, +29, −3 % | (e/√D)/(ρc_p) | yes, within rounding |
| B-04: anisotropy | 20.6, 2.7; 18.4, 2.75 with e√D | same; 16.4 for MegHc with e²/(ρc_p) | D∥/D⊥ and k∥/k | yes |
| D-07: R and sensitivity table | 2.6, 1.4, −0.1 and 18 variants | all reproduced | (d/2)(1/k⊥ − φ/k_sheet − (1−φ)/k_Meg) | yes |
| D-08: k_Meg that removes the hectorite excess | 0.059 | 0.059 | 0.32/(1/0.18 − 0.68/5.71) | yes |
| D-09: bound on MegIl R | "near 1 × 10⁻⁹" | 0.94 linear 2σ; 1.8 at k⊥ = 0.18 | as D-07 | no: widened to 1–2 × 10⁻⁹ |
| C-05, I-5: in-plane exponent range | 3.3 to 6.8 | 2.9 to 6.8 | ln(k₁/k₂)/ln(v₁/v₂), three pairs | no: lower end corrected |
| A-07: size modes | MegKe 0.9 µm, below 1 µm | ≈ 0.95 µm; MegHc ≈ 0.7 µm | Fig. S2A rendered at 600 dpi | MegKe not resolvably below 1 µm |
| A-04: TEM periods | 1.10, 1.28, 1.83 nm | same | Phase 3 Fourier script rerun | yes |
| A-02: Meg mass fractions | 21, 20, 38 % | 21, 20, 38 % | formula masses | yes |
| C-02: C11, C44 | 163.1, 3.10 GPa (MegHc) | 163.0, 3.12 | ρv² | yes |
| D-05: sheet ratio | 3.5 | 3.49 | 5.71/1.635 | yes |
| A-08: mean free path | ≈ 1 nm | 1.0 nm | 3k/(ρc_p v) | yes |
| E-01: h-BN anisotropy | ≈ 88 | 87.5 | 420/4.8 | yes |

## 3. Quotations

All 39 claim texts were matched mechanically by `build_claims.py` (24 exact, 1 as words only, 14 not found). The unmatched ones were matched again with ligatures and the lost "ff" of the extraction normalised. Those still unmatched (B-03, B-07, C-04, D-01, D-04, D-06, E-01) differ only in symbols or superscript reference numbers and were compared by eye with the extracted text; no wording differed. Registry annotations that had entered the text of B-01, B-02 and D-07 were moved to the Location line. Page locations were checked against per-page extraction; a number of them were off by one and were corrected (abstract p. 2, conclusion p. 15, among others).

## 4. Consistency

After the repairs, `build_claims.py` reports no disagreement between blocks, registry and `claims.json`, and the synthesis table was updated by hand for C-06. D-13 was flagged headline although neither title nor abstract depends on it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | k was computed from ρ and c_p on purpose; e is only a by-product | yes, B-02 and B-03 | none | — |
| B-03 | "reasonable agreement" allows for photoacoustic uncertainty above the fit errors listed | yes, B-03 Alternatives: no such uncertainty is stated; MegKe differs by about five times the combined error | none | — |
| C-05 | the paper says such models have limited applicability (§3.2) | no | answered with evidence: §4 restates Umklapp control without the limit | — |
| C-06 | the wording is only "consistent with", and interfaces are shown by the series model | no | severity lowered Major → Minor; verdict stays Unsupported | §3.1, Fig. 5B (p. 13): the hectorite excess resistance does not use the velocity exponents, so the conclusion that interfaces add cross-plane resistance stands (D-08) |
| D-02 | the interlayer carries so little heat that sheets must dominate | yes, D-02 Strongest reading; it does not test mixing for two silicates | none | — |
| D-07 | the paper states that confinement is neglected and calls the model an approximation (§3.1) | partly | answered with evidence: the abstract states "negligible" and "depend strongly" without that limit | — |
| D-09 | the fitted value is zero within error and tiny beside MegHc's 2.6 | yes, D-09: small difference of large terms under one assumed k_Meg | none (bound widened) | — |
| D-10 | the paper offers structure of the intercalate or hydrogen bonding as possible causes (§3.1) | yes, D-10; the abstract names surface chemistry | none | — |
| D-13 | the velocity correlation and Table S2 show the stiff composite conducts best | yes, D-13: one stiff example does not rank causes | headline flag removed; severity stays Major (main explanatory conclusion of §4) | — |
| E-02 | nanosheet selection plainly changes the anisotropy | yes, E-02: that half stands | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | In-plane exponent range given as 3.3–6.8 | 2.9–6.8 | group_C, synthesis | C-05 | no |
| 2 | C-06 rated Major | Minor, with reason; moved to Minor points | group_C, synthesis | C-06 | no (severity only) |
| 3 | D-13 marked headline | headline no; removed from the headline table | registry, group_D, 00_extraction, synthesis | D-13 | no |
| 4 | Upper bound on MegIl R given as about 1 × 10⁻⁹ | roughly 1–2 × 10⁻⁹ | group_D, synthesis | D-09 | no |
| 5 | MegKe size mode said to lie below 1 µm | at about 0.95 µm, not above 1 µm | group_A | A-07 | no |
| 6 | 3.04 for MegHcNA attributed directly to Table S1, which lists no k | stated as computed from D, ρ and c_p | group_B, 00_extraction, synthesis | B-07 | no |
| 7 | Alternative-route anisotropy of MegHc not shown in the synthesis | 16–18 added | synthesis | B-04 | no |
| 8 | Page locations off by one; spraying concentration cited to p. 22 | corrected | registry, group files, 00_extraction, ref files | several | no |
| 9 | Registry annotations inside quoted claim texts | moved to Location | registry | B-01, B-02, D-07 | no |
| 10 | Named sources missing from the citations table | C-011 to C-016 added; limits updated | citations.json, synthesis | B-05, E-01 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-004 (ref 23), only A-09 (Cannot Evaluate); C-006 (ref 45), the remark in C-05 that the scaling law was not checked; C-011 (lock-in method paper), checklist item P-20; C-012 to C-015 (refs 39–42), only B-05 (Cannot Evaluate); C-016 (ref 7), none.
