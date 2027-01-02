# Verification log

Done in a fresh context: yes
Web access: yes, limited by network policy (arXiv and Crossref)

## 1. Sources

No source was found in error. C-004, C-005 and C-006 stay unverified (record only, or not reached); no verdict or severity rests on them.

Valid: C-001, C-002, C-003, C-007 (4 sources). Quotations were matched against the downloaded arXiv texts (C-001 differs only by a page number inside the sentence). Records of C-001 to C-005 and C-007 match (`verify_citations.py`). C-007 (ref. 7, read in part and named in Phases 1 and 2) was missing from the citations table and was added.

## 2. Numbers

Recomputed from the PDF's vector paths (pdftocairo -svg), independently of the earlier extraction.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 05 table; C-02; I-1 | bounds 472 to 3158; above Γ_EFM in 11 of 12 | same; 11 of 12 | Bezier-sampled Fig. 8 curves, a0∫σdε, rate V ε_f/l_s; markers of Figs. 15, 17a,b | yes |
| C-02 (possible alternative) | — | rate V/l_s still gives 1649–1816 against 1320–1680 at 1 mm/s | same integral | does not rescue Fig. 15 |
| C-08 | factor about 0.6–1 | at most about 0.7–0.9 (1.05 at 3312) | Γ divided by lower bound | corrected |
| B-05 | rebonded keeps 0.39–0.53; used substrate 0.66–0.83 | 0.40–0.53; 0.67–0.85 | geometric means, Fig. 11 markers | yes |
| B-06 | maximum 1.8 kJ/m² | 1.78 | Fig. 11 markers | yes |
| C-01 | strain 0.86, 1.6, 2.2 %; 0.62–1.6 GPa | 0.86, 1.59, 2.24 %; 0.62, 1.14, 1.61 | h/(2R); E times strain | yes |
| C-01; I-2 | 134, 202, 403 J/m² | same | σ_Y h²/(4R), R = 3 mm | yes |
| D-09 | ratio 2.7, 2.5, 1.6 | 2.66, 2.5, 1.59 | 1.2 mm × ε_f / R_c | yes |
| D-10 | 2870; 1300 | 2868; 1315; curve prefactor 0.31 (fit to black path) | h(Eσ²)^⅓; times 0.31^⅔ | yes |
| D-01; I-3 | e 0.17–0.27 against 0.09–0.11 mm | 0.169–0.269 against 0.086–0.112 | Fig. 19 markers | yes; the Γ ranges differ, now stated |
| D-01 | α 84–92° against 112–120° | same, read from raster | Fig. 18 at 400 dpi | yes |
| D-07 | e 0.02–0.07 mm at 2000–2600 | about 0.02 (cyan up to 0.04) | Figs. 17f, 19 | corrected |
| D-08 | 88–95° at 2000–2800 | 85–95° | Fig. 17e | corrected |
| A-01, A-02, B-10, D-05 | 1960/550/290 kg/m³; 3.9; 0.15; 11 and 7.0 mm | same | as in blocks | yes |

## 3. Quotations

All 43 claim texts were compared with a `pdftotext -raw` extraction after removing spacing and repairing ligatures. All matched except C-04 (broken by a figure in the text stream) and E-04 (ligature), both checked by hand and correct. `build_claims.py` reports many as not found because of two-column layout and ligatures. D-10 contained an extraction artefact (an apostrophe for ≃ and lost brackets), fixed in the registry, block and `claims.json`. In D-04 a "≪" is absent from the PDF text, as the registry notes.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 | Cavities larger than spheres imply volume gain; tack-test cavities stay closed | partly | answered with evidence; Major kept (boundary only, not quantified) | — |
| B-04 | Kendall relation is standard; one backing throughout | yes | none | — |
| C-01 | A strong foil, tested in the thesis | yes: strains exceed aluminium yield even for strong alloys (recalled) | none | — |
| C-02 | Other rates or curves were used | yes; V/l_s tried and fails too | answered with evidence | — |
| C-08 | No factor near five is needed | partly | answered with evidence; block numbers corrected | — |
| D-01 | §6.2 says the indicators "seem to fall" on one curve | yes | none: the same section asserts the same shape for every parameter | — |
| D-02 | Only "after a first calibration" | yes | none | — |
| D-03 | Temperature enters through time–temperature superposition | yes | none: not tested in peel | — |
| D-04 | ε_f of 0.1–0.3 shows little stretch | no | verdict lowered to Partially Supported; severity Major to Minor | §6.3 and Fig. 17a: ε_f nearly vanishes at low Γ, so the picture of a mostly unstretched layer stands after a caveat on l_s |
| D-07 | Images show a fibrous region across the thickness | no | answered with evidence; Major kept (headline, completeness not observed) | — |
| D-09 | Only same magnitude and joint growth are claimed from data | no | severity Major to Minor; verdict kept | §6.5, sentence after Eq. 14, gives the weaker statement; §7 rests the large-adherence regime on ε_f and the EFM, not on Eq. 14 |
| D-10 | A scaling estimate only | no | severity Major to Minor; verdict kept | Eqs. 10–11 are written with ∼; §7 does not use Eq. 16 |
| E-01 | Foam tapes far exceed thin tapes | yes: confounded by thickness and chemistry | none | — |
| E-03 | A qualitative bridge is offered in §6 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated against l_s only | lowered as above | group_D, synthesis | D-04 | Contradicted to Partially Supported; Major to Minor |
| 2 | D-09, D-10 rated Major | Minor | group_D, synthesis | D-09, D-10 | severity only |
| 3 | I-4 grouped four findings, three now Minor | rewritten for D-07; others moved to section 4 | synthesis | D-04, D-07, D-09, D-10 | no |
| 4 | C-05 said the paper's relation could not be "not strictly satisfied" | it refers to the measured stress exponent; text and summary fixed | group_C | C-05 | no |
| 5 | C-08 factor range; D-07 and D-08 values | corrected | group_C, group_D | C-08, D-07, D-08 | no |
| 6 | D-10 quotation artefact | fixed | registry, group_D, claims.json | D-10 | no |
| 7 | I-3 compared unmatched Γ without saying so | ranges stated; α difference 20–30° | synthesis | D-01 | no |
| 8 | Ref. 7 missing from citations table | C-007 added | citations.json, synthesis | — | no |
| 9 | Replies from the paper not recorded | added | group_A, C, D, E, synthesis | A-08, C-08, D-07, D-09, D-10 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 and C-005 (the remark that elastic–plastic peel analyses are not cited); C-006 (nothing: A-07 is Cannot Evaluate and C-01 is judged from the paper's radii). The aluminium yield range and EDX probe depth are recalled.
