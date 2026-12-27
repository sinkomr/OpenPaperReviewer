# Verification log

Done in a fresh context: yes (a separate agent that had the skill and the output folder, not the reasoning behind the review)
Web access: yes

Mechanical checks, in order: `verify_citations.py` on `citations.json` (12 matches, 1 mismatch = C-009, 1 without identifier = C-014; after the fix 19 matches, 1 without identifier); `build_claims.py --paper paper_raw.txt --write` (32 of 35 claim texts exact, 2 "as words only" = A-07 and D-03, 1 "not found" = D-05; all three checked by hand below); `validate_review.py` at the end.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kim et al., Electromigration reliability of barrierless Ru and Mo, ACS Appl. Electron. Mater. (2023) | abstract (OpenAlex) | error (record lookup: first author did not match; the reference carried no authors) | other | corrected: first author added; the abstract states "do not diffuse into SiO 2" only as background and concludes for Ru, so it supports the diffusion point of D-03 and not adhesion; D-03 wording and summary changed to rest on [5] |
| C-014 | Haynes, CRC Handbook (2016) | none | could not open (book, no identifier) | none | stays unverified; D-02, D-04 note it |
| C-015 to C-020 | [3] Zhan, [6] Boakes, [9] Black, [16] Lo, [26] Wilson and Cahill, [32] Cahill | metadata (record lookup: all match) | could not open beyond the record | none | added to `citations.json` as unverified; they were named in Phase 1 as record checks, and no finding rests on them |

Valid (opened, statement supported): C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013 (12 sources). C-009 is corrected.

What was checked, by source:

- C-002 ([5], arXiv:2406.09106, local `r5.txt` and PDF text): "Both Mo and Ru interconnects exhibit exceptional electromigration performance" and "Among the materials studied, Ru and Mo emerge as the most promising candidates" are verbatim. The Mo barrierless sentence is there ("eliminating the need for an adhesion layer or diffusion barrier on SiO2, low-κ organosilicate glasses, or SiCO dielectric films ... corroborated by multiple studies" with refs 179, 180, which are the two Leśniewska Ru papers, i.e. the paper's [17], [18]); the adhesion sentence cites a different primary source (ref. 101, not opened). [5] says Ru allows barrierless integration "although a thin adhesion-promoting layer might be necessary" and, in its adhesion section, that Ru requires a liner (TiN, TaN) that can be as thin as 0.3 nm; D-02 states the thin-liner caveat. Co "migrates into surrounding" dielectrics and needs thick barriers (drift), not delamination, as D-05 says. Phonon part below 15% "for relevant interconnect dimensions" (B-02 text corrected from "Cu-like cases"). Cohesive energy and EM activation energy (D-04) present.
- C-001 ([4], local `r4.txt`): the recorded quotation is verbatim (two-column layout, matched on the PDF text); TaOx formation along Cu grain boundaries on annealing (27 nm) and the Cu phonon share of <6% are present. The Cu films were made on 3 nm Ta (so the data contain the liner's effect, as C-03 says).
- C-005 ([15], arXiv:2505.07613, `r15.txt`): "the phonon thermal conductivity is measured as 25.5 ± 2.7 W m−1 K−1 for film thicknesses ≥ 30 nm" verbatim; 47.1 ± 12.5 (W, ≥20 nm); SSTR sensitivity lost for Ru ≤30 nm and W below ≈22 nm; Ru 5-100 nm on SiO2, W 3-101 nm on 3 nm Ta; λ of Cu ≈39, Ru ≈6.0, W ≈15.5 nm. All as the review states.
- C-006 ([38], `r38.txt`): the abstract text in the PDF reads "2 - 18 W/mK ... 1% - 40%"; the recorded quotation had the TeX dashes of the arXiv listing ("2--18"), so I replaced it with the PDF wording. Table 1 has Co at 12.20 W/m·K (14.71%) and no Ir or Mo, as recorded.
- Abstract-level sources (C-003, C-004, C-007, C-008, C-009, C-010, C-011, C-012, C-013): abstracts re-read through the OpenAlex record in this phase; every recorded quotation matches (C-012 equals the abstract with its math markup removed, as its note says; C-013 differs only by the abstract's U+2010 hyphen). The access level stays `abstract`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, Eq. 1 (Cu) | 0.51 at 100 nm | 0.511 | 1/(1+39.9/100)² = 1/1.399² | yes; Fig. 2a Cu curve ends at 0.51 |
| B-01 (Ru, Ir, Mo at 100 nm) | 0.89, 0.87, 0.81 | 0.890, 0.872, 0.809 | 1/(1+λ/100)² with 6, 7.1, 11.2 nm | yes (plot 0.885, 0.875, 0.81) |
| B-04, Eq. 1 at 10 nm | Ru 0.39, Ir 0.34, Co 0.21, Cu 0.04 | 0.391, 0.342, 0.210, 0.040 | same formula, d = 10 | yes; plot reads ≈0.37, 0.37, 0.43 |
| B-04, Co curve | 0.90 at 100 nm, 0.62 at 20 nm gives λ ≈ 5.4 nm | 5.41 and 5.40 nm | λ = d(1/√f − 1): 100(1/0.9487 − 1) = 5.41; 20(1/0.7874 − 1) = 5.40 | yes; 11.8 nm would give 0.80 and 0.40 |
| B-05, Cu | model ratio 0.30; data 0.38, 0.12 | 0.302 | f(27)/f(110) = 0.1629/0.5385; Fig. 2b crop: 0.38 and 0.12 | yes |
| B-05, ratios f(25)/f(100) | Mo 0.59, Ir 0.70, Co 0.58 or 0.75, Ru 0.73 | 0.589, 0.696, 0.577 / 0.751, 0.731 | Eq. 1 | yes (Ru at 30 nm: 0.78 against measured 0.71, which does not change the reading) |
| B-06, Fig. 2b | every thickest film at 1.00; Mo 1.20, Ir 1.10 at 50 nm | same | Fig. 2b crop re-read: Cu 110 nm 1.00, Cu 118 nm 1.00, Ru, Ir, Co, Mo 100 nm 1.00, W 30 nm 1.00; Mo 1.20, Ir 1.10 | yes |
| B-06, bulk gap (recalled values) | Ir 100 nm κσ ≈2.4e8, ≈0.08 of bulk ≈3e9; Co ≈0.37 of 1.6e9 | 49 × 35/(L0T) = 2.36e8; 5.9e8/1.6e9 = 0.37; 2.4e8/3.1e9 = 0.08 | L0T = 2.44e-8 × 298 = 7.27e-6; handbook bulk values recalled, not opened (stated as such in the review) | yes, as recalled values only |
| C-02, Cu fall | 2.6 and 7.5 | 2.63 and 7.50 | 1.5e10/5.7e9; 1.5e10/2.0e9 (Fig. 3a crop) | yes |
| C-03, σ_Cu, κ_Cu from κσ | 2.8e7 S/m, ≈200 W/m·K (27 nm); 4.5e7, 330 (110 nm) | 2.80e7, 204; 4.54e7, 330 | σ = √(κσ/L0T) = √(5.7e9/7.27e-6) = 2.80e7; κ = L0Tσ | yes |
| C-03, series through thickness | ≈73 (27 nm), ≈18 (110 nm) | 72.6, 18.1 | σ_eff = 30/(27/2.80e7 + 3/3.69e5) = 3.30e6; κ_eff = 30/(27/204 + 3/2.66) = 23.8; ratio of κσ = 5.7e9/(3.30e6 × 23.8) | yes |
| C-03, parallel | ≈1.23 (27 nm), ≈1.05 (110 nm) | 1.231, 1.055 | σ_eff = (27 × 2.80e7 + 3 × 3.69e5)/30 = 2.52e7; κ_eff = 180; ratio 5.7e9/4.54e9 | yes |
| C-03, mixed readings (added) | not in the review before | 9.4, 9.5 (27 nm); 4.4, 4.4 (110 nm) | κ series with σ parallel, and the reverse | none gives the paper's 5.2 and 2.7; added to the C-03 block and I-3 |
| C-03, paper-implied factors | 5.2 and 2.7 | 5.18 and 2.73 | 5.7e9/1.1e9; 1.5e10/5.5e9 (Fig. 3a, 3b crops) | yes |
| C-04, Cu + Ta against Co, Mo | 2.5 times above the best; D-06 "2.5-3.7" | 2.56 (Co), 3.79 (Mo) | 1.1e9/4.3e8; 1.1e9/2.9e8 | yes; D-06 corrected to 2.5-3.8 |
| C-05, Ta | 1/2.69e-6 = 3.72e5; κ_Ta 2.68-2.70 | 3.717e5; 2.683 (3.69e5), 2.703 (3.72e5) | L0 σ T | yes |
| A-02, 3% on κ_SiO2 | κ∥ error ≈20% at 25 nm | 0.03 × 0.10/0.015 = 0.20 | sensitivities read from Fig. S3 (page 10) | yes |
| A-02, transducer sheet conductance | ≈3.4e-6 W/K against 1.5e-6 | 3.35e-6; 1.5e-6 | 115 × 20 nm + 17.5 × 60 nm (midpoints of Table S1's 110-120 and 16-19 W/m·K); 60 × 25 nm | yes |
| A-02, κ∥ used in Fig. S3 against measured | "2-3 times" | 2.96, 2.43, 1.48 | 145/49, 124/51, 99/67 | no for Co: corrected to 1.5-3 times (A-02 block, synthesis, methods, extraction) |
| A-05, TDTR against SSTR (100 nm) | "2-3 times" | 3.0, 1.8, 2.1 | 49/16.35, 51/28.18, 67/31.77 | approximately: corrected to 1.8-3 times (and 1.5-2.1 against WF values 35, 43, 63) |
| A-03, error bars (Fig. S5 re-read, page 12) | ±45-50% at 25 nm, ±22% at 50 nm, ±15-20% at 100 nm | Ir (32-86)/2/60 = ±45%; Mo (30-83): ±46%; Co (28-86): ±51%; 50 nm ±22-24%; 100 nm ±13-18% | read from the plot | yes (100 nm range is 13-18%, within the stated approximation) |
| A-04, κ_e against bars | Ir all and Mo 50, 100 nm outside; Co and Mo 25 nm inside | same | Fig. S5 values re-read: Ir 27/31/35 against bars from 32/46/40; Mo 42, 43 against 48, 46; Co 55, 58, 63 inside | yes |
| D-07, Fig. S5 σ retention | Mo 0.30, Ir 0.46, Co 0.10 at 5 nm | 0.302, 0.457, 0.095 | 13/43, 16/35, 6/63; at 10 nm 0.65, 0.60, 0.54 (28/43, 21/35, 34/63) | yes |
| D-01/C-06, implied resistivity | Ir ≈21, Mo ≈17 µΩ·cm | 20.8, 16.9 | ρ = L0T/κ_e = 7.27e-6/(35 or 43) | yes |
| Random: Table S1 heat capacities against handbook | Ir 2.96, Mo 2.56, Co 3.75 MJ/m³K | 2.955, 2.560, 3.747 | 131 × 22.56; 251 × 10.2; 421 × 8.9 (recalled c_p, ρ) | yes |

Figure readings that support Major findings were re-looked at on the crops (fig2a-02, fig2b-02, fig3-04) and on pages 10-12 of the PDF; the values in the blocks agree within the stated reading error. Fig. 3b's annealed Cu point at 27 nm is partly hidden behind the Co marker (≈4e8, read as 3.6e8); nothing depends on that difference.

## 3. Quotations

All 35 claim texts were matched against the paper text (`paper_raw.txt` and a page-by-page `pdftotext`) by the script and again by page. 32 are exact. Hand checks: A-07 (the extraction puts a space in "κeff σeff"; otherwise verbatim, caption on p. 4), D-03 (subscript "SiO2" and "low-κ" only; verbatim on p. 3) and D-05 (the sentence runs over the p. 3/p. 4 break, verbatim). Every quotation of two or more words in the review files was also tested mechanically against the paper and the four local reference texts; the misses were quotation-pairing artefacts, outside abstracts (matched separately above) or the following, which were corrected: B-05 quoted "Support the selection of alternative metals" (paper: "support the selection of alternative interconnect metals beyond Cu") and B-07 quoted "Consistent with shorter mean free paths" (paper: "consistent with their shorter electron mean free paths"). All quotations in `citations.json` are within 40 words; the one for C-006 was replaced by the PDF wording.

Locations (printed page numbers): the claim texts of D-01 (the "favorable balance" sentence), D-02, D-03 are on p. 3, not p. 4, and D-05 runs from p. 3 to p. 4; corrected in the registry, the D blocks, the reference files (ref_5, ref_17, ref_18, ref_19), the checklist file and the extraction. A-02's sentence is on SI p. 9 and Fig. S3 on p. 10; A-04's sentence is on p. 10 and Fig. S5 on p. 12 (added to the registry). The caption claims (A-07, C-04) are on p. 4, as stated.

## 4. Consistency

After the Phase 7 changes, verdict, severity and confidence agree between the scrutiny blocks, Appendix A and `claims.json` (rebuilt with `build_claims.py --write`: 35 claims; 19 Partially Supported, 11 Supported, 5 Contradicted; 14 Minor, 10 Major, 11 none; 7 headline claims; no headline-severity problem). Before the changes there was no difference. Each Critical or Major claim appears in exactly one issue heading of section 3.

## 5. Defence pass

Severity re-rated on the rubric's tests alone.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (Major) | The uncertainty budget is in the SI (Eq. S15), plotted in Fig. S5; the figures say "nominal"; the SI says the uncertainty is larger below 50 nm | partly: the review did not say why the stated limitation does not cap the severity | answered with evidence (sentence added to the block); Major kept | SI p. 10 states the larger uncertainty below about 50 nm, but p. 3 ranks the metals at 25-30 nm without error bars or that remark, so the conclusions go on to ignore it (rubric rule on stated limitations); no error bar on σ or κσ anywhere |
| B-02 (Major) | The FOM is a simple estimate: the paper states it is for the electronic part with WF and neglects interface and adhesion-layer effects | partly | answered with evidence; Major kept | p. 2 and SI p. 7 state the electronic-only assumption; they do not state the omission of grain-boundary scattering, and Figs 2b and 3 use total κ; "predictive" (p. 2) is what must be narrowed |
| B-05 (Major) | Only "qualitative" agreement is claimed, and Cu degrades most in both panels | yes (Strongest reading) | sentence added; Major kept | p. 3 claims support "for the selection of alternative interconnect metals"; Fig. 2b against Eq. 1 on ratios: Mo, Ir ratio 1.00, 0.94 against model 0.59, 0.70, within ±45-50% (Fig. S5) |
| B-06 (Contradicted, Major) | The axis label is a slip; the plot is simply normalized and Fig. 3 gives the absolute values | yes (Alternatives) | answered with evidence; Contradicted and Major kept | the paper never names a thickest-film reference; p. 3 says "relative to bulk behavior" and Eq. S7 defines bulk; all thickest films are exactly 1.00 and Mo, Ir exceed 1 (Fig. 2b); B-05 already compares on ratios, so the Cu result is not blocked |
| C-03 (Major, headline) | Eqs S10-S14 describe current through the liner in series, as at a via; geometry in a real line differs | partly | answered with evidence; Major kept | that is the first convention (≈73 and ≈18); the parallel (≈1.2, ≈1.05) and two mixed readings (≈9.4, ≈4.4) do not give 5.2 and 2.7 either; the direction of the claim stands, its magnitude is not reproducible |
| C-04 (Major) | The caption says "at lower thicknesses"; annealed 27 nm Cu with Ta falls below Co | yes | severity lowered to Minor | "eliminating" occurs only in the caption (p. 4); the abstract (p. 1) says "substantially reduced" and p. 3 says "substantially degrades"; Fig. 3b itself shows what remains, so a caption correction leaves every stated conclusion as written; the consequence for the p. 4 conclusion is judged in E-04 |
| D-01 (Major, headline) | "Favorable" is about the balance between transport and integration (p. 3), not the highest κσ | partly | answered with evidence; Major kept | p. 3: "favorable balance ... as shown in Fig. 3c", but Fig. 3c has no Cu and no integration data, and puts Co above Ru and Mo; the balance rests on literature (D-02, D-03) |
| D-06 (Major, headline) | The conclusion is "within this framework" and cites [5], [13], [17]-[19] for integration; [5] reaches the same ranking | partly | answered with evidence; Major kept | the framework's own κσ puts Co first (Fig. 3c, p. 3); "most promising" is carried by the literature, not by the paper's measurements |
| D-07 (Contradicted, Major) | "Reduced resistivity scaling and enhanced transport efficiency" means the normalized ratios (Fig. 2b), where Mo leads | no (the review read absolute κσ and Fig. S5 only) | answered with evidence (Ru in Fig. 2b added); Contradicted and Major kept | Fig. 2b: Ru 0.71 at 30 nm is below Co 0.74, W 0.88, Ir 0.94, Mo 1.00, so the claim fails for Ru on that reading too; on absolute κσ it fails for both (Fig. 3c); Mo is not ahead of Ir in σ at 5 nm (Fig. S5) |
| E-01 (Major, headline) | The framework is defined as the combination of measured κ, σ and the two figures of merit (p. 4), not as a circuit model | partly | answered with evidence; Major kept | p. 4: "quantitative framework for evaluating nanoscale interconnect materials"; not validated (B-05), no uncertainties (A-03), no link to a device metric |
| E-03 (Major) | The new κ are plotted with error bars (Fig. S5) and the SI gives the synthesis, method and inputs (SI pp. 5-10, Table S1); "critical" is a significance word | no | severity lowered to Minor | SI pp. 5-10 and Fig. S5; what is missing (table, replicate counts, characterization, data statement) changes no conclusion beyond those already narrowed in A-03 and E-01 |
| E-04 (Major) | Fig. 3a shows Cu falling 2.6-7.5 times and annealed 27 nm Cu with Ta falls below Co | partly | answered with evidence; Major kept | p. 4 says "demonstrate" for liner and integration constraints that are neither reproducible (C-03) nor measured (D-02 to D-05) |
| A-07 (Contradicted, Minor), B-04 (Contradicted, Minor), C-07 (Contradicted, Minor) | A-07: W's Ta layer is excluded from the data; B-04: "retain" is relative to Cu and to Gall's resistivity analysis; C-07: "minor" refers to the normalized scale | A-07, C-07 yes; B-04 yes | none | A-07: SI p. 5; B-04: Eq. 1 at 10 nm; C-07: Fig. 2b at 27 nm (0.12 against 0.38); all remain Minor |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 rated Major although the overstatement is only in a caption | severity Minor (defence pass) | group_C, synthesis (Appendix A, issue I-3 heading, Minor list), claims.json | C-04 | no (severity only) |
| 2 | E-03 rated Major although the gap leaves every conclusion standing | severity Minor (defence pass); I-5 heading now E-01 only | group_E, synthesis, claims.json | E-03 | no (severity only) |
| 3 | C-009 had no author; its abstract supports only the diffusion point of D-03 | reference corrected (Kim et al.), status corrected; D-03 wording, summary and synthesis lines now rest on [5] | citations.json, group_D, synthesis, ref_extra, 01_checklist | D-03 | no |
| 4 | C-006 quotation not verbatim to the PDF | quotation replaced | citations.json | A-04 | no |
| 5 | B-05 and B-07 quotations of the paper not verbatim | wording fixed | group_B | B-05, B-07 | no |
| 6 | Page locations (D-01, D-02, D-03, D-05; A-02, A-04 figure pages) | corrected | registry, group_D, ref_5, ref_17-19, 01_checklist, 00_extraction | D-01, D-02, D-03, D-05, A-02, A-04 | no |
| 7 | "2-3 times" for the κ∥ used in Fig. S3 and for TDTR against SSTR | 1.5-3 and 1.8-3 times | group_A, synthesis, methods, extraction | A-02, A-05 | no |
| 8 | D-06 "2.5-3.7 times" | 2.5-3.8 | group_D | D-06 | no |
| 9 | B-02 described [5] as finding phonon parts below 15% "for Cu-like cases" | "for relevant interconnect dimensions" (the source's words) | group_B | B-02 | no |
| 10 | Evidence added from the checks: mixed series/parallel readings (C-03); Ru in Fig. 2b (D-07); the SI's own remark on the larger uncertainty (A-03); six record-only sources added to `citations.json` | added | group_A, group_C, group_D, synthesis, citations.json | A-03, C-03, D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-009 is cited only for the diffusion point, as corrected; the phrase "authors not recorded" no longer occurs).

Found while checking and not added to the review: [5] states, in its adhesion section, that Ru requires a TiN or TaN adhesion liner (as thin as 0.3 nm). The review already notes the thin-liner caveat under D-02; Fig. 3c's caption calls Ru "barrierless ... in the absence of adhesion and diffusion-barrier layers", which holds for the films measured but not for integration. No verdict changes.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (CRC Handbook, [13]: melting points and the EM statement in D-02, D-04, which also rest on [5]); C-015 to C-020 ([3], [6], [9], [16], [26], [32]: record lookup only, no finding rests on them). Statements that rest on abstracts only, listed in Appendix B of the synthesis: λ_bulk values of [12], Mo adhesion in [17]/[18] (they concern Ru), the Co statement of [19], the phonon contributions of [7], [37], and the uncited Ru/Mo EM study (C-009). Handbook bulk values used in B-06 and C-06 are recalled and marked so.
