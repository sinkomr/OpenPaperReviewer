# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Vijayan Ambika et al., Phys. Rev. B 113, 014510 (2026) | full_text | error | misattributed (first author's surname shortened; flagged by the record lookup) | name corrected everywhere; statement unchanged |

Valid: C-001 to C-009 and C-011 (10 sources). Records were looked up with `verify_citations.py`. Each recorded quotation was matched mechanically in the arXiv copy. Sources behind Critical, Major and Contradicted findings (C-001 to C-005, C-007, C-009) were reopened, with the figures of C-001, C-002, C-004 and C-009 where a value rests on them. All were read as arXiv versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-2 fit table | intercepts for four point sets | same | least squares of T^(1/ν) on P, ν = 1, 2/3, 1/2 | yes |
| E-01, all drawn points within reading error | up to about 1.0 GPa | 0.64 to 1.03 (5th to 95th percentile over the three laws) | ±0.05 K uniform resampling | yes |
| B-04, molar volume | 53.6 cm³/mol | 53.63 | 4.16 × 6.13 × 13.97 Å³ × N_A / 4 | yes (cell constants recalled) |
| B-04, χ_SI and factor | 0.01; about 40 | 0.0094; 0.4 / 0.0094 = 43 | 4π × 0.04 / 53.6 | yes |
| B-04, step in Fig. 1d | about 0.4 of screening | 0.44 | pixel heights at 500 dpi: 177 / 404 | yes |
| C-05, S3 SC1 extrapolation (added here) | 0.35 to 0.55 K at 1.25 to 1.4 GPa | 0.35 to 0.53 | straight lines through arrows at 0.4, 0.7 and 1.1 GPa | yes |
| B-02 | up to 0.85 K between probes | 0.85 | 2.40 − 1.55 | yes |

Fig. 2a and Fig. 4a were re-read from crops of 900 dpi. Vasina et al. Fig. 1 confirms SC1 near 0.6 K (1.29 GPa) and 0.5 K (1.43 GPa). Wu et al. give 0.85 K at 1.42 GPa. Thomas et al. Fig. 3A puts the lower transition near 0.45 K at 1.18 GPa. Braithwaite et al. report a maximum of A near 1.3 GPa and no divergence. Kinjo et al. report a 0.5 K transition at 1.2 GPa with no χac anomaly. Knafo et al. (2025) suggest the k1 fluctuations may be a precursor of the 3D-AFM order.

## 3. Quotations

All 42 claim texts were matched against plain-text extraction with `build_claims.py`: 40 exact. B-07 (symbol χ) and C-04 (split across pages 2 and 3) were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the blocks after the changes; the synthesis table was updated to match. No remaining difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-09 (Critical) | The χ′ feature is opposite in sign to SC1, and SC1 lies elsewhere in flux-grown crystals [C-001] | partly | answered with evidence: no moment is probed, so magnetism stays unshown; confidence stays Medium | — |
| C-05 (Major) | SC1 is at 0.85 K at 1.42 GPa [C-001] or gone by 1.3 GPa [C-004], so the C/T feature is something else | no | reply and source spread added to C-05 and I-1; confidence High → Medium | — (the paper does not make this case) |
| E-01 (Critical) | The drawn points give 0.77 to 0.97 GPa, compatible with "≈1.0" and a flat SC2 maximum; the 1.1 GPa values are not resolved transitions (as C-03 finds) | no | verdict lowered Contradicted → Unsupported; severity kept | p. 3 and Fig. 4a: the drawn points do not exclude 1.0 GPa; the claim still is not established |
| G-01 (Critical) | It is worded "could", and p. 4 says the mechanism remains to be clarified | yes | none; both premises are unshown | — |
| B-04 (Major) | "Red arrows" covers 1.25 and 1.45 GPa, where there are peaks; magnetism could act through screening | no | verdict lowered Contradicted → Unsupported; confidence High → Medium | p. 2 and Fig. 1a: peaks exist at two pressures, so the data do not contradict the sentence; they do not show magnetism |
| B-05 (Major) | S2 is an independent crystal with the same kind of upturn | yes | none | — |
| C-03 (Major) | C/T stops falling below the SC1 peak | partly | answered: slight end upturn noted, not a resolved anomaly; confidence High → Medium; severity kept, since it is the only calorimetric point below 1.25 GPa | — |
| C-08 (Major) | The sentence says only "consistent with", and the conclusion rests on the paper's own data | no | verdict lowered Contradicted → Unsupported; severity lowered to Minor | p. 3: "both ac magnetic susceptibility and ac calorimetry consistently show" draws the conclusion from the paper's data; dropping Ref. 38 leaves it as it was |
| D-01 (Major) | A downward shift is what an antiferromagnet does | yes | none | — |
| D-02 (Major) | The fluctuation and 3D-AFM vectors do differ | yes | none | — |
| E-03 (Major) | A rises sixfold and peaks; "diverges" is loose wording | no | severity lowered to Minor; verdict kept | p. 4: signatures are placed "slightly above Pc2", and the Mott-type reading "may" apply and remains to be clarified; with "peaks near 1.3 GPa" the passage stands |
| E-04 (Major) | The paper itself places the signatures "slightly above Pc2" | no | severity lowered to Minor | p. 4: the offset is stated; the inference to an HMO critical point is judged in E-01 and G-01 |
| G-02 (Major) | The conclusion says "can provide" | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | SC1 was said to lie at the anomaly's temperatures, citing Wu et al., whose values are higher (0.85 to 1 K) | range of reported values given, including Thomas et al. Fig. 3A | group_C, synthesis, ref_34, ref_37, citations | C-05, C-09 | no (confidence of C-05) |
| 2 | E-01 judged Contradicted partly on 1.1 GPa values the review itself finds unresolved | Unsupported | group_E, synthesis | E-01 | yes |
| 3 | B-04 judged Contradicted | Unsupported | group_B, synthesis, methods | B-04 | yes |
| 4 | C-08 judged Contradicted and Major | Unsupported, Minor; WMO explanation worded as the source gives it | group_C, synthesis, ref_38 | C-08 | yes |
| 5 | Severity of two citation findings above their effect | Minor | group_E, synthesis, ref_35 | E-03, E-04 | no |
| 6 | "Only one anomaly besides SC2" overlooked the WMO peak | "below SC2" | group_C, synthesis | C-05 | no |
| 7 | First author of Ref. 45 shortened | Vijayan Ambika | citations, synthesis, checklist, ref_45 | F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review cites. Refs. 39, 43 and 50 of the paper were not opened and no verdict rests on them alone. Published versions were not opened; the supplement of Vasina et al. was not read.
