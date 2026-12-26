# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open.

Valid: C-001 to C-018 (18 sources). Records looked up with the citation script: 17 matched; C-004 was flagged only because its reference text gave no year (added, 2014). Quotations of C-001, C-002, C-003, C-004, C-005, C-009, C-010, C-011 and C-014 were matched against the downloaded text; C-008 was checked by hand (line-encoding defeats the match); C-006, C-007, C-012, C-013 and C-015 to C-018 were matched against the abstracts fetched again from OpenAlex. Sources behind Critical and Major findings and Contradicted verdicts (C-001 to C-007, C-010, C-014) were opened; C-006 and C-007 as abstracts only.

[31] and [33] of the paper were never opened; no finding relies on them, and this is now listed in the limits.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-3 | p ≈ 0.02; medians 5.3, 10.2 | p = 0.016; 5.3, 10.2 | rank permutation test, 20000 shuffles, on the 9 and 20 values read in Phase 3; Fig. 3e inspected again | yes |
| C-01 | means 4.9, 16.3 | 4.92, 16.29 | means of the same values | yes |
| C-02, I-3 | interference factor 0.4–2.1 | 0.39–2.12 | transfer matrix, hBN 5–200 nm | yes |
| E-06, I-5 | scatter 0.23–0.26 cm⁻¹; shift about 0.2 | 0.228, 0.264; 0.187 | standard deviations and difference of means of values read from Fig. 5b | yes |
| E-04 | p ≈ 0.06 | 0.063 | permutation test | yes |
| E-07, I-5 | 0.06–0.08 %, −6 to −8 meV, −0.7 meV | 0.057–0.078 %, −5.8 to −8.0, −0.70 | 0.19/3.35 and 0.26/3.35; ×103; 0.026×27 | yes |
| F-01, D-06 | offsets 0.19, 0.37 eV | 0.19, 0.37 | 4.09−3.9; 3.9−(4.09−0.56) | yes |
| D-06 | T 8×10⁻¹³ to 1.5×10⁻¹⁵ | 7.9×10⁻¹³, 1.5×10⁻¹⁵ | exp(−2κd), m* 0.2, 0.3 | yes |
| D-05 | E_F 0.157 meV; 30.4 meV | 0.157; 30.37 | πħ²n/m*; (1657.3+7.27)−(1626.5+7.7) | yes |
| F-03 | 254, 171, 160, 119 meV; r0 5.3 nm | same | variational Keldysh script rerun | yes |

## 3. Quotations

All 33 claim texts were matched against paper.txt by the claim script: 27 exact, 4 as words only (B-02, D-05, E-05, F-02; numbers and symbols checked by hand, verbatim), 2 not found (D-03, E-03; both run across a page break in the extracted text, verbatim when joined). Quotations of the paper used in the Critical and Major findings (abstract protection sentence, "E1A") are verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the changes. Synthesis Appendix A was updated for E-07 and F-04; no other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 (Critical) | ZnSe is air-stable and isolates the layer (Secs. 3.2, 3.3; Fig. 4b) | yes: no exposure test; uncapped sample survived too; continuity shown only for the MgSe/ZnSe cap in one area | none | — |
| B-02 | X and X⁰ return at the usual energies after stripping (Fig. 2b) | yes: no pre-cap spectrum; the anneal may heal | none | — |
| C-02 | same sample for both caps; spots differ significantly | partly | answered in the C-02 block | — |
| C-03 | ZnSe quenching exceeds tenfold (Fig. 2a) and MgSe is compared with bare in the text | yes: no MgSe value on a common scale with bare | none | — |
| D-02 | extra lines appear only where MoSe2 is (Figs. 3c,d) | yes: does not show splitting | none | — |
| E-06 | the abstract claims only that Raman was used to check strain, and finds little | yes: headline narrowed to a loose bound | none | — |
| E-07 | the paper says strain is too small to explain the shifts | no | severity Major → Minor | Sec. 4 ("too low to fully explain ... cannot be fully neglected") and Sec. 5 (strain one of three causes): both hold with the corrected coefficient and sign |
| F-01 | the affinity range is stated and type II is offered as a possibility | yes: Sec. 4 and Sec. 5 then treat it as realized | none | — |
| F-02 | the 30 % offset is stated as an assumption | yes: conclusions assign the quenching to alignment | none | — |
| F-04 | dielectric changes are still listed as a cause in the conclusions | no | severity Major → Minor | Sec. 5 ("changes in dielectric function"): no conclusion there rests on the dismissal |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-07 rated Major although the paper's conclusions survive | Minor; moved from main problems to minor points | group_e, 06 | E-07 | no (severity) |
| 2 | F-04 rated Major although conclusions keep the dielectric cause | Minor; I-7 moved to Sec. 4 | group_f, 06 | F-04 | no (severity) |
| 3 | [39] shifts quoted against SiO2 as if they were the effect of adding hBN on top | added that the top-hBN step is about 9 meV | group_f, ref_39, 06, citations.json | F-04 | no |
| 4 | A′1 described as weakly strain dependent; theory value below 1 % omitted | added about 7 cm⁻¹ per %; reworded | group_e, ref_30, 06 | E-06, E-07 | no |
| 5 | "size uncertain by an order of magnitude" applied to the strain | applies to the exciton shift; strain 0.03–0.08 % | group_e | E-07 | no |
| 6 | [C-004] A1g value given for "MBE films" without saying 9 layers | stated | group_e | E-01 | no |
| 7 | C-004 reference lacked a year | added | citations.json | E-01 | no |
| 8 | [31], [33] not listed as unopened | added to limits | 06 | E-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts or preprints, as the citations table records.
