# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 13 DOI entries were looked up with `verify_citations.py`: 13 match. Quotations for C-002 to C-005 and C-009 were found in the downloaded arXiv texts. The abstracts behind C-001, C-006, C-007, C-008, C-012, C-013 and C-014 were re-read through OpenAlex.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Li et al., Nature, publisher record only | metadata | could not open | none | stays unverified; A-01 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-012, C-013, C-014 (12 sources). The review's wording of what C-002 says about small α was narrowed (section 6, no. 4); the source and its quotation are correct.

## 2. Numbers

The scaling refits (`col.py`, `col2.py`) and the TAFF and vortex-glass scripts were rerun. The Fig. 4d and Fig. 1a values were checked independently against the figure image and the vector paths.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-02: refit with ordered Tc(H), 1–7 T | 0.11–0.19 | 0.107–0.187 | rms ln Y, both thresholds, 2D and 3D | yes |
| I-1, B-04: modified form | 0.01–0.04 | 0.014–0.043 | same | yes |
| B-05: Δσ at T − Tc = 0 and −4 K | 2.7→2.2×10³; 2.1→1.3×10⁴ S/m | same | interpolation of Fig. 2b | yes |
| I-2, D-06: ln H fit, upper set | 1047 − 180 ln H, ≤2.3 %; power law 3.2 % | 1046.7 − 180.3 ln H, 2.3 %; 3.1 % | least squares on the seven values | yes |
| D-06: lower set | up to 6 % | 6.3 % (1–7 T), 16 % with 0.2 T | same | yes; range now stated |
| D-07: local α | 0.05; 0.66 | 0.053; 0.655 | ln(3050/2800)/ln 5; ln(1870/1500)/ln(7/5) | yes |
| D-01: 1 T Uapp | 1300 → 3100 → 1630 K | 1300 → 3103 → 1631 K | ±2 K windows | yes |
| D-02: extrapolated intercept | 17–75 ρn | 17–75 ρn | each line at Tc(H), ρn = 3.5×10⁻⁵ Ω·m | yes; its interpretation was wrong |
| I-3, D-10: vortex spacing | 49 nm, 18 nm | 48.7, 18.4 nm | 1.07 (Φ0/B)^½ | yes |
| D-10: ξ near 75 K | 3–6 nm | 2.9–5.3 nm | ξ0/(1 − 75/87.6)^½, ξ0 = 1.1–2.0 nm | yes |
| I-5, E-01: free s | 1.7 to 14 | 1.7 to 14.2 | linear fit over Tg–T* | yes |
| E-01: distance below the floor | 1–3 K | 1.0–3.8 K | lowest T with ρ > 2×10⁻⁹ minus Tg | no; corrected to 1–4 K |
| E-01: scatter | 0.3–1 K | 0.26–0.74 K | rms residual | no; corrected to 0.3–0.7 K |
| A-03: ρ(82 K) | 8×10⁻⁶ Ω·m, a quarter of ρn | 7×10⁻⁶ Ω·m, a fifth | vector curve of Fig. 1a | no; corrected, verdict unchanged |

## 3. Quotations

All 33 claim texts were matched against the paper's text by `build_claims.py`: 21 exact, 10 as words only, 2 not found (A-01, A-04). A-01 and A-04 were compared by eye with the text extraction and are verbatim; line breaks and symbols defeated the match. Neither is Critical or Major. No mislocated claim was found among the passages read.

## 4. Consistency

`claims.json` was built from the registry and blocks after the corrections. The synthesis table, sections 3, 4 and 9 and the summary were edited to match; `build_claims.py` reports no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The claim says "may", and p. 5 gives a mechanism (robust dz2 pairing, field-sensitive dx2−y2 coherence) | partly | answered: the mechanism yields no scaling prediction | — |
| C-03 | "Suggest" is hedged and follows from two findings | yes, blocked by C-02 and D-10 | none | — |
| D-08 | α_high stays below 0.5 at all fields, unlike α_low | partly | answered with evidence: a ln H barrier gives α ≈ 0.17–0.26 | — |
| D-10 | "May"; theory gives larger dx2−y2 cores, so overlap at low field is possible | partly | answered: no crossover is calculated; the length estimate now states the factor at 7 T | — |
| D-01 | The claim says "plateau-like", excepts 0.2 T and notes falling signal-to-noise | no | verdict kept, severity lowered Major → Minor | p. 6 and Fig. 4c: with 1 T added to the exception, the two ranges and the crossover stand at 2–7 T |
| D-02 | Fig. 4a lines follow the data over decades; a prefactor above ρn is expected from the usual TAFF expression | no | verdict Partially Supported → Supported, severity Major → none | Fig. 4a, Eqs. 8–10: digitized points agree with the lines to 0.03–0.11 rms in ln ρ (0.18 at 0.2 T) over ln ρ −18 to −13; prefactor form in C-002, Eq. 1 |
| D-06 | The lower set clearly departs from ln H | no | verdict Unsupported → Partially Supported; Major kept, since the upper-regime statement must be withdrawn and it bears on D-08 | Fig. 4d: the lower set deviates by up to 16 % |
| E-01 | The text already notes the noise and claims only a "roughly linear region" | yes | none: the paper goes on to use the values | — |
| E-02 | These are fitted values with a visible trend in the Fig. 5 inset | yes | none | — |
| E-04 | "Suggests" is hedged | yes | none: the 3D lower limit is not a 2D–3D boundary and s is unconstrained | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A large extrapolated TAFF intercept was counted against the model, though the standard prefactor 2ρcU/kBT predicts it; the closeness of the Arrhenius lines was not weighed | D-02 rewritten; issue on TAFF removed, later issues renumbered | group_D, synthesis, methods, citations.json | D-02 | yes: Supported |
| 2 | D-01 rated Major and "level only at 3–5 T" | Minor; level within about 20 % at 2–7 T; moved to minor points | group_D, synthesis | D-01 | severity only |
| 3 | D-06 Unsupported although the lower set departs from ln H | Partially Supported, confidence Medium | group_D, synthesis | D-06 | yes |
| 4 | Small α in C-002 described as assigned to collective pinning only | "collective, or mixed collective and plastic" | group_D, synthesis | D-08 | no |
| 5 | A-03, E-01 numbers (section 2) | corrected | group_A, group_E, synthesis | A-03, E-01 | no |
| 6 | D-10 summary and text overstated the length needed at high field | factors stated; summary reworded | group_D, synthesis | D-10 | no |
| 7 | The paper's hedge and qualitative mechanism were not stated for C-02 and D-10 | added | group_C, group_D, synthesis | C-02, D-10 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (published Nature text of Ref. [15]), for the 96 K title in A-01. Several other sources were read as abstracts or earlier arXiv versions, as their entries record.
