# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [25] Steinhauer et al. (preprint) | full_text | error | unsupported | "no marked vacancy luminescence" is a room-temperature statement; millikelvin data (Figs. 2a, S4) show reduced oxygen-vacancy emission. B-08 and E-04 redone; ref_25 patched; now corrected |
| C-003 | [15] Krüger et al. | full_text | error | unsupported | attached in 05_methods to a "raw data" standard it does not state; attachment dropped; other uses hold; now corrected |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017 (15 sources). Record lookup: 16 matched; C-010 flagged a year mismatch (2024 preprint, 2025 published), reference text reworded. Abstract-only sources (C-004, C-007, C-011, C-012, C-017) were re-fetched from OpenAlex and their quotations found. C-014: quotation replaced by a more specific one and a caveat on the green 1S label added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, 1S width (Fig. S3) | about 0.3 ± 0.1 meV | 0.30 meV at 30 µW, 0.37 at 150 µW | half-maximum width from pixels of a 600 dpi render, 72.8 px/meV | yes |
| D-02 stress and strain | 10 MPa; 4 x 10^-4 | 10 MPa; 4.2 x 10^-4 | 0.3 / 0.030; 10 / 23 990 | yes |
| D-04 scaling estimate | 4 x 10^12 cm-3 | 4.1 x 10^12 | 2 x 10^10 x (17/7)^6 | yes |
| D-04 strength estimates | 3-5 x 10^13 | 3.1 and 5.5 x 10^13 | -ln(S)/(4 pi r^3/3); 150 and 200 nm | no: now 3-6 x 10^13 |
| D-04 ratio of methods | 8 to 13 | 7.5 to 13 | 3.1/0.41; 5.5/0.41 | no: now 7 to 13 |
| D-04 gap shift | 1.4 meV at 10^13 | 1.42 meV | 0.71 µeV x (10^13)^0.254; extrapolated, and the inversion is steep (density goes as shift^3.9) | yes |
| C-06 Rydberg refit | 2.1708 eV, 79 meV | 2.1708 eV, 79.1 meV | linear fit of five read positions against (n - 0.23)^-2 | yes |
| Fig. 6c values (C-05, C-08) | 6P 0.11 vs 0.17; 7P 0.008, at most 0.019, vs 0.12; law 0.137 | same as figure; (35/7776)/(8/243) = 0.137 | 200 dpi render | yes |
| C-07 width law | 0.11 meV | 0.112 | 1.01 x (2.77/5.77)^3 | yes |
| B-02 change | 10 to 20 % | 11 %, 21 % | 0.04/0.38; 0.08/0.38 | yes |
| D-05 shifts | 19 µeV, 0.12, 0.77 meV; 36 K | 19, 120, 766 µeV; 35.7 K | 2a/(exp(110/T) - 1), a = 14.6 meV | yes |

## 3. Quotations

All 33 claim texts were matched against plain.txt by build_claims.py: 25 exactly, 2 (B-07, E-06) apart from numbers and symbols, 6 (B-06, C-09, D-04, E-02, E-03, E-05) not found. All eight were checked by hand: their letters are all present in order, split by column or page breaks and symbols, so none is altered. Quoted phrases added in this phase ("may indicate", "locates nmax = 7 precisely") were checked against the text. Locations were not found to be wrong.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. The only difference from the draft is B-08 (severity and headline flag).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Major) | 250 nm is long-range shape; short scales tested optically with no scattering and a near-Gaussian mode; Rydberg lines are seen through unpolished crystals | partly | answered with evidence; Major kept, because abstract and Discussion say "optically flat" without limit | — |
| B-02 (Major) | two anneals lower the ratio towards the natural value, identical settings, same batch | partly | answered with evidence; Major kept: one value per condition, one mode quantified, Conclusion says "significantly" | — |
| B-08 (Major) | body says only "may indicate", notes disputed assignments, and the Conclusion drops the inference | no | severity lowered to Minor; headline flag removed | Sec. Effect of annealing, last paragraph ("This may indicate that our growth shares low-oxygen, low-temperature conditions"); Conclusion states only the band match. No conclusion depends on the growth-condition clause, and the Rydberg results do not use it |
| C-01 (Major) | the negative result is reported for the best non-annealed crystals; Fig. 4b shows their high background | partly | none; Major kept: necessity of the annealing step is asserted with no nP-range data or count | — |
| C-02 (Major) | crystals from several batches; "most crystals" reach n = 4; a representative large crystal shown | yes, in I-2 | none; no count, and PL and PLE rest on one crystal each | — |
| C-05 (Major) | the paper calls 7P weak, gives 2.8 sigma, and the line sits at the series energy | partly | answered with evidence; Major kept: the paper goes on to say nmax = 7 is located precisely | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [25] room-temperature statement used as if it covered low-temperature emission | blocks rewritten; reference file, synthesis, citation entry patched | group_B, group_E, ref_25, 06_synthesis, citations.json | B-08, E-04 | No |
| 2 | B-08 severity above what the paper's own hedge leaves | Major to Minor, headline no; main problem I-4 moved to minor points; row removed from headline table | group_B, 02_claims_registry, 00_extraction, 06_synthesis, claims.json | B-08 | No (severity only) |
| 3 | [15] attached to a raw-data standard | attachment removed | 05_methods, citations.json | C-05 | No |
| 4 | green 1S label accepted without [35]'s own reservation | caveat added | group_C, 06_synthesis, citations.json | C-09 | No |
| 5 | density range and method ratio slightly off | numbers corrected | group_D, group_E, 06_synthesis | D-04, E-05 | No |
| 6 | gap offset said to be explained by impurities | softened to "could explain" | group_C | C-06 | No |
| 7 | [32] off-resonance statement presented as counting against a 532 nm measurement | reworded | 06_synthesis | B-02 | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the unsupported form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five sources were read as abstracts only, and most others as preprints (see the citations table).
