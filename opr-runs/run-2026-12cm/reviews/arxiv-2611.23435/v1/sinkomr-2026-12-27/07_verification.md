# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Tebbe et al. 2024 (ref. 37) | full_text | error | unsupported | redo C-03; status corrected |
| C-006 | Selig et al. 2019 (ref. 36) | full_text | error | unsupported | redo C-03; status corrected |
| C-009 | Wang et al. 2018 (ref. 46) | full_text (preprint) | could not confirm the statement | — | stays unverified; only C-05 (Cannot Evaluate, Minor) mentions it |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-010, C-011, C-012, C-013 (10 sources).

The record lookup matched all 13 records (four titles with markup compared by hand). The C-005 and C-006 error: the review said these works give a momentum-dependent exponential law and not z^-4. That exponential is the rate at a single exciton momentum. Selig et al. average it over thermal excitons and state a z^-4 law at larger spacing (e^-z at small spacing); Tebbe et al. describe their data with those thermal rates. Recorded quotations of C-001, C-002, C-005, C-006, C-007, C-011 and C-013 were matched in the downloaded text, C-004 by hand across a line-break artefact, and the C-012 abstract was opened again. C-003, C-008 and C-010 were not reopened; no Critical, Major or Contradicted finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02: 4 K area ratio of neutral peak | 0.65-0.85 (QE 15-35 %), near 0 from widths | 0.76-1.19; drawn fit components 0.8-1.0 | own trace and line-shape fits (Lorentzian and Gaussian; linear, constant, no background), dropping windows that truncate the red peak; components: height 61 against 146 px, width about 40 against 19 px | yes in conclusion (below 50±11); wording widened to "0 to 35 %", components added |
| E-02: 4 K peak-height ratio | 0.48 | 0.48 | 76/158 px | yes |
| B-02, B-07: Fig. 2b ratio | 0.16 | 0.161 | 56/348 px on the page image | yes |
| B-07: scaled z^-4 law at 20 nm | under 1 % quenching | 0.3 % | γF/γ = (1/0.16 - 1) (3/20)^4 = 0.0027 | yes |
| C-03 (first draft): z^-4 law at 3 nm | relative PL 2e-4 | 2.1e-4 | 1/(1 + (25/3)^4) | yes, but it compares two devices; moved to B-07 |
| C-02: refit | n = 3.7; SSE 0.012, 0.0055, 0.017 (n = 3, 4, 5) | 3.7; 0.012, 0.0052, 0.017 | grid fit over half distance and n | yes |
| C-03: finite-slab exponent (new) | 3.3-3.7 | 3.3-3.7 | local slope of z^-3 - (z+t)^-3, t = 5 and 10 nm, z = 12.5-30 nm | yes |
| D-02: QE/(1-QE) | 0.33, 0.45, 2.5, 5.3 | 0.33, 0.45, 2.45, 5.25 | from 25, 31, 71, 84 % | yes |
| F-02, F-04: implied thickness | about 50 and 17 nm | 52 and 17 nm | C = ne/ΔV; d = ε0 3.5/C | yes |
| C-06 | 66 fs | 65.8 fs | ħ/10 meV | yes |

Values read again from figures: Fig. 6e arrows and level order (confirmed), Fig. 6a-d dashed lines (+2.0, +0.2, +0.7, +0.8 V, confirmed), Fig. 3b first point (0.015 at 5.5 nm), Fig. 4a.

## 3. Quotations

All 42 claim texts were compared with the paper by `build_claims.py`: 41 exact. B-03 was not matched because a figure caption and page break interrupt the sentence; checked by hand, verbatim. Twelve page locations were off (mostly by one page) and were corrected.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks. The synthesis table was updated to the same values; the validator was then run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-09 (was Unsupported, Critical) | The schematic is only qualitative; what the data need is that the alignment differs between the two TMDs, and contact-only, opposite-sign doping shows that | partly | verdict Partially Supported; severity Major | Abstract and p. 10, with Figs 5c-f and 6a-d: charge transfer identified from contact-specific shifts survives without the type-II picture, so the headline stands in a narrower form. Fig. 6e itself was checked: the objection to the drawing holds |
| F-10 | "also supports", not "proves"; a single stray dopant would not give opposite signs | yes (F-10, Alternatives) | blocked-by removed, since it fails on its own; Major kept | — |
| F-03 (was Partially Supported, Major) | The claim gives a direction, not a size, and region b is below every other region | no | verdict Supported | p. 10, Fig. 6a-d: b (+0.2 V) lies below a (+2.0), c (+0.7) and d (+0.8), so the direction holds with any reference; size is judged under F-04 |
| C-03 (was Partially Supported, Major) | Refs 36 and 38 give z^-4; the FTBQS flake is thin compared with the spacers | no; the review had misread refs 36 and 37 | verdict Supported | p. 6 with ref. 36: z^-4 at larger spacing; a few-nm slab changes the exponent only to about 3.5, within the fit (Fig. 3b) |
| B-07 | The claim says "based on our measured distance dependence", and Fig. 2b is another device | yes, now with measured points (no extrapolation needed for the comparison) and the other-device reply stated | none: Major kept | — |
| B-03 | hBN excludes charge and Dexter transfer, and FRET is only "attributed" | yes (no rate or excitation spectrum; optical effects untested; one device) | none: Major kept; experts might call this a caveat | — |
| E-02 (Contradicted) | Fig. 4d may use other fits or spots; the SCO conclusion does not use the 4 K point | first part yes, second no | verdict kept; severity Minor | p. 8: the step is stated to be unrelated to the SCO transition, which is judged on 80-300 K (Figs 4c, 4d); every conclusion stands after correcting the 4 K value |
| E-03 | p. 8: thin flakes switch near the bulk temperature on cooling (ref. 35), and LS absorption is off resonance anyway | yes in part: sweep direction, thickness and spin state are not given | none: Major kept | — |
| D-02 (was Major) | "Good correlation" means rank order, which matches; p. 4 says only "qualitative agreement" | partly | severity Minor | p. 3-4 states the trend as qualitative agreement; FRET rests on the spacer data (Figs 2b, 3b), so no conclusion depends on this comparison |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refs 36 and 37 misdescribed as not giving z^-4 | C-03 redone; reference notes, citations, checklist row P-14 and synthesis rewritten | 03 group C, 04 ref_36-38, 05, 06, citations.json | C-03 | yes: Partially Supported/Major to Supported |
| 2 | F-09 severity failed the headline test | narrower statement given | 03 group F, 06 | F-09, F-10 | yes: Unsupported/Critical to Partially Supported/Major |
| 3 | F-03 judged on a size the claim does not state | verdict | 03 group F, 05, 06 | F-03 | yes: Partially Supported/Major to Supported |
| 4 | E-02 severity | Minor; numbers re-stated; moved to section 4 of the synthesis | 03 group E, 06 | E-02 | severity only |
| 5 | D-02 severity | Minor | 03 group D, 06 | D-02 | severity only |
| 6 | B-07 argument relied on a cross-device extrapolation placed under C-03 | measured points added under B-07 | 03 group B, 05, 06 | B-03, B-07 | no |
| 8 | Claim id E-02b is not in the required form (validator) | renamed E-08 everywhere | 02, 03 group E, 05, 06, claims.json | E-08 | no |
| 7 | Page locations | corrected | 02, 03, 06 | A-02, A-03, B-03, C-02, C-06, C-07, F-01 to F-05, F-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the old reading of C-005 or C-006, other than the notes that record the correction.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. 46), for the B-exciton lifetime below 2 ps mentioned under C-05 (Cannot Evaluate, Minor). Nothing Critical, Major or Contradicted rests on it.
