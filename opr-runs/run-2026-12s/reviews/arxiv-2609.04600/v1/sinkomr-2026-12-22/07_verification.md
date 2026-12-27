# Verification log

Done in a fresh context: yes
Web access: yes

Checker: a separate agent with the phase files, the review files and the paper; same model and effort as the review.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Ghosh et al., Nature 642, 327 (2025) | abstract | error | other (quotation not verbatim: began with "with") | quotation corrected; statement stands |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014, C-015 (14 sources).

- Record lookup on the 14 entries then present: 13 match; C-014 differs only in year (2022 online, 2023 volume). Not an error.
- C-015 (Pai et al., Phys. Rev. B 93, 144409) was cited in the C-01 block without a citations entry. Added, abstract read; the sentence was reworded to what the abstract says.
- Sources under Critical and Major findings (C-001, C-002, C-004, C-010, C-011, C-014) were compared with their text. In C-002, Table 1 confirms Δ = 48, 126 MA/cm2 and 290 μA at 1 ns for a 50 nm track, and 160 μΩ cm.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 branch Δ | 20, 53, 21, 58 | 20, 48, 21, 65 | points re-read from a 700 dpi crop of Fig. 3d; unweighted fit of Ic = a - b ln(τ/1 ns), Δ = a/b | yes within reading error; range restated as 20-65 |
| E-02 per cross | 25, 27 | 25, 27 | mean a / mean b | yes |
| E-02, added | - | 21, 48, 24, 46 | same, weighted by error bars | - |
| E-02, added | - | 41, 54, 43, 59 (means 47, 50) | from the drawn line ends at 10 μs and 1 ms | reproduces the paper's Δ and Ic0 |
| E-01 refit Ic0 | 6.3, 5.4 mA | 6.35, 5.36 mA (weighted 6.0, 5.0) | as above | yes |
| E-01 jc0 | 3.0e7, 2.5e7 | 2.96e7, 2.54e7 | 0.376 Ic0 / (2 μm × 4 nm) | yes |
| F-01 | 1.5 fJ; bilayer 0.8, 1.0 fJ | 1.52; 0.78, 1.03 fJ | (Ic/w0)^2 Lwτ / Σσd | yes |
| F-02 | 77 fJ, about 50; about 110 | 77 fJ (51); 160 fJ (107) | (290 μA)^2 × 914 Ω (or 1905 Ω) × 1 ns | yes |
| F-05 | cited 0.644 pJ and 100 pJ | same | against source texts | yes |
| B-01 | 2-5 % | 2.1-4.5 % | 0.08-0.17 Ω / 3.8 Ω; Fig. 1g re-read | yes |
| C-02 | factor 20 or more | 22-50 | 20-45 mT / 0.9 mT | yes |
| C-03 | 0.6 mT, "upper bound" | 0.6 mT | μ0 I / 2πr | value yes; "upper bound" not justified, reworded |
| B-04 | 0.9 mT; 0.005 mT | 0.94 mT; 0.0047 mT | ħξJ/(2eMs t); × 1/200 | yes |
| B-03 (random) | 1.41e7 A/cm2 | 1.41e7 | 0.376 × 3.0 mA / 8e-11 cm2 | yes |
| F-04 (random) | 5.7 | 5.69 | 7400/1300 | yes |
| E-03 (random) | 51 % | 51 % | 13.2/25.8 | yes |

## 3. Quotations

All 26 claim texts were matched by script against the paper's text: 18 exact, 1 as words only (B-03), 7 not found (B-02, C-01, C-02, D-01, E-01, F-05, F-06). The seven were compared by hand and are verbatim; symbols, superscripts and line breaks defeated the match. B-03's numbers agree with the text. Page locations checked for the Group B, C, D and F statements. E-01 and F-06 give "Abstract; Conclusion": the quoted wording is the abstract's, and the conclusion restates it in other words.

## 4. Consistency

Before corrections the registry, blocks and synthesis table agreed (no claims.json existed). claims.json was built by script from the registry and blocks after the changes below; the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | The Fig. 3d lines, fitted by Eq. (1), give 47±5 and 50±5 in two crosses. | no: the lines were not reconstructed | answered with evidence: lines do give these, but refits of the plotted points do not give the lines, and Δ moves widely with two points | - |
| F-01 (Critical) | It is stated as a "potential" for scaled devices, from Eqs. (1) and (2). | yes | none: the inputs (Ic0, scaling, τ = τ0) are unestablished | - |
| F-02 (Critical) | Ref. 55's own inputs give 50-110 times, so 40 is conservative. | yes | none: the numerator is a projection, the benchmark is measured | - |
| B-01 (Major) | Two reproducible states suffice for a logic demonstration. | yes (narrow form granted) | none | - |
| D-01 (Major) | The truth tables are as specified. | yes (narrow form granted) | none | - |
| E-01 (Major) | The drawn lines give 1.8-2.0e7 A/cm2. | partly | answered with evidence (E-02 block, I-1) | - |
| B-04 (Major) | The model is offered as phenomenological, and a fuller theory is declared out of scope. | no | severity lowered to Minor | p. 3, after Fig. 1i discussion ("A more rigid theory … beyond the scope of this work"): no headline or conclusion rests on the quantitative model |
| C-01 (Major) | Fig. 2b shows monotonic, opposite trends in mirrored crosses and none in the symmetric control. | no | verdict lowered from Unsupported to Partially Supported; severity stays Major | Fig. 2b (p. 3): the trends support a shift of a few tenths of a mT; precision and zero symmetric value remain unshown |
| C-02 (Major) | The paper notes Heff is below Hc and invokes Hc reduction under 4 mA pulses. | yes (C-04) | none | - |
| C-03 (Major) | The symmetric control excludes artefacts; refs. 37-46 establish the mechanism. | yes: the Oersted field of the bent path also reverses between crosses | none | - |
| C-04 (Major) | The wording is hedged ("most likely suggests"), and Hc falls for negative current. | yes: it rises for positive current and both polarities switch; nothing measured at 4 mA | none | - |
| F-05 (Major) | It is stated as potential and the order count matches 1-100 pJ. | yes (rests on F-01) | none | - |
| F-06 (Major) | It is an outlook sentence ("suggest a great potential"). | yes (narrow form granted) | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 did not say that the drawn lines reproduce the quoted Δ; refit range 20-60 | Added the reconstruction, weighted refits and sensitivity; range 20-65 | group_E, 05_methods, 06_synthesis | E-02, E-01 | no |
| 2 | C-01 verdict ignored the trend evidence in Fig. 2b | Unsupported to Partially Supported | group_C, 06_synthesis | C-01 | yes |
| 3 | B-04 rated Major despite the paper's stated scope | Major to Minor; moved to minor points | group_B, 06_synthesis | B-04 | no (severity) |
| 4 | C-03 Oersted estimate called an upper bound | Called an order-of-magnitude estimate | group_C, 06_synthesis | C-03 | no |
| 5 | Pai et al. cited without entry, described from recall | Added C-015; reworded | group_C, citations.json, 06_synthesis | C-01 | no |
| 6 | C-011 quotation not verbatim | Corrected | citations.json, ref_59, 06_synthesis | F-05 | no |
| 7 | Citation verification marked partial although every relied-on source was opened | Set to all; limits reworded | 06_synthesis, run.json | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Refs. 10, 26, 28, 52, 59 and Kajale et al. were read as abstracts only. The paper's mechanism references 37-46 were not read, and no finding rests on them.
