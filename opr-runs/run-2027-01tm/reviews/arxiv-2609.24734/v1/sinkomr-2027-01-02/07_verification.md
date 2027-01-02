# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; sources were checked in the copies downloaded during this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Han et al., MoTe2/WSe2 topological Kondo insulator (arXiv:2507.03287v1) | full_text | error | other | The review said the T² departure was not found; the preprint reports it at νx = 1. Reference note corrected; a unit in that note (h/e² for h/2e²) corrected |
| C-006 | Čulo et al. 2021 | metadata | could not open | — | Stays unverified; the search already logged in Phase 4 was not repeated |

Valid: C-001, C-002, C-004, C-005, C-007 to C-014 (12 sources). All 14 records match (verify_citations.py). The 13 quotations of opened sources match their text mechanically.

"Not found" statements rechecked by text search: [10] on release of carriers (holds; its Fig. 3 caption does say a large field leaves the moment unscreened, now noted); [13] on T² departure (wrong, corrected); [75] on a U/W-driven Mott transition and on A ∝ (m*)² for the coefficient (holds; "Mott insulator" appears only for the exhaustion limit); C-006 (no open copy, as logged).

## 2. Numbers

Vector coordinates re-extracted with pdfplumber (Fig. 2e, script kept in the scratch folder); other figure values compared with page renders.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-4: A, fit to 4 K | 250, 229, 197, 107 | 249, 228, 196, 107 | least squares R0 + AT², ν = 2.34 to 2.17 | yes |
| C-04, I-4: fit to 2 K | 201, 164, 146, −75 | 199, 162, 144, −74 | same | yes, within 2 |
| C-04: fit to 1 K | 132, 51, 86, −300 | 133, 52, 86, −298 | same | yes |
| C-04: curve behind A at ν = 2.147 | a plotted curve | none in Fig. 2e | legend of Fig. 2e | no; corrected |
| C-01: ln T fit, 10–30 K | rms 0.06–0.15 kΩ | 0.08–0.18 kΩ (10–30 K, 6 points) | least squares in ln T | no; block corrected, verdict unaffected |
| I-1, D-06: n from RH = −60 kΩ/T | 1.0×10¹⁰ cm⁻² | 1.04×10¹⁰ | 1/(1.602e−19 × 6e4) m⁻² | yes |
| I-1: gate density at ν = 2.07 | 2.0×10¹² cm⁻² | 2.00×10¹² | 2.07 × 9.675e11 | yes |
| D-06: beyond half filling | 6.8×10¹⁰ | 6.8×10¹⁰ | 0.07 × 9.675e11 | yes |
| I-1: Rxx at 0, peak, 2 T | 13, 25, 11.5 kΩ | same | Fig. 4a render | yes |
| F-04: low-T rise | 7–10 % | 7.0 %, 9.9 % | 12.07/11.28; 12.98/11.81 | yes |
| A-01 | 10.93 nm, 0.88° | 10.93 nm, 0.88° | λ² = 2A/√3; 1.68 % mismatch | yes |
| A-06: Δν over 2 T | 0.050 | 0.050 | eΔB/h ÷ n0 | yes |
| B-06 | 0.18 meV, g ≈ 34, 0.41 meV | same | gμBB; kB × 8 K | yes |
| C-07 | 0.6 % | 0.57 % | 12.98/12.906 − 1 | yes |

## 3. Quotations

All 42 claim texts match the paper exactly (build_claims.py --paper). Locations of the claims behind Major findings were checked against the text and pages.

## 4. Consistency

No difference between scrutiny blocks, synthesis and claims.json before the changes below. claims.json was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 (was Critical) | The abstract offers release as part of a consistent explanation; Rxx falls and Rxy reverses as at breakdown in [11]; the low-field Fermi surface is stated as uncharacterized | partly; the drop and sign change in [11] were not weighed | verdict Unsupported → Partially Supported; severity Critical → Major; confidence High → Medium | Abstract ("can be consistently explained"), Figs. 2d, 4a, 4b, conclusion p. 10. The resistance fall and sign change stand; carrier release remains unmeasured |
| B-03 | Figs. 3–4 and the text agree; Fig. 2 has a sign-convention slip | in part | severity Major → Minor | Fig. 3b–d, Fig. 4b,c, p. 6: after correcting the convention every conclusion stands |
| D-04 | The Mott reading is an aside that nothing rests on | no | severity Major → Minor | Abstract and conclusion (p. 10) do not use it; D-tunability rests on Fig. 3a,b between −0.40 and −0.45 V/nm |
| D-05 | β ≈ 2 is a side remark | no | severity Major → Minor | Abstract and conclusion do not use β; conclusions rest on Figs. 2–4 |
| E-03 | Detailed discussion is in Supplementary Note 6 | no | verdict Unsupported → Cannot Evaluate; confidence High → Medium; severity stays Major | p. 8, "see Supplementary Note 6 [61] for detailed discussions" |
| D-06 | nH jump is only called "consistent with" breakdown | yes | none | — |
| B-04, A-03, C-06, D-10, E-02 | Evidence is in the supplement | yes (Cannot Evaluate) | none | — |
| C-01 | p. 7 states that T² fails near ν = 2 | yes (I-4): abstract and conclusion ignore it | none | — |
| C-04 | 4 K window reproduces the values | yes | text corrected on ν = 2.147 | — |
| D-01, F-01, F-02 | Paper says "most consistent with" (p. 10) | yes (I-2) | none | — |
| F-04 | Abstract says only "suggest"; p. 7 says more mechanisms are needed | yes: the abstract suggestion still needs weakening | none | — |
| F-05 | Abstract sentence is general background | p. 4 applies it to this device | none; noted in the block | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 overrated; omitted that [11] shows drop and sign change | Re-judged; I-1 rewritten; no Critical finding remains | group_F, synthesis, claims.json, ref_10, ref_11 | F-03 | yes |
| 2 | B-03 severity | Minor; moved with figure to minor points | group_B, synthesis | B-03 | no |
| 3 | D-04, D-05 severity | Minor; moved to minor points | group_D, synthesis | D-04, D-05 | no |
| 4 | E-03 judged without its supplementary discussion | Cannot Evaluate | group_E, synthesis, ref_57 | E-03 | yes |
| 5 | C-05 Contradicted although "Kadowaki-Woods coefficient" for A is also used in [13] | Partially Supported, Cosmetic, Medium | group_C, synthesis, checklist note | C-05 | yes |
| 6 | Curve attributed to A at ν = 2.147 does not exist | Reworded | group_C, synthesis | C-04 | no |
| 7 | [13] T² departure reported as not found; unit error | Corrected | ref_13, citations.json, synthesis table | none | no |
| 8 | YbB12 "read as quantum criticality" too strong | "strange-metal signature" | group_D, synthesis, ref_78 | D-05 | no |
| 9 | D-09 literature omitted that [11] itself suggested metamagnetism | Added | group_D, ref_11, citations.json | D-09 | no |

Final sweep: after corrections, no source is in use for a statement marked as an error; the [13] "not found" wording was searched for and removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([80]), only the reference note that the paper cites it for a similar Hall relationship (D-05). No verdict or severity rests on it.
