# Verification log

Done in a fresh context: yes (a sub-agent given the phase files, not the reasoning behind them)
Web access: yes (record lookup); source texts were re-read from the copies saved in this run

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Yang 2025 (paper's [42]) | abstract | error | unsupported | abstract cannot confirm the statement it was entered for; status set to unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013 (12 sources). All 13 records match (`verify_citations.py`). Quotations were found in the saved texts or abstracts; those of C-003 and C-004 by hand (two-column layout). C-001 was re-read in full for the findings that rest on it. Entries used only for reference triage (C-006, C-008, C-009, C-012) were checked for record and quotation only.

One statement in E-07 (regrowth-interface channels on GaN templates) has no source; it is now marked as unverified reviewer background and no verdict rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 | decay 1e-7 across 2 nm AlN | 1.3e-7 | kappa = sqrt(2 x 0.3 m0 x 2 eV)/hbar = 3.97 nm^-1; exp(-2 x 3.97 x 2) | yes (inputs assumed) |
| C-02, I-4 | 23 % coverage | 23 % at 40 nm; 26 % from the Fig. 4c bins | sqrt(3)/4 s^2 x 3.3e10 | yes, before overlaps |
| C-02, I-4 | mean Sc 25 % | 25-26 % | 0.23 x 55 + 0.77 x 16 = 24.9 | yes |
| E-02 | ratio 116 | 116 | 3.30e10/2.84e8 | yes |
| E-02, E-03 | B bars sum 7.1e7, ratio 460 | 7.03e7, 469 | Fig. 4c bars 6.0, 6.0, 24.6, 18.5, 9.2, 6.0 e6 | yes within reading; now 7.0e7, 470 |
| E-02 (old) | ratio 17 from Fig. 5 fields | arithmetic right, basis wrong | mixes a STEM field with a two-beam TEM field, both chosen to show features | removed |
| E-02, E-03 | one in 4-5 fields | 2.5-3.2e8 | 1/(n x (281 nm)^2), n = 4 to 5; matches Table II | new |
| Fig. 4c A | 3.3e10 | 3.29e10 | bar sum | yes |
| A-05 | screw ratio 6.1 vs 10.2 | 6.12, 10.2 | (443/179)^2; 4.67e8/4.58e7 | yes |
| A-05 | edge 2.3x lower | 2.39 (A), 2.27 (B) | D = beta^2/(4.35 b^2), b = 0.3189 nm | yes (formula assumed) |
| E-08 | 1600-1650 | 1595-1655 | two-channel equations, n1 = 1.60e13, buffer 200-500 | yes |
| E-08 | n1 needed 0.86-1.25e13 | 0.86-1.25e13 | same, mu1 = 1860-2070 | yes |
| D-02 | chance about half | 0.49 (0.67 with STEM density) | 1 - exp(-n x 2.4e-11 cm^2) | yes |
| D-02 | spacing 60 nm | 59 nm | 1/sqrt(2.83e10) | yes |
| I-1 | Fermi wavelength 5 nm | 5.1 nm | sqrt(2 pi/2.4e13) | yes |
| B-01, E-06 | Hall consistency | 283, 144, 176, 32.5 ohm/sq | 1/(q n mu) | yes |

Figure values checked: Fig. 1c (Sc about 9-17 % in the barrier; thin layers about 80 % Al and 83 % Ga), Fig. 3m-p, Fig. 4a-c, Fig. 5.

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`: 35 exact; E-08, F-01 and F-04 failed only on a line-break hyphen ("room- temperature", "quasi- hexagonal") carried into the registry. The hyphen breaks were removed and the three checked by hand. Source quotations are covered in section 1.

## 4. Consistency

`claims.json` is built from the registry and blocks. The synthesis table and headline table were updated to match; no other mismatch was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | IR limit is 11 times above the data | partly | answered: with [18]'s rougher fit (6980 at 10 K) IR still exceeds 1800; the exclusion may hold but the model is unsupplied; kept Major | — |
| B-03 | AlN is imperfect (Fig. 1c, about 80 % Al) or carriers sit in the 1.5 nm GaN layer next to the barrier | partly | answered: neither is claimed or calculated (Fig. 1a; p. 6 gives the interlayers a smoothing role only); Critical kept, confidence Medium | — |
| B-04, E-09 | details are in Section S2 | yes | none | — |
| B-05 | a large V0 flags something beyond a random alloy | yes | none | — |
| C-01 | two regions, two samples, EDS and diffraction agree | yes (depth is the gap) | none | — |
| C-02 | domains may be a thin sheet inside the barrier | yes | answered; overlap caveat added | — |
| D-01 | overlays (Fig. 3e,f,k,l) show matching diffraction contrast | no | answered: contrast at the domains is not the dislocation strain field; false remark that dislocation 4 lies away from outlines removed; confidence Medium | — |
| D-02 | the marked dislocations are visibly near outlines | no | verdict raised from Unsupported to Partially Supported; severity Major kept | Fig. 3m,n: all four lie within about 10 nm of an outline; association still not shown |
| D-03 | abstract mechanism is supported by the two-sample contrast | yes | none | — |
| E-01 | top stack is nominally identical; Methods give SiC substrates | partly | "different substrate" removed; Major kept | — |
| E-02 | the reduction is very large whatever the count | yes | Fig. 5-based ratio removed | — |
| E-03 | Fig. 5g-l are two-beam TEM, not among the four to five STEM fields | no | verdict lowered from Contradicted to Partially Supported; severity Major kept | p. 17: the field count follows the STEM images (Fig. 5a-f); one in 4-5 fields reproduces Table II. The histogram and "dozens" remain unexplained |
| E-05 | B histogram is visibly narrower | yes | none | — |
| E-07 | the paper says only "an indicator" | yes | none | — |
| E-10, F-06, F-07 | coordinated change in three quantities | yes | weak argument in F-06 (1290 below 1573) replaced, since the parallel-channel correction gives about 1600 | — |
| A-05 | STEM counts give the contrast independently | no | severity lowered Major to Minor; headline flag removed | Table II and p. 16: STEM counts 4.67e10 and 2.31e8 keep every conclusion; the claim is the tabulated XRD values, a premise of E-02, not a headline claim |
| F-02 | the sentence is an accurate report, and the sentence before gives the interlayer result | no | verdict raised to Supported; severity Major to none | p. 4-5: the 50 eV figure is stated for "ScAlN/GaN", the source's no-interlayer sample; its bearing on this stack is weighed in B-03 |

Critical ratings for B-03, D-01, D-03, E-10, F-06 and F-07 were re-tested: in each case no narrower form of the headline claim keeps its stated cause.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 counted two-beam TEM triangles against a STEM field count | re-judged | 03 (E), 06, claims.json | E-03, E-02 | yes: Contradicted to Partially Supported |
| 2 | D-02 denied an observation visible in the figure | re-judged | 03 (D), 06, claims.json | D-02, D-01 | yes: Unsupported to Partially Supported |
| 3 | F-02 faulted an accurate citation | re-judged | 03 (F), 04/ref_18, 06, claims.json | F-02 | yes: Partially Supported to Supported |
| 4 | A-05 rated Major and headline | Minor, not headline | 00, 02, 03 (A), 06, claims.json | A-05 | no |
| 5 | F-06 argument ignored the parallel-channel correction | rewritten | 03 (F), 06 | F-06 | no |
| 6 | cross-section field width "about 20 nm" | about 25 nm | 00, 03 (C) | C-05 | no |
| 7 | "Different substrate" for Sample B not stated by the paper | removed | 03 (E), 06 | E-01 | no |
| 8 | C-011 marked confirmed without settling support | unverified | citations.json, 06 | none | no |
| 9 | line-break hyphens in three quotations; unsourced background unmarked | fixed; marked | 00, 02, 03 | E-07, E-08, F-01, F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for any verdict or severity.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (only the note that the paper's [42] could not be checked); the unsourced regrowth-channel remark in E-07. No verdict or severity rests on either.
