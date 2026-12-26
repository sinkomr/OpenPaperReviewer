# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-014 (14 sources). `citations.json` holds them.

- Records: looked up for all 14. C-002, C-005, C-007 and C-014 were flagged only because the arXiv year differs from the journal year; each journal DOI record was found with the year given.
- Quotations: matched in the downloaded text for the full-text sources (C-006 by a line search), and in the OpenAlex abstract for C-010, C-011 and C-012.
- Publisher full texts of C-010, C-011 and C-012 were not reached; they are cited only for what their abstracts say. C-011 does not give the details of C-04, which stays Cannot Evaluate.
- Ref. [22] of the paper, cited with [35] for C-05, was not read; no statement of the review rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, Fig. 3b slope and E² value | 2.1; 1.02 against 0.68 | 2.1 (0.16-0.44); 1.02, 0.684 | vector coordinates; 0.512×(0.625/0.443)² | yes |
| E-02, square roots of Fig. 3a peak heights | 0.117, 0.210, 0.512, 0.596, 0.601, 0.543 | same | heights 0.068, 0.219, 1.303, 1.763, 1.793, 1.461; 0.512×√(h/1.303) | yes |
| E-02, peak height × γ | 0.126 … 0.743 (data peaks) | 0.125, 0.220, 0.512, 0.685, 0.743, 0.732 (fit curves) | fit heights 0.071, 0.234, 1.367, 1.876, 1.892, 1.491 × γ of Fig. 3c | yes, and closer |
| E-04, threshold | 0.91; 1.29 MV/cm | same | 0.1 V/(2×5.5 Å); 0.1 V/(2×3.89 Å) | yes |
| E-04, internal field | at most about half | 0.39-0.48 of incident peak | Fig. 1c waveform filtered by 2/(1+n(ω)), Table I of C-003, ε∞ = 1.5-9, substrate ignored | yes |
| A-02, fluence | about 450 µJ/cm² at 1 MV/cm | 447 | ε0·c·∫E²dt = 614 µJ/cm² for the 1.17 MV/cm trace; /1.17² | yes |
| B-04, pump weight at 0.52 THz | about 6% | 5.9% | spectral amplitude 0.62 against 10.5 near 3.3 THz | yes |
| B-06, offset beyond 6 ps | 0.09 mrad | 0.093 (pre-pulse 0.031) | mean of Fig. 1d points, t ≥ 6 ps | yes |
| F-01, phonon frequencies | 3.09, 3.45, 4.14 THz | same | 103, 115, 138 cm⁻¹ / 33.36 | yes |
| C-05, absorption (new) | — | THz 1−R = 0.56-0.60 (pump-weighted), 0.18-0.20 in 10 µm, one pass; 9 µm 0.71-0.85 | Drude-Lorentz ε(ω) from Table I of C-003, ε∞ = 6-12, weighted by the Fig. 1c power spectrum, 0.3-6 THz; 9 µm with phonon terms only, depth 1217 nm from C-001 | contradicts the earlier verdict |

The exponent refit of D-02 was not repeated; no Major finding rests on its value.

## 3. Quotations

All 31 claim texts were matched against the paper's text: 26 exact; B-02, C-06, F-02 and F-05 differ only in the spacing of symbols; C-04 is split by a page break and figure, and was checked by hand (verbatim).

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | Phonons absorb some THz light, but less than is absorbed from the infrared pumps | no | verdict raised to Supported, severity removed | Fig. 1c,e spectrum with C-003 and C-001: estimated absorption stays lower (section 2), so the sentence holds as written |
| C-06 | A several-fold larger oscillation at lower incident and lower absorbed fluence | partly | verdict raised to Supported, severity removed | Results pp. 2-3 and Fig. 1c,d: the margin is large; sample differences are a caveat, as already judged for C-01 |
| E-02 | "Intensity" means the integrated intensity of the peak | partly | verdict to Partially Supported, severity Major to Minor, confidence Medium | Figs. 3a (fits) and 3c: peak area reproduces Fig. 3b within 9%; the low-field law and the break appear under either measure, so no conclusion depends on the wording |
| E-01 | Broadening lowers peak heights; the true amplitude keeps rising | yes now | none (linewidth-corrected amplitude also breaks above 0.44 MV/cm) | — |
| E-04 | The paper claims only qualitative agreement | yes | none: the internal field is 3-4 times below threshold | — |
| E-05 | The wording is "can deplete" and "one possible contribution" | yes | none: the paragraph also says the results "clearly indicate its importance" | — |
| D-03 | Ref. [24] uses the same 2β form; "reasonably consistent" is hedged | partly | none: neither source of the form states why frequency ∝ M² here | — |
| F-01 | Quadratic law, four-fold symmetry and weak pump weight at 0.52 THz are the ISRS signatures | yes | none: a phonon-mediated second-order drive shares them | — |
| F-02 | The Discussion offers a microscopic argument from [43] and says "can enable" | yes | none: the Abstract says "enhanced", which nothing measures or calculates | — |
| F-04 | Sub-gap photons; little long-lived signal beyond 6 ps | partly | wording updated; severity kept: carriers are not measured and the paper invokes them at high field | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 was judged Contradicted from the phonon overlap alone, without comparing absorption at the two pump energies | Supported, no severity; estimate added | group_C, synthesis, ref_35, ref_proepper, citations.json | C-05, F-04 | C-05: Contradicted/Major to Supported |
| 2 | C-06 leaned on the absorption objection | Supported, no severity | group_C, synthesis | C-06 | Partially Supported/Major to Supported |
| 3 | E-02 did not allow for integrated intensity | Partially Supported, Minor, Medium; figure redrawn with the peak-area series | group_E, synthesis, 05_methods, figure | E-02 | Contradicted/Major to Partially Supported/Minor |
| 4 | Problems I-1 and I-3 rested on items 1-3 | I-1 now rests on E-01, I-3 on F-04; summary lines, headline table and references note updated | synthesis | E-01, F-04 | no |
| 5 | Citation verification line said partial although every source in the table was opened and confirmed | all (C-04 remains Cannot Evaluate) | synthesis, run.json | C-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Three sources (C-010, C-011, C-012) were read as abstracts only.
