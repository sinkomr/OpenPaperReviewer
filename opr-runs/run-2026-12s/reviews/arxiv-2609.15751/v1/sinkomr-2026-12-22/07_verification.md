# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened. Valid: C-001 to C-008 (8 sources). Records matched by identifier (`verify_citations.py`); each recorded quotation was found in the source's text. For C-002 the passage behind A-02 was read in context. The arXiv title of C-004 differs from the published one, and C-006 and C-007 have published versions; both are noted in `citations.json`.

## 2. Numbers

Recomputed with independent code. Data values were taken from the marker coordinates in the vector figures of the arXiv source, not from a rendering.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Eq. (2), node position | h/J at any J up to Ω | 1/τ = J/h within 0.1% | simulate, fit Eq. (1) | yes, only for equal Rabi, exact resonance, square pulses; drive offsets or Rabi mismatch move it |
| C-03 | 8 to 11% low | 7 to 11% | 1/τnode ÷ J/h | corrected |
| C-05 | 14% at 0.425 MHz; no point above 0.79 MHz | 14.1%; 0.789 MHz; 31% there | same | yes |
| C-06 | τnode − h/J 0.32 to 0.59 µs, mean 0.44 | 0.33 to 0.61, mean 0.44, sd 0.10 | 12 points | yes (range updated) |
| I-1 (old), "constant offset of about 0.4 µs" | a time offset explains the curvature | arithmetic fit holds; a common delay is excluded: fitted Rabi phases −0.25 to 0.13 rad (≤0.04 µs); Eq. (2) with a free delay gives delay ≈ 0 and no better fit; Fig. 1b node is near h/J | refits | no: removed as an explanation |
| C-04, Topic 3 rms | 0.04 to 0.07 resonant; 0.02 to 0.03 two-tone; amplitude ratio 0.15 to 0.51 | 0.035 to 0.066; 0.021 to 0.025; ratio 0.24 to 0.68 (0.26 in Fig. 1b); Eq. (1) itself 0.026 to 0.057 | least squares | partly: table replaced |
| A-04 | resonant weights ratio above 0.65 | 0.82 to 0.93 | Fourier amplitudes of Eq. (2) | yes (tightened) |
| B-05 | 0.4% and 1.6% | 0.41%, 1.64% | sqrt(Ω² + δ²) | yes |
| G-01 | 1.8e-3 (π/2), 5.2e-3 (π) | 1.83e-3, 5.21e-3 | average gate fidelity | yes |
| G-02, Topic 5 | 9.5e-3, 5.1e-3, 4.5e-3, 5.8e-4 and table | same | same; also three pulse alignments, virtual Z, ΩQ1 from 0.2 to 5.5 MHz | yes |
| E-02 | contrast 0.11, ~0.5, 0.84, 0.99 | 0.11, 0.47, 0.84, 0.99 | Q2 peak-to-peak near h/J | yes |
| B-03, D-02 | 6.25 µs; 1.6 and 0.81 | same | ratios | yes |

## 3. Quotations

All 30 claim texts were matched mechanically: 23 exact, 4 as words only (C-03, C-05, E-01, F-03: symbols). A-01, C-02 and D-01 were not found and were checked by hand: all three are verbatim; the extraction splits them with line breaks, a footnote or a page break.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; synthesis Appendix A was updated to match. `validate_review.py` passes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The text says the drives were adjusted to resonance at each J | yes | none; kept Major, evidence restated (Fig. 1b added, unequal Rabi frequencies added as an alternative) | — |
| B-05 | Only large heating shifts are meant; exchange is shown by the J dependence | no | severity lowered Major to Minor | p. 2 and Fig. 2: the node moves with J, so attributing the beat to exchange does not rest on this sentence |
| C-04 | Eq. (1) follows the data and only τnode is used | partly | severity lowered Major to Minor | Fig. 2a fit curves and Fig. 2b: a freer fit moves the envelope minimum by at most 5%, so the trend and scaling stand |
| C-05 | "≳" means approaching Ω, and the departure does grow there | no | Contradicted to Partially Supported; Major to Minor | Fig. 2b: the departure increases with J up to 0.72 Ω; "deviates at increased coupling" stands. A departure below Ω does not contradict a statement about J near Ω |
| C-06 | The sentence only says "suggesting" | partly | severity lowered Major to Minor | p. 2 ("suggesting that"); neither the abstract nor the summary uses it, and proportionality is claimed only for weak coupling (p. 1) |
| F-04 | The claim is about "the main features" | no | Partially Supported to Supported | Abstract wording; Fig. 4a, 4b and p. 3 to 4: beat, split patterns and suppression follow from the model. The quantitative gap stays under A-04 |
| G-01 | "Much faster than h/J" is a limit statement | no | Partially Supported to Supported | p. 4 conclusions: error from Eq. (2) goes to zero as (J t)². The missing scale is kept as a caveat |
| G-02 | "Can be suppressed", where gate speed is limited; further two-qubit studies are called for (p. 4) | partly | none; kept Major, with the long-drive suppression now stated | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Departure described as mostly a constant time offset, with pulse edges as a candidate | Common delay excluded by the Rabi phase; wording removed | group_C, 05, 06 | C-06 | with row 4 |
| 2 | "Eq. (2) predicts h/J" stated without its assumptions | Assumptions and sensitivity stated | group_C, 06 | C-06 | no |
| 3 | Fit statistics from digitized renderings (noisy amplitude ratios and splittings) | Replaced by values from vector coordinates | 05, group_A, group_C | A-04, C-04 | no |
| 4 | Verdicts and severities (section 5) | As listed | 03_scrutiny, 06, claims.json | B-05, C-04, C-05, C-06, F-04, G-01 | yes |
| 5 | C-03 range 8 to 11% | 7 to 11% | group_C | C-03 | no |
| 6 | Square-pulse assumption not listed (paper uses raised-cosine pulses) | Added to limits and Topic 5 | 05, 06 | G-01, G-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review cites as evidence. The Supplemental Material [30] was not available (D-06). Paper references [13] and [16], mentioned only in reference triage, were not looked up successfully.
