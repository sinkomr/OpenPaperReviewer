# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Yang et al., Phys. Rev. Lett. 131, 186703 (2023) | abstract | could not open (full text is closed; the 9 nm value is not in the abstract) | none | stays unverified; no verdict or severity rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources). `verify_citations.py`: the first run matched 8 records and the C-002 lookup failed (HTTP 429); a retry by identifier matched it, and the final run matched all 9. Recorded quotations of C-001, C-003, C-004, C-005 and C-006 were matched mechanically against the downloaded texts. C-002, C-008 and C-009 rest on abstract quotations recorded in Phase 4. The C-006 quotation was replaced with one from the same article that also shows the films are sputtered.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1, Pt at 95-110 nm | 30.6, 32.0 mΩ | same | Extended Data Table 1 of the preprint of Ref. [38] | yes |
| D-05, I-1, Pt at 230-270 nm | 10.8-14.4; 11-14 mΩ | 9.0-14.4, plus 5.0 (inverted stack) | same table, all rows with w_Pt 230-270 nm | no, corrected |
| D-05, ref_38, "smallest device" | 0.3 Ω | 0.3 Ω at 65 nm; 35 nm devices exist | same table | no, wording corrected |
| C-04, I-2 | 72 %, 23 %, 12 % | same | 2.3/3.2, 2.3/9.8, 2.3/19.8; Fig. S7b reread (2.5 at 90 nm, 2.0 at 120 nm) | yes |
| D-01, I-2, stray-field Hall | 1-5 mΩ | 1.2-4.8 mΩ per state, 2.4-9.6 mΩ as 2ΔR | 1/(3.5e26 × 1.6e-19 × 1e-8) = 1.8 Ω/T; (27.7/239)² × 1.8 = 0.024 Ω/T; × 0.05-0.2 T; × 2 | partly: compared with 2ΔR data without the factor 2, corrected |
| D-04, I-3 | stack 27.7 to about 30 Ω/sq; gain at least observed | 30.1 Ω/sq; 3.1 × 1.09 = 3.4 | 1/(1/27.7 − 1/239 + 1/740) | arithmetic yes; the assumption of equal diffusion length was missing, added |
| C-07, I-4 | 6.2; 8; t = 5.9 | same | 19.8/3.2; 24/3; 16.6/√(0.8²/5 + 4.8²/3) | yes |
| D-02 | t about 5 | 5.1 | 6.6/√(0.8²/5 + 2.5²/4) | yes |
| D-10, D-11 | about 4000 | 4167 | 100 Ω / 0.024 Ω | yes |
| A-08 | ±2.5, ±1.4 | same | 74.25 × √(2.1² + 2.6²) %; 22.24 × √(5.7² + 2.6²) % | yes |
| A-03 | Q(101) 1.84, Q(003) 1.77 Å⁻¹ | same | 2π√(4/(3a²) + 1/c²); 6π/c; Fig. 1d reread | yes |
| C-08 | within about 0.3 mΩ | 0.4 mΩ (s.d.) | 2.5 − 2.1; Fig. 4d reread | no, corrected |

## 3. Quotations

All 38 claim texts were matched against the paper's text by `build_claims.py`: 35 exact, A-08 as words only (its table numbers were checked by hand and agree), D-11 and D-13 not found by the match. Both were checked by hand and are verbatim: D-11 is broken by a line-end hyphenation ("large-scaledeposited") and D-13 by the two-column layout. Other quotations from the paper used in the findings ("films with different compositions and properties", the S1 and S3 sentences and the conclusion sentences) were also matched; one (the S3 sentence in B-04) was not verbatim and was corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was edited for the changes below (A-03, A-05, C-03, C-06, D-07), and the validator compares the three. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Critical) | GeTe is of the same order as Pt; Ref. [38] quotes 12 mΩ from earlier CoFe/Pt work; the Pt CoFe wires are wider than 100 nm | partly | answered: "same order" reverses rather than narrows "exceeding"; CoFe width does not affect the Pt signal in Ref. [38]; kept Critical | — |
| D-01 | Ti-stack signals are several times the modelled AHE (S4) | partly | answered in the D-01 block; kept Major | — |
| C-03 | reciprocity is one check beside the FEM of S4 | yes | confidence High to Medium (the reciprocity theorem rests on an abstract, C-009) | — |
| C-04 | Fig. S7c gives about 0.3 mΩ; the Ti samples are far above either estimate | yes | none; kept Major | — |
| C-07 | Table 2 and Fig. 4d show means and every device | partly | none; the abstract's pair is the headline and must be restated | — |
| B-03 | p.8 offers two origins, and Ref. [31] shows intermixing without a barrier | yes (other material) | none; the abstract still names interface quality as a lever | — |
| D-04 | p.8 speaks only of a correlation with GeTe2 | yes | none; the abstract states a causal lever | — |
| A-05 | "main difference" means the structural difference shown by XRD; transport may follow from texture | no | verdict Contradicted to Unsupported, confidence High to Medium; kept Major | p.3, "The main difference between GeTe1 and GeTe2 is evidenced by the out-of-plane XRD patterns": the data cannot rank the differences, but do not show the statement false |
| A-03 | the GeTe2 shoulder is weaker, so GeTe2 is still the better textured film | partly | severity Major to Minor | Fig. 1d and p.3: "predominantly c-oriented" leaves the better-texture conclusion standing |
| C-06 | the angles are a supplementary estimate resting on a cited λ; the main text assigns no mechanism | partly | severity Major to Minor | p.8, Conclusions ("cannot be unambiguously assigned"); abstract and conclusions do not use θ; S4 is not referred to in the main text |
| D-07 | p.8 and the Conclusions say switching was not achieved and needs a new design | yes | a lowering to Minor (stated limitation) was tried and withdrawn: the abstract calls the devices FESO devices without that limit, and the claim is headline and Partially Supported; kept Major | — |
| D-11 | the Conclusions state the gap to cascading | yes | none; the abstract's "viable material platform" does not carry it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Pt range at 230-270 nm omitted 9.0 mΩ | range corrected; inverted-stack 5.0 mΩ noted | group_D, synthesis | D-05 | no |
| 2 | 0.3 Ω attributed to the "smallest device" | "at 65 nm" | group_D, ref_38 | D-05 | no |
| 3 | "same order as Pt" presented as an available narrower statement, at odds with the Critical rating | stated as a reversal of the comparison | group_D, synthesis | D-05 | no |
| 4 | stray-field estimate compared per state with 2ΔR data | 2-10 mΩ in 2ΔR | group_D, synthesis | D-01 | no |
| 5 | resistivity argument did not state the equal diffusion length assumption | added; "at least as large" softened to "as large as" | group_D, synthesis | D-04 | no |
| 6 | Ref. [24] conductivity given as one value; the text read has 3e3 and 5e3 S/cm | range given | group_A | A-09 | no |
| 7 | s.d. difference understated | 0.4 mΩ | group_C | C-08 | no |
| 8 | wrong location in the ref_31 note | p.5-8 | ref_31 | B-03, D-03 | no |
| 9 | A-05 rated Contradicted on data that do not show it false | Unsupported, Medium confidence | group_A, synthesis, claims.json | A-05 | yes |
| 10 | severity of A-03, C-06 above the rubric's test | Minor; synthesis problem I-6 (spin Hall angles) moved to section 4 and I-7 renumbered I-6 | group_A, group_C, synthesis, claims.json | A-03, C-06 | no |
| 11 | C-03 confidence High with a theorem read as abstract | Medium | group_C, synthesis, claims.json | C-03 | no |
| 12 | quotation from S3 missed the word "the" | made verbatim | group_B | B-04 | no |

Final sweep: no source was marked as an error; a search of the phase files found none of the superseded values in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Ref. [S2]): that λ = 9 nm could not be checked (C-06, synthesis section 4). Final counts: 16 Supported, 12 Partially Supported, 7 Unsupported, 3 Contradicted, 0 Cannot Evaluate; 1 Critical, 9 Major, 12 Minor.
