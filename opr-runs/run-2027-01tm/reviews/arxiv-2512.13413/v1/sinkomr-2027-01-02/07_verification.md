# Verification log

Done in a fresh context: yes
Web access: yes

Record lookups were run (verify_citations.py). Source texts were read from the copies downloaded in Phase 4; no source was downloaded again.

## 1. Sources

`verify_citations.py`: 16 of 16 records match. Quotations were matched against the downloaded texts: C-001, C-002, C-004 to C-009, C-012 and C-013 match by text; C-010 was confirmed by eye (two-column layout). C-003, C-014 and C-016 are abstract-only; their abstracts were not fetched again.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Cui et al. 2015 | full_text (preprint) | could not open (published version); the preprint lacks the value | — | stays unverified; no verdict rests on it |
| C-015 | Blinowski et al. 1977 | metadata | could not open | — | stays unverified; D-04 does not rest on it |

Valid: C-001 to C-010, C-012 to C-014, C-016 (14 sources).

## 2. Numbers

Figures were re-rendered at 300 and 600 dpi (pp.7, 9, 16, 42, 43).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, ΔR/R0 at 32 T (0, +0.5, +1 V) | −0.98, −0.99, −0.90 | −0.98, −0.99, −0.90 | Fig. 2c end points minus offsets 0.64, 0.72, 0.80 | yes |
| A-01, Hall resistance there | ≈ −6.4 kΩ | −6.3 to −6.4 kΩ | Fig. 2b; h/4e² = 6.45 kΩ | yes |
| A-04, ΔR/R0 at 32 T, −4 V | +0.33 | +0.33 | Fig. 2c | yes |
| A-08, Hall density | 1.8e12 to 4.8e12 cm^-2 (synthesis); 1.7e12 to 5e12 (block) | 1.7e12 to 5e12 | B/(e·Rzx): 11.5 T/4.3 kΩ; 32 T/4.0 kΩ | synthesis corrected |
| B-03, y-z plane | \|E×B\|² constant | constant | E ∥ x, B in y-z | yes |
| C-03, geometric term | independent of h | independent of h | d = (λ⊥kx, 0, λzkz − h); (Δε)²gzz = λz²dx²/\|d\|²; summed over both bands the angular integral has no h, also with k² terms, for μ above the shifted node | yes; condition added |
| D-01/D-02, Fig. 5b formula at 32 T | −2.3 kΩ | −2.3 kΩ | 6900 − 9×32² | yes |
| D-03, fit terms at θ = 0 | F·B of order +50 to +100 Ω | ≈ +100 Ω | 2.7×8² = 173 Ω; observed fall ≈ 100 Ω | yes |
| D-05, Vtg offset | −5.3 V | −5.3 V | ((1+V0)/(V0−2)) = 5^0.4 | yes |
| D-05, density ratio −2 to +1 V | 1.5 times, giving 2.8 | 1.6-1.7 times, giving 3-4 (n^-3: 4-5) | Fig. 2b at 12 and 20 T | no; argument weakened |
| D-06, Lφ at 54 K | 40-70 nm | 40-68 nm | 500 × √(0.35 to 1 / 54) | yes; extrapolation from another gate voltage now stated |
| E-01, interaction estimate at 20 T | ≈ 4 kΩ against 3.7 kΩ | 4.1 kΩ against 3.65 kΩ | μ = 0.052 m²/Vs; τ = 3.3e-14 s; ln(ħ/kTτ) = 6.46; δσ = 8.0e-5 S; (B/ne)² δσ | yes |
| E-01, L/W range | 30% to 100% | 33% to 105% | same, sheet resistance 13.8 and 3.45 kΩ | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 32 exact; A-01, B-05 and C-01 match when symbols and numbers are ignored and were read by eye. One location was wrong (E-05 is on p.3, not p.2).

## 4. Consistency

`claims.json` was built from the registry and blocks. The only disagreement found between block and synthesis was the Hall-density range for A-08. Group counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The second device falls 88% without visible quantization | partly | answered: Fig. S3b has no Hall data; severity kept | — |
| A-02 | The record is claimed among 2D systems, so colossal MR does not count | no | CMR argument removed; verdict and severity kept on the missing comparison | p.4 "prior 2D systems" |
| A-04 | Fig. 5e curvature falls steadily with Vtg | yes, A-04 | none | — |
| A-09 | Analysis is limited to the window where NMR dominates; the turnover is stated | no | verdict lowered to Partially Supported, severity to Minor | pp.6-7 (turnover; "Our analysis focuses on the magnetic field range"); p.15 "non-oscillatory part". The low-density background is quadratic there, and later conclusions use only that |
| B-03 | The law is anisotropic, \|γ∘(E×B)\|², with γz ≠ γ⊥ | yes, B-03 | none; wording sharpened | — |
| B-06 | The geometric and thermal terms compete | yes | none | — |
| C-01 | A thin film is polar and allows a field along x | yes | none | — |
| C-02 | Symmetry allows the term; its size is fitted | yes | none | — |
| C-03 | gij is held at B = 0 as a small-field approximation | yes: the cancellation is at the same order in B | none | — |
| C-04 | The text says only that suppression is expected | no | severity lowered to Minor | p.14 "is expected to be suppressed"; no other conclusion rests on the scaling |
| D-01 | The fit covers the NMR, not the quantum-limit upturn | no | verdict lowered to Partially Supported, severity to Minor | p.6 (resistance turns positive), p.15 "non-oscillatory part"; the quadratic follows the data below about 18 T |
| D-02 | The curves in Fig. 5c-f follow the points; Fig. 5b was never meant past the turnover | partly | verdict changed to Unsupported; Critical kept, since free-amplitude curves leave no narrower agreement with this model | — |
| D-03 | F is small or instrumental | partly | answered: data symmetric in ±B (Figs. 3a, S2) | — |
| D-04 | The ratio agrees with magneto-optics and DFT | yes | none | — |
| D-05 | The curve follows the points | partly | argument corrected; verdict kept on the metric average and undefined V | — |
| D-06 | Lφ is shorter at Vbg = 18 V than the quoted 500 nm | no | caveat added; confidence lowered to Medium | — |
| E-01 | Interaction corrections are neither WL nor semiclassics; a ln T term would survive to 54 K | no | answered in the block; Critical kept | — |
| E-02 | The data are new even if the mechanism is open | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 called Contradicted although the paper limits the NMR to below the turnover | Unsupported | group_D, synthesis | D-02 | yes |
| 2 | D-01 and A-09 ignored the paper's own field window | Partially Supported, Minor | group_A, group_D, synthesis, methods | A-09, D-01 | yes |
| 3 | E-04 called Contradicted by a source on another material | Unsupported, as E-05 | group_E, synthesis, ref_11 | E-04 | yes |
| 4 | C-04 rated Major; text said the scaling raised resistance from low field | Minor; text rewritten | group_C, synthesis | C-04 | no (severity) |
| 5 | A-02 used bulk colossal MR as a counterexample to a 2D record | removed | group_A, synthesis | A-02 | no |
| 6 | Two Hall-density ranges | 1.7e12 to 5e12 cm^-2 | group_A, synthesis | A-08 | no |
| 7 | D-05 density ratio understated, overstating the mismatch | corrected | group_D | D-05 | no |
| 8 | D-06 treated an extrapolated Lφ as measured at the fitted gate | caveat added | group_D, synthesis | D-06 | no (confidence) |
| 9 | A-01 did not mention the second device | added | group_A | A-01 | no |
| 10 | D-03 did not use the ±B symmetry of the data | added | group_D | D-03 | no |
| 11 | E-01 did not meet the 54 K and "neither WL nor semiclassics" replies | added | group_E | E-01 | no |
| 12 | C-03 omitted the condition on μ | added | group_C, synthesis | C-03 | no |
| 13 | E-05 page wrong | p.3 | registry, group_E, ref_9 | E-05 | no |

Final sweep: no source was marked as an error, so none remains in use for that reason.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the MoS2 comparison value from ref. [8], reported as not found in the preprint); C-015 (the λz/λ⊥ ≈ 1.6 value from ref. [40], reported as unchecked). No verdict rests on either.
