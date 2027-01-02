# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Gries 1996 (Ref. [24]) | metadata | could not open (not opened) | none | keep as unverified; no verdict rests on it |
| C-014 | Chikina et al. 2014 (Ref. [34]) | metadata | could not open (not opened) | none | keep as unverified; statement marked as from the title |
| C-015 | Mazzola et al. 2018 (Ref. [35]) | metadata | could not open (not opened) | none | keep as unverified; statement marked as from the title |

Valid: C-001 to C-012 (12 sources). Quotations of C-001, C-003, C-004, C-005, C-009, C-011 and C-012 were matched mechanically in the downloaded texts; C-002 by eye (the text extraction prints 1/2 as "21"); C-006, C-007, C-008 and C-010 against the OpenAlex abstracts, with the records (title, authors, venue, year) from the same lookup. The 35 references of the paper had been looked up in Phase 1; Ref. [24], the one not found there, was confirmed on Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1, summary | k⊥ weight 0.45, 0.30, 0.21 | 0.15, 0.09, 0.06 | periodic Lorentzian of full width 1/λ [C-001]: r = exp(−2π·(1/2λ)/G) = exp(−c/4λ), not exp(−c/2λ); ((1−r)/(1+r))²; checked by direct summation. Far half-period share 0.24, 0.18, 0.15 | no; corrected |
| E-02, E-04 | c = 9.835 Å; ΓZ = 2π/c = 0.64 Å⁻¹; period 1.28 | 9.83484 Å; 0.639; 1.278 | C-002 Table I; Fig. 4(a) Γ 3.83, Z 4.47, Γ 5.11 | yes |
| E-04 | (0,0,1/2) shifts by ΓZ/2 | same | C-002 indexes (1 0 l) in conventional units; dashed overlays in Fig. 3 pair Γ with Z and 0.25 with 0.75 ΓZ, a shift of 2π/c | yes |
| E-03, I-5 | maxima 1.28 (0.70), 0.56–0.64 (0.60) | 1.24–1.28 (0.67–0.81), 0.60 (0.53–0.73); |k| limit 0.45–0.7 | mean correlation of normalized row profiles of the embedded Fig. 4 image against Δkz | yes in positions; wording of values loosened |
| F-02, I-2 | arrow separations 0.02 to 0.06 Å⁻¹ | 0.018, 0.023, 0.024, 0.042, 0.041, 0.044, 0.060, 0.034, 0.021 | pixel offsets / 711 px per Å⁻¹ | yes |
| F-02 | calculated splitting ≤ 0.03 Å⁻¹; crossing near −0.29, arrows near −0.39 at EF | same | Fig. 6(a), about 15 px / 552 px per Å⁻¹ | yes |
| F-02 | linewidth 0.2–0.3 Å⁻¹ | same, by eye | Fig. 6(b) | yes |
| B-05 | doublet shift 0.24–0.25 eV | 0.24–0.25 | Fig. 2(c), 172 px per eV | yes |
| B-04 | ratios and λ | same | Fig. 2(d,e); Shirley values show a λ trend between 50 and 150 eV that the block had not stated | yes; text corrected |
| D-03 | v ≈ 2.1 eV·Å | 2.1 | 0.3 / 0.14 | yes |
| E-07 | 0.25 Å⁻¹, 20% | 0.25, 19.6% | 1/4; 0.25/1.278 | yes |
| E-06 | information depth 8–12 Å | 8–12 | 2 to 3 × 4 Å | yes |

## 3. Quotations

All 34 claim texts were matched against the paper's text by `build_claims.py`: 32 exact. E-03 matches as words and was read in the text: verbatim. C-04 is broken across a page by figure captions in the extraction; both halves were read and are verbatim.

## 4. Consistency

No differences after `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The extra features are too strong for broadening, and the claim is worded tentatively | partly; the estimate was wrong by the factor above | estimate corrected and the intensity reply stated; verdict and severity kept: no intensity comparison is made, and the tentativeness (pp. 6–7) concerns which order, not whether there is folding | — |
| F-01 | Splitting is "challenging to observe" and only "evidence" is claimed (pp. 4, 6) | yes | kept Critical: abstract and Sec. 5 state agreement including nodal lines without that caveat | — |
| F-02 | Separation is largest mid-way and shrinks towards both predicted crossings | no | answered with evidence; verdict kept | — |
| C-01 | The paper lists the differences and says "in large part" | yes, in the block | kept Major: the agreement is not measured and the overlays add offset bands | — |
| C-06 | Ref. [9] holds the quantum-oscillation results | yes | none; no comparison is made anywhere | — |
| E-04 | q may be meant in units of the full kz period | yes | kept Major; noted that a Γ↔Z folding still doubles the primitive cell | — |
| E-03 | "appears to have"; conclusions do not use the period | no | severity lowered to Minor | Sec. 3, p. 4 ("appears to have"); Sec. 5 states no periodicity, and the ΓZ component that folding would need is present |
| E-05 | Preference is called slight and another q is not ruled out | no | severity lowered to Minor | Sec. 4, pp. 6–7 ("slightly favor", "do not fully rule out"); Sec. 5 names no q |
| E-06 | Surface origin is offered as a possibility | partly | severity lowered to Minor | Sec. 4, p. 7 ("may be primarily near the surface"; "do not rule out a weak bulk incipient order"); Sec. 5 ("tentatively attributed") |
| B-04 | The assignment is conditional on initial-state effects; Shirley ratios follow λ from 50 to 150 eV | no | severity lowered to Minor; Shirley values added; verdict kept (70 against 115 eV) | Sec. 4, p. 6 ("assuming the observation is primarily from initial-state effects"); Sec. 5 does not use the assignment |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | k⊥ estimate used r = exp(−c/2λ), three times too large a weight | 0.15, 0.09, 0.06 (far half-period 15–24%); summary and I-1 reworded | group_E, 06, claims.json | E-02 | no |
| 2 | F-02 omitted that the separations follow the predicted pattern; it treated a 0.02 difference near the crossings as evidence against | reply stated and answered | group_F, 06 | F-01, F-02 | no |
| 3 | B-04 said λ changes twofold with no matching ratio change, true only for the linear background | both backgrounds stated | group_B, 06 | B-04 | no |
| 4 | Severity of B-04, E-03, E-05, E-06 too high for caveated statements | Major to Minor; I-6 and I-7 moved to minor points | group_B, group_E, 06, claims.json | four | no |
| 5 | Recorded quotation for C-005 concerned Co3Sn2S2, not CeCoGe3 | replaced with the CeCoGe3 sentence | citations.json, ref_12 | G-02 | no |
| 6 | Refs. [24], [34], [35] mentioned without table entries; Ref. [24] listed as not looked up | entries C-013 to C-015 added; record confirmed | citations.json, 01, 06, group_B, group_E | B-06, E-06 | no |
| 7 | "Below about 0.3 eV" ambiguous | "deeper than about 0.3 eV binding energy" | group_C, 06 | C-01 | no |

Final sweep: no source was marked as an error; a search of the phase files found no remaining use of the old estimate.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (that IMFP estimates are semi-empirical, B-06); C-014 and C-015 (that the surface-magnetism examples concern other compounds, E-06). No verdict or severity rests on them.
