# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Zeldov et al. 1995 | metadata | could not open | — | stays unverified; a further attempt through a university copy was refused by the network policy. E-05 judged Cannot Evaluate |
| C-009 | Anderson 1962 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-014 | Gittleman and Rosenblum 1966 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-022 | Halperin and Nelson 1979 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-026 | JCGM 100:2008 | none | could not open | — | stays unverified; E-01 rests on the arithmetic from the paper's numbers, not on this source |
| C-027 | FAIR principles | none | could not open | — | mention removed from 05_methods.md; entry kept as removed |

Valid: C-001, C-003, C-004, C-006, C-007, C-008, C-010 to C-013, C-015 to C-021, C-023, C-025 (19 sources). Records: `verify_citations.py` reported 24 matches for the 24 entries with identifiers present before C-027 was added. Quotations were matched mechanically against the downloaded full texts or the record abstracts; all were found (C-010 only after allowing for the LaTeX markup of the abstract).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-3: vortex masks in Fig. 4a | 85 ± 8 | about 80 whole circles plus about 12 cut by the frame; about 86 with centres in the frame | circle detector on the crop, every mark checked by eye | yes |
| D-02: field of view | about 1206 µm² | 39.3 × 30.5 = 1198 µm² | frame 997 × 775 px; 10 µm bar = 254 px | yes |
| D-02: flux density | 1.46 ± 0.15 G | 1.47 G | 85/1198 × 20.68 | yes |
| D-02: count expected at 0.5 G | about 29 | 29 | 0.5 × 1198 / 20.68 | yes |
| D-01: mask diameter | about 2.8 µm | 2.8 µm | about 72 px / 25.4 px µm⁻¹ | yes |
| D-01: T* at 0.5 G | 93.4 K | 93.38 K | 94.06 × [1 − (0.5/1044)^(1/1.55)] | yes |
| D-06: effect of three times more vortices | "a factor 3 in B need not remove it" | peaks could reach 47–81% of full height | 2y/(1+y²) = 1/3 or 1/6 gives y = 0.17 or 0.084; then 3y | no; corrected |
| E-01: reduced χ² | 0.70; 1.18 needs J ≈ 390 | 0.700; 390.6 | 231.7/(353 − 22); 1.18 × 331 | yes |
| C-06: T* at 17.6 G | 87.3 K | 87.31 K | same formula | yes |
| C-05: T* at 13 G | 88.5 K | 88.51 K | same formula | yes |
| D-04, I-2: model at 129 G, 90–92 K | about 0.3 kHz | about 0.3 at 90 K, 0.17 at 92 K | read from an enlarged Fig. 4c | partly; now 0.15–0.3 |
| D-03: peak heights | 0.49, 0.57, 0.72, 0.62, 0.6, 0.6 kHz | consistent within reading error | enlarged Fig. 4c | yes |
| D-07: KT temperature for d = 500 nm | about 10⁴ K | about 1.5 × 10⁴ K | Φ0² d/(8π μ0 λ² k), λ(91 K) ≈ 570 nm | yes |
| E-05: flux-noise energy ratio | 2300 K, 3.7 times U0 | 2321 K, 3.72 | 0.2 eV / k; / 624 | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text by `build_claims.py`: 30 exactly; E-05 only as words and A-03 not at all. Both were compared by hand with the text and are verbatim (a page break, symbols and a set fraction defeat the match). The other short quotations in the synthesis and the Major blocks ("disambiguate", "Γ1 ≫ ΔΓ1") were found in the text.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the corrections below; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Γ1 ≫ ΔΓ1 shows a separate delocalized channel | yes: ΔΓ1 stops at 92 K, below the peak | none | — |
| D-02 | the density agrees with the Earth's field | yes, by the count | block now notes the illuminated-area figure as a reason to check the scale | — |
| D-04 | wording is only "can be ascribed", and the zero-field limit is stated | yes: Sec. VI reports the mechanisms as disambiguated, and the model misses at 129 G | none | — |
| D-05 | Table III gives a reason for each exclusion, and field shift alone removes the Gaussian cases | partly: the reasons are qualitative and the hysteresis data are not shown | none | — |
| D-06 | M1 and M2 miss by 3–6 times, more than the field error | the old answer was wrong | answered with evidence (estimate added) | — |
| D-08 | a single amplitude function and two-term rate with shared parameters need not collapse all fields | not before | confidence High to Medium; credit added to block and I-2; severity kept because the causal reading is not shown | — |
| C-03 | the abstract claims a description, and the choices are all stated (Methods VII, VIII, Table II) | partly | kept Major, a judgement call: Sec. VI and Fig. 5 go on to treat the mechanisms as identified | — |
| C-04 | the claim is about where features appear, fixed by shared Γ0 and U0 | no | severity Major to Minor | Methods X (Γ2 fixes Γ0 for both probes); Methods VII and Table II state the Γ2-only spread and separate scales. The conclusion that one rate law places both features survives |
| C-06 | the claim is that static pattern and Γ2 vanish together, which the data show | no | severity Major to Minor | ED Fig. 14b,c (p. 30 of the PDF): both fall near 81 K in the same data set. What remains is the sample label and the tie to the Fig. 3 flake |
| E-01 | the curves do capture the main features | partly | verdict Unsupported to Partially Supported (the narrower statement stands); severity stays Major | Figs. 3c,d and 4c: the joint fit follows the main peaks and cutoffs |
| E-02 | fixed values are stated and several fit starts were used | yes: their uncertainty is not carried through and Γ2 errors have no scale | none | — |
| E-05 | the agreement is with cited works [8], [13] | no: the review had judged it Unsupported without reading them | verdict Unsupported to Cannot Evaluate; severity Major to Minor | Sec. VI and Methods VII, VIII name the works compared; no other conclusion rests on the agreement, so what is needed is a correct table reference and the values |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 said a factor 3 in B need not remove the deficit | replaced with the estimate above | group_D, synthesis | D-06 | no |
| 2 | 129 G model value overstated at 92 K | 0.15–0.3 kHz | group_D, synthesis | D-04 | no |
| 3 | C-04 referred to an untested "three orders of magnitude" sum-rule link without support | restated; severity lowered | group_C, synthesis | C-04 | severity only |
| 4 | C-06 rated above what its own evidence shows | severity lowered | group_C, synthesis | C-06 | severity only |
| 5 | D-08 confidence too high and the test's content not credited | Medium; sentence added | group_D, synthesis | D-08 | no |
| 6 | E-01 rated Unsupported although a narrower form stands | Partially Supported | group_E, synthesis | E-01 | yes |
| 7 | E-05 judged without access to the compared works | Cannot Evaluate, Minor | group_E, synthesis, ref_8, ref_13 | E-05 | yes |
| 8 | FAIR cited from recall without a table entry | removed | 05_methods, citations.json, synthesis | none | no |
| 9 | Main problems listed findings that are now Minor | moved to section 4; I-4 to I-5 renumbered | synthesis | C-04, C-06, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [8] (C-002): agreement of B0 (E-05, Cannot Evaluate) and the melting exponent used in C-05; [34] (C-009), Gittleman–Rosenblum (C-014), Halperin–Nelson (C-022): background to the models, no finding rests on them; JCGM 100 (C-026): the weighting practice in E-01 and the methods topic.
