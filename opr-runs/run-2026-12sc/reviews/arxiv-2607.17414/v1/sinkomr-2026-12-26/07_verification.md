# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source cited in phases 1-6 was found in error or could not be opened. [46] (C-006), previously unverified, was opened in this phase (arXiv:0912.3522v4).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records matched in `verify_citations.py` (6 of 6). Supporting quotations matched the text read; the C-001 quotation is split by a figure label in the extraction and was checked by eye.

## 2. Numbers

The decisive check: the earlier draft took the PSF and flux from a zero-thickness film at distance h. The paper's geometry puts a 50 nm film between h and h + t (only then does the tip clear the sample by 5 nm, Fig. 2 caption). Reciprocity with a current uniform over the thickness gives Φ(k) = g(k) B_z(k, h) (1 − exp(−kt))/(kt), so the kernel of Eq. 2 is g filtered by that factor. Its integral is that of g; its peak is below 1. The annulus integral was redone analytically and numerically, and the review's stream-function solutions were re-used.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, I-3 | 31-34 nΦ0 expected | 17.4 nΦ0 (R = 100 nm) | annulus B_J/I averaged over z = 30-80 nm; London g filtered: 16.9 | no; the paper's 17.4 is right |
| A-09, A-08, I-1 | kernel peak must be 1 | 0.587 (w = 39 nm), 0.591 (w = 50 nm) | g(k)(1 − e^(−kt))/(kt) | no; the paper's 0.59 is right |
| Topic 1 | kernel 101 x 94 nm | 123 x 113 nm | same | no; updated |
| Measured device | kernel 41 x 39 nm, peak 1 | 68 x 59 nm, peak 0.35 | same, approximate outline | no; paper's 63 x 58 nm, 0.32 supported |
| Topic 4 | signal 3.8 mΦ0, 118 nm | 2.34 mΦ0, 144 nm | filtered kernel with B_z of Fig. 7(c) | no; updated |
| D-08, E-01 | - | 1.94 mΦ0 at h = 60 nm | upward continuation by 10 nm | new |
| E-02 | - | 1.39, 3.67 mΦ0 at kernel scale 0.7, 1.4 | rescaled g, same filter | new |
| B-05 | 75, 88, 110, 152 nm | 92, 102, 129, 173 nm | filtered kernel, dipole flux | updated; verdict unchanged |
| D-06 | ratios 0.78, 0.85; 29 % low | 0.778, 0.854, 0.711 | 1.89/2.43; 135/158; 1.89/2.66 | yes |
| D-08 | ratios 1.09, 1.09 | 1.095, 1.089 | 2.66/2.43; 172/158 | yes |
| D-02 | 5.9e-6 m; 59 nm | 5.93 µm; 59 nm | 4πA/D | yes |
| C-04 | 14.8 nT | 14.8 nT | 1e-7 x 2µ_B / (50 nm)^3 | yes |
| D-03 | 61 nm | 61.3 nm | sqrt(4Φ0/(π x 0.70 T)) | yes |
| C-11 | junctions 39 nm | ≈ 39-40 nm | re-read of Fig. 2(a), 3.44 px/nm | yes |

## 3. Quotations

All 44 claim texts were matched against the paper's text: 37 exact by `build_claims.py`; the other 7 (B-02, B-05, D-04, D-06, D-07, D-09, E-07) match after removing hyphenation and punctuation, or differ only where a page or column break interrupts the extraction. No misquotation found. Other quotations inside blocks were not separately matched.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks, and the synthesis table was generated from the blocks. D-10 is now headline: no in the registry.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (was Contradicted, Major) | The film has thickness, above h | no | verdict raised to Supported | Fig. 2 caption (tip 5 nm above sample), §II B (11 sheets over t): averaging over the thickness gives 17.4 |
| A-09 (was Contradicted, Major) | Same: the kernel is thickness-averaged | no | verdict raised to Supported | Fig. 2 caption, Eq. 2: B_z is taken at h, below the film, so the peak is 0.59 |
| A-08 (Major) | Widths and peak are right; noise is named as future work (p. 9) | partly | verdict and severity kept, grounds narrowed to the convolution test; confidence Medium | — |
| D-06 (was Contradicted, Major) | The deficit is stated and explained (p. 8) | partly | verdict lowered to Partially Supported; severity kept, since the abstract and conclusion do not carry the limit | p. 8-9: the paper reports the weaker signal; shape and widths agree |
| D-07 (was Major) | Widths are little affected | no | severity lowered to Minor | p. 7-8, Fig. 7(g): the widths agree with the review's independent kernel, so no conclusion changes |
| D-04 (was Partially Supported, Major) | Widths are computed and said to be; they agree with [30] | no | verdict raised to Supported | §IV p. 7; independent kernel 68 x 59 nm |
| D-08 (was Partially Supported, Major) | h is ±10 nm and error sources are listed | no | verdict raised to Supported | p. 9: 10 nm moves the peak by about 17 %, more than the 9 % difference |
| E-01 (was Partially Supported, Major) | The conclusion refers to the coupling-factor response | no | verdict raised to Supported | Fig. 7(j), p. 9, conclusion; the PSF curve is judged in D-06 and E-02 |
| E-02 (Major) | The data agree with the model that yields the PSF | yes | kept; the review's sensitivity estimate added | — |
| E-05 (was Partially Supported, Major) | A computed PSF of the device, as §IV says | no | verdict raised to Supported | §IV p. 7, Fig. 7(g); blocked-by D-04 removed |
| D-10 (was Major) | 63 and 58 nm are below 70 nm | no | severity lowered to Minor, headline: no | p. 7: the numbers stand; only 'far' is overstated, and D-10 restates D-04 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Film thickness ignored: flux and PSF peak judged wrong | Blocks, synthesis (old I-1, I-3, summary), Topics 1, 2, 4 redone; I-3 dropped | group_A-E, 05, 06 | A-04, A-08, A-09, B-05, C-01, C-02, C-05, C-10, E-06 | yes: A-04, A-09 to Supported; C-10 to Supported |
| 2 | Verdicts that leaned on error 1 or on the rough kernel | Re-judged | group_D, group_E, 06 | D-04, D-06, D-07, D-08, D-10, E-01, E-02, E-05 | yes: D-04, D-08, E-01, E-05 to Supported; D-06 to Partially Supported; D-07, D-10 to Minor |
| 3 | "0.89 mJ/m² divided by ten" garbled | "about 89 µJ/m²" | group_D | D-02 | no |
| 4 | [30]'s 87 nm called a measured-data PSF without saying it is from dB_z/dz | Wording | group_D, group_E, ref_30 | D-04, E-05 | no |
| 5 | [46] unverified | Opened; confirms the Eq. 4 finding | citations, group_A, 01, 06 | A-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv versions, not the published ones.
