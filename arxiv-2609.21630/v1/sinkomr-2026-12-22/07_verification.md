# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, not the reasoning behind the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Stern et al. 2022 | full_text | error | other (quotation not verbatim) | quotation replaced; statement unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). The quotations of C-002 to C-006 and C-008 were matched in the downloaded full texts; those of C-001 and C-007 against OpenAlex abstracts. verify_citations.py: 4 records matched; 4 arXiv records differed only in year (published year or no year in the reference text; years now written out); the C-001 lookup returned HTTP 429 and the record was then confirmed through Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, D-03: constant-model RMS | 2.20 mT | 2.21 mT | 24 points re-digitized from Fig. 4c, mean 8.41 | yes |
| D-02, D-03: model C / free floor | 1.67 / 0.97 mT, floor 5.3 | 1.66 / 0.98 mT, floor 5.3 | least squares on the same points | yes |
| D-02: model C max / min | 12.3 / 2.15 mT | 12.27 / 2.20 mT | refit curve | yes |
| D-03: mean + cos 2θ | 1.12 mT | 1.13 mT | linear least squares | yes |
| D-05: free-fit angle | 77° | 76.5° to 77.4° | same fits | yes |
| D-02, D-04: data range | minima 4.3-4.5, maximum 11.4 mT | 4.25-4.5, 11.44 | digitized points | yes |
| B-04: map extents | 6.5 × 5.3, 9.0 × 6.7 µm | same | axis labels of Fig. 3c, 3d | yes |
| B-04: effect of ±8 MHz in E0 | below 0.1 mT | 0.06 mT | (√(320²−61²) − √(320²−69²))/28 | yes |
| C-07: Fig. 4a upper / lower | 9.6 / 10.1 mT | 9.75 / 10.37 mT | colour-bar matching of pixel blocks | yes (within 0.3) |
| C-07: Fig. 4b upper / lower | same ordering | +9.7 / −9.85 mT | colour-bar matching | yes |
| C-07: Fig. 3d upper / lower | 300 / 320 MHz | 303 / 330 MHz | colour-bar matching | yes (lower 10 MHz higher) |
| C-07: maps are the values before correction | 10.4 / 11.2 | 10.6 / 11.6 raw; maps 9.7 / 10.4 | √(E²−61²)/28 | no: maps lie about 0.9 mT below raw (correction 1) |
| C-05: peak | 11.2 mT, "reproducible" | 11.2-11.6 raw; ≤10.4 in Fig. 4a | as above | partly (correction 2) |
| B-03: bound | 1.7 mT (summary 1.5) | 1.68 mT | √(77²−61²)/28 | summary corrected |
| D-06, A-03: forward model | 11 mT near 300 nm; 26 mT at 50 nm | same | reran fwd.py (code inspected, not rewritten) | yes |
| C-02: Hamiltonian | ±0.3 mT; up to 1.4 and 3.0 mT | same | reran hamil.py (code inspected, not rewritten) | yes |
| A-02 | 9.1 mT | 9.08 mT | √(262²−63²)/28 | yes |
| A-06 | 190 µT/√Hz | 191 | formula in the block | yes |
| C-04 | 66 MHz; 11 MHz | 66.0; 11.3 | quadrature; 280²/(2×3480) | yes |
| D-01 | 0.48 T | 0.477 T | 2π/(0.025 × 5.27) × 10 mT | yes |

## 3. Quotations

All 31 claim texts match the paper's text exactly (build_claims.py). The quotations in the blocks of C-06, A-04 and D-04 were compared by hand and are verbatim. Other short quotations were not checked one by one.

## 4. Consistency

No difference between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt after them. The B-03 summary disagreed with its block (1.5 against 1.7 mT) and was corrected. The registry listed ref. [24] as cited for E-01, although the review states the text never cites it; the line was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Registration errors barely move the peaks | partly | answered with evidence; Major kept (headline claim holds only in narrower form; bias correction also open, C-04, C-07) | — |
| C-06 | The paper says the sign comes from the model | the block said so but rated Major | severity lowered to Minor | p. 11 ("the inversion procedure does not directly determine the polarity") and Fig. 4b caption ("Model-assisted"); abstract and conclusion claim no measured polarity, so they stand |
| D-02 | RMS 1.67 mT on 11 mT peaks is good, and both maxima are reproduced | yes (narrower statement kept) | none; added the E0 and c terms of Eq. 9 | — |
| D-03 | The sentence only compares three RMS values, and they are as stated | no | verdict raised to Supported, severity removed | p. 13 and Fig. 4c: 1.67 against 3.28 and 6.46 mT; the weak alternatives limit D-02 and D-08, which keep their ratings |
| D-04 | Only "internal consistency" is claimed | no | verdict lowered in strength of finding, Unsupported to Partially Supported; Major kept because D-08 uses the agreement as validation | p. 13 ("demonstrating the internal consistency"): the fit amplitude is consistent with the data, which is all that wording needs |
| D-08 | The pixel inversion is a closed-form relation and the peak reproduces from the splitting | yes (C-05 Supported; narrower statement kept) | none; summary grammar fixed | — |
| E-01 | The conversion rests on a known gyromagnetic ratio | no | answered with evidence | — |
| C-07 (Contradicted) | The extreme cell is hidden under the dashed circle, or the data were filtered | partly | answered: each cell is wider than the line; filtering remains possible; verdict and Medium confidence kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 said the plotted maps look like the values before the bias correction; they lie about 0.9 mT below the raw Fig. 3d values | rewritten: maps resemble 0.9 mT subtracted from the magnitude at both edges; quoted pair resembles a signed correction | group_C, synthesis, methods | C-07 | no |
| 2 | C-05 and the synthesis presented 11.2 mT as reproduced from the splitting without saying that this is before bias subtraction and that Fig. 4a shows at most about 10.4 mT | stated in the block and synthesis | group_C, synthesis | C-05 | no |
| 3 | D-04 said the fit used the very map with the 11.2 mT maximum; the profile exceeds what that map shows | reworded | group_D, synthesis | D-04 | yes, Unsupported to Partially Supported |
| 4 | D-03 judged a numerically correct sentence by what it does not show | verdict Supported | group_D, synthesis | D-03 | yes, Partially Supported (Major) to Supported |
| 5 | C-06 rated Major for a limitation the paper states | Minor; moved to the minor points | group_C, synthesis | C-06 | severity only |
| 6 | B-03 summary 1.5 mT | 1.7 mT | group_B | B-03 | no |
| 7 | C-009 quotation not verbatim | replaced | citations.json | A-05 | no |
| 8 | Citation verification said partial although every entry is confirmed or corrected | all | synthesis, run.json | — | no |
| 9 | Registry listed [24] as cited for E-01 | removed | registry | E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Refs. [10], [11], [26] and the background references of the paper were checked as records only; no finding rests on their content.
