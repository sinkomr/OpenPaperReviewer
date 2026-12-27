# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (Crossref, OpenAlex, Europe PMC)

## 1. Sources

Record lookup: all 33 original and added entries with a DOI match their records (one lookup was rate-limited and matched on retry). Full texts of C-001, C-002, C-003, C-012, C-013 and C-015 and abstracts of the others were fetched again in this phase.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Garcia et al. 2025, [41] | full_text | error | unsupported | G-01 said it reports cation effects; it used 1.0 M KCl only. Sentence rewritten; other uses hold |
| C-015 | Pohlitz and Müller 2022, [42] | full_text | error | unsupported | Same G-01 sentence; it used NaCl only. Rewritten |
| C-005 | Wu et al. 2018, [35] | abstract | error | other | The review said it gives nothing for K+; the abstract reports lower compatibility for K+ than NH4+. A-02 redone |
| C-013 | Lazanas and Prodromidis 2023 | full_text | error | unsupported | No statement that Warburg conventions differ between codes was found. F-04 and F-08 reworded; other uses hold |
| C-014 | record for [73] | metadata | could not open | — | unverified |
| C-023 | record for [21] | metadata | could not open | — | unverified |
| C-025 | record for [28] | metadata | could not open | — | unverified |
| C-027 | record for [33] | metadata | could not open | — | unverified |
| C-031 | Hurlbutt et al., [32]/[60] | metadata | could not open | — | unverified; E-04 wording "does not support it by record" corrected to "could not be read" |
| C-033 | record for [4] | metadata | could not open | — | unverified |
| C-034 | Itaya et al., [3] (added) | metadata | could not open | — | unverified; F-02 recalls it and says so. Its record title also differs from the title in the reference list |

Valid: C-002, C-003, C-004, C-006 to C-012, C-016, C-019 to C-022, C-024, C-026, C-028, C-029, C-030, C-032, C-035 (22 sources). C-030 was raised from metadata to abstract. C-034 and C-035 (erratum to [83], named in Phase 1) had no entry and were added. Paper references that the review only names as not read ([33], [43], [58], [66], [67], [71], [81] to [83]) are not used as support.

The titles reported as not found for [20], [25], [28], [31], [33], [34], [38], [39] were searched again (Crossref and OpenAlex) with no exact match; the title given at [57] resolves only to [18].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-04 | CPE impedance at 0.1 Hz 0.97, 9.3, 2.6 kohm | same | 1/(Q(2π·0.1)^n) | yes |
| F-04 | NiHCF at most 3.5 kohm (6 to 7 per area) | 3.48; 6.9 | four circuit/unit readings | yes |
| F-04 | no reading reproduces CoHCF -Z'' 5.8 kohm | a per-area reading gives 6.4 but Z' 10.6 | same | reworded to the (Z', -Z'') pair; FeHCF is close under one reading, now stated |
| F-08 | Warburg about 2 mohm; 1 to 3 kohm as admittance | 0.9 to 1.8 mohm; 1.3 to 2.5 kohm | √2σ/√ω; 1/(Y√ω) | yes |
| F-03, F-06 | about 15-fold; 68-fold | 15.5; 68 | (10.2 k)/(657); 8900/130 | yes |
| E-06, E-07 | slopes 0.79, 0.72; 0.56 | same; Fig. 7 points give 0.71 | least squares on log-log | yes |
| E-08 | 0.87 anodic, above 1 cathodic | 0.86; 1.85 | Fig. 6c peaks re-read | yes |
| E-11, I-5 | peak currents differ 24-fold and 90-fold | 40 and 130 (cathodic) | 4.8/0.118; 4.8/0.037. "24" divided an FeHCF anodic by a CoHCF cathodic current | **no, corrected** |
| E-02 | iR shift about 0.13 V | 0.132 V | (2.35 + 5.0 mA) × 18 ohm | yes |
| A-06 | at most about 1.6 µm; 200 nm needs about 6 mC | 1.61 µm; 6.2 mC | Faraday's law, stated assumptions | yes |
| C-02 | 92 cm-1 inside 135 cm-1 half width; envelope about 131 | 91; about 133 | Fig. 2f re-read | yes |
| C-03 | NaCl NiHCF band about 43 cm-1 | about 40 | Fig. 2f re-read | yes |
| D-12 | C/metal 7.0, 3.3, 12.6 (NH4Cl) | 7.0, 3.2, 12.6 | 37.14/11.74 = 3.16 | **no, corrected** |
| D-07 | CoHCF varies "least among the Co and Ni films and less than Fe" | over K, Na, NH4: Ni 0.78, Co 0.70, Fe 0.59 µm | Table 3 ranges | **no, corrected**; verdict holds (Ni varies more) |
| B-02 | third labelled peak absent from four patterns | five | Fig. 1 | **no, corrected** |
| B-07 | a = 10.00, 10.25, 10.03 Å | same | Bragg, Co Kα | yes |
| B-04, B-08, B-09 | widths, e.g. KCl FeHCF 0.36/0.34, NaCl NiHCF 0.36/0.32 | KCl FeHCF 0.27/0.28; NaCl NiHCF 0.26/not measurable | pixel measurement between trace centres at half height; earlier values include line thickness, and NaCl NiHCF (222) is a weak bump on a broad foot | **no, corrected** |
| F-09 | guide drawn at "about 74 degrees on the plotted scales" | slope 3.5 (74 degrees on equal axes; about 42 degrees as drawn) | Fig. 8b | wording **corrected** |

## 3. Quotations

All 72 claim texts were matched against the paper's text: 71 exact, A-02 as words only (the subscript of NH4+ falls on another line; checked by hand and verbatim with an ellipsis), none missing. Source quotations in `citations.json` were matched against the fetched abstracts and full texts.

## 4. Consistency

`claims.json` did not exist before this phase; it was built from the registry and the blocks. No difference was seen between the earlier Appendix A table and the blocks. After the corrections the table's verdict, severity and confidence columns were regenerated from `claims.json`, and the group summaries' counts updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-02 | Table 4 metal ratios differ with the salt | partly | answered in block: single values, and the paper says EDS cannot quantify vacancies | — |
| G-06 | n and FWHM2 move together (Tables 2, 6) | yes | none | — |
| G-07 | XRD, Raman and EDS all change with the salt | yes | none | — |
| G-08 | Fig. 5 shows the larger lattice does not give the larger current | partly | answered in block: currents not normalized | — |
| G-09 | n below 1 implies a spread of time constants | yes | none | — |
| G-10 | the three KCl films have nearly equal lattices | partly | answered in block: lattice constants fall in the order of impedance | — |
| G-13 | the three films were tested under identical conditions | yes | none | — |
| A-01 | it is background framing | no | severity Major to Minor | Sec. 1 poses an open question; the results in Sec. 3.5, 3.6 and 4 rest on the paper's own data |
| A-06 | thicknesses were "intentionally employed" | partly | answered in block; confidence High to Medium | — |
| B-01 | weak reflections come from texture (Sec. 3.1) | yes | none | — |
| B-03 | the claim concerns PBA phases only; (*) is surface oxide | yes | none | — |
| B-04 | KCl peaks are visibly sharp and well defined | no | verdict Contradicted to Partially Supported | Fig. 1a and 1d: sharp peaks, sharper than LiCl; the narrower claim stands, the ranking over NaCl and NH4Cl does not |
| B-06 | Fe and Co do expand (Table 1) | yes | none | — |
| B-07 | the main component expands as tabulated | no | severity Major to Minor | Fig. 1b and Table 1: stronger (111) and (222) give 10.22 to 10.25 Å, and CoHCF still expands most |
| B-08 | the doublet makes the pattern broad | partly | answered in block; confidence High to Medium | — |
| B-09, B-12, C-01, C-02, C-03 | the qualitative trend survives | yes | none | — |
| D-03 | oxygen is higher in NaCl films | yes | none | — |
| D-12 | metal ratios are near one | no | verdict Contradicted to Partially Supported, severity Major to Minor | Table 4, NH4Cl rows: Co/Fe 1.07, Ni/Fe 1.09; the rest of Sec. 3.3 and Sec. 4 does not rest on the stoichiometry |
| E-01 | window chosen to avoid Au oxidation (Sec. 2.3) | yes, no blank is shown | none | — |
| E-02, E-03 | iR correction would restore the ranking | yes, stated in E-02 | none | — |
| E-04 | currents are small, so polarization is intrinsic | yes | none | — |
| E-05 | KCl films gave the largest signals | yes | none | — |
| E-06, E-08 | Fig. 7 used other currents | partly | answered in E-08: Sec. 2.3 says no baseline correction | — |
| E-10, E-11 | films identical (Sec. 3.4.1, 3.5) | yes | none | — |
| F-04, F-06, F-07, F-08 | the circuit or units differ from those assumed | yes; drawn fit lines also miss the data | none | — |
| G-01, G-03, G-04, G-05 | narrower forms hold | yes, stated | none | — |
| G-11 | offered as qualitative, not quantified | no | severity Major to Minor | Sec. 3.7 states that the contributions were not quantified; Sec. 4 does not restate the balance |
| G-12 | KCl was chosen as most coherent (Sec. 3.4) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Earlier papers said to report cation effects | Each used one salt | group_G, citations | G-01 | no |
| 2 | [35] said to give nothing for K+ | Its K+ comparison added | group_A, ref_35, synthesis | A-02 | Contradicted to Partially Supported |
| 3 | Warburg convention attributed to C-013 | Marked as reviewer's knowledge | group_F | F-04, F-08 | no |
| 4 | Current ratios 24 and 90 | 40 and 130 | group_E, synthesis | E-11 | no |
| 5 | XRD widths included line thickness; NaCl NiHCF "narrower" | Re-measured | group_B, group_G, synthesis | B-04, B-08, B-09, G-04 | B-04 to Partially Supported; B-08 confidence Medium |
| 6 | C/metal 3.3; metal ratios ignored | 3.2; ratios added | group_D, synthesis | D-12 | to Partially Supported, Minor |
| 7 | D-07 thickness comparison misstated | Ranges given | group_D | D-07 | no |
| 8 | Count of patterns lacking a peak | Five | group_B | B-02 | no |
| 9 | 45 degree guide angle misdescribed | Slope 3.5 | group_F, methods, synthesis | F-09 | no |
| 10 | "Local phase angle" was a local slope | Reworded, Fe value 67 | group_F | F-07 | no |
| 11 | CoHCF and FeHCF reconstruction overstated or omitted | Reworded | group_F | F-04 | no |
| 12 | E-06 missed that "highest" fails | Added | group_E | E-06 | no |
| 13 | (*) peak called unassigned although the caption attributes it to oxide | Reworded | group_B, methods, synthesis | B-03, B-06 | no |
| 14 | Severity re-ratings from the defence pass | See section 5 | blocks, synthesis | A-01, B-07, D-12, G-11 | severity |
| 15 | [19] said not to discuss its use in general | Limited to the Raman use in Sec. 3.2 | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([73] not readable, E-02), C-023, C-025, C-027, C-033 (what stands at the cited location of [21], [28], [33], [4], Phase 1 and synthesis section 6), C-031 ([60] not readable, E-04), C-033 and C-034 (recall of [3, 4] in F-02). No Critical finding and no Contradicted verdict rests on any of them.
