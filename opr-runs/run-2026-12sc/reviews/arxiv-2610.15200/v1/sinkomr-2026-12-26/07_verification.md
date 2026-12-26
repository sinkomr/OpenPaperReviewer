# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | [18] preprint | full_text | could not open (published version not opened; preprint lacks the value) | — | kept as unverified; nothing Major rests on it alone |
| C-006 | [26] | metadata | could not open | — | kept as unverified; B-10 is Minor |

Valid: C-001, C-002, C-004, C-005 (4 sources). All six records match on identifier lookup. C-001's abstract was re-read: it states 100 keV N2+ ions implanted near 5 K, as the review says. The quotations of C-002, C-004 and C-005 were found in the downloaded preprints.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, Fig. 2 | 24, 25, 67, 87; 8, 16, 61 nm; 51 nm interpolated | same | 25 + 42 × log(4.5/1.7)/log(8.3/1.7) = 50.8 | yes |
| A-06 | about 4 µm | 4.1 µm | 1.7e19 × 1.33 / 5.55e22 cm | yes |
| B-05, Fig. 4c | about 14 and 3.4 Ω | same | ratio 4.2 | yes |
| C-04, Fig. 5c | 0.12 and 0.24 MA/cm² | 0.125, 0.243 | log interpolation | yes |
| C-05, Fig. 5b, 5c | 2.2×, 4×, 1.8× | same | 0.68/0.31; 0.10/0.026; 0.42/0.23 | yes |
| D-03 | 0.67 mV; factors 2.7, 3.5, 3.3 | same | 6.0 × (1 − T/5.3)^1.39 against J_C × 1.5e-9 cm² × 2.1 Ω | yes, but incomplete: 0.73–1.8 at 2.8–3.9 K was not stated |
| D-01, Fig. 7 | Tc "from the I-V data" | 6.34–6.39, 4.67, 3.47, about 4.35 K | vector point positions against Fig. 5 temperatures, e.g. 3.5/0.750 = 4.0/0.856 = 4.5/0.963 = 4.67 K | stronger than stated |
| D-04, Fig. 7 | paper's 0.75 and 84 % accepted | mean 0.96, geometric 0.88, 90 % | 40 squares over 6.0 × (1 − x)^1.39 | no |
| Fig. 7 line (new, D-08) | V0 = 6.0 mV, n = 1.39 (paper) | V0 = 9.08 mV, n = 1.615 | fit to the 172 drawn vertices for x = 0.30–0.97; residual below 0.1 % | no |
| E-04 | 120 nm, 30 nm | same | 5e17 × 1.33 (0.33) / 5.55e22 | yes |
| B-08 | 100, 160, 390, 560 µΩ cm | first and last redone | R w t / l | yes |
| D-06 | 1.45, 1.77 | same | 261/180, 319/180 | yes |

The D-03 inputs are fair for the recipe as Sec. 3.6 words it (an R(T) sweep gives Tc, by the dR/dT peak, and R). Fig. 7 does not use those Tc: for this line it uses about 4.35 K and R about 1 Ω.

## 3. Quotations

All claim texts were matched mechanically against the text extraction. A-07, B-07 and E-06, not matched because a page break splits them, were checked by hand and are verbatim. Six match as words only (symbols and superscripts).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No mismatch with the synthesis table remained.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | flux trapping is said to be unmeasured | yes; the abstract still presents implantation as a way to make moats | none | — |
| A-06 | only a topographic remark; the recommendation is also a line fluence | no | severity lowered to Minor | Sec. 3.6, last paragraph (5e11 ions/cm); Figs. 4, 5 and 7 results do not use a depth-fluence law |
| C-01 | 30 MA/cm² is a cited design value | yes (issue I-2) | none | — |
| C-04 | the three values are other electrodes, measured at 4.2 K | no | verdict lowered to Partially Supported; severity to Minor | Sec. 3.4 does not say the three electrodes are those of Fig. 5c. The conclusions survive: Fig. 5c's 0.12–0.24 still gives two orders against 30 MA/cm² (Sec. 3.4), and the recommendation (Sec. 3.6) rests on 5e11, not 1e12 |
| D-01 | the Tc definitions are stated in Sec. 3.6 | yes: the plotted Tc do not all match them | none (evidence added) | — |
| D-02 | the estimate is stated with a scatter | yes | none | — |
| D-03 | the 1.9 is one standard deviation, and most temperatures agree | partly | answered with evidence (second line; lower temperatures stated) | — |
| E-04 | it is only a starting point, and flux trapping is stated as unmeasured | partly: Sec. 3.6 recommends for 4.2 K without saying J_C there was not determined | none | — |
| E-06 | "100 keV" is the molecular-ion energy; both fluences are near 1e17 | no | verdict lowered to Partially Supported; severity to Minor | Sec. 3.6, last paragraph: the conversion is an estimate, untested, to be confirmed by a broad-beam implant; it is computed from l (Sec. 3.2), not from [29] |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The line drawn in Fig. 7 differs from Eq. (1) and was missed | claim D-08 added; overlay figure | registry, group D, synthesis, methods | D-08, D-07 | new: Contradicted, Minor |
| 2 | D-04 accepted the 0.75 offset by eye | recomputed from the vector figure | group D, synthesis, methods | D-04 | Supported → Contradicted, Minor |
| 3 | Tc used in Fig. 7 not identified; only about 15 circles said to be drawn (12 are) | values added | group D, synthesis, methods | D-01, D-02, D-03 | no |
| 4 | D-03 gave only the temperatures where the recipe fails | full range and a second line added | group D, synthesis | D-03 | no |
| 5 | C-04 treated unidentified electrodes as the plotted ones | lowered | group C, synthesis | C-04 | Contradicted → Partially Supported; Major → Minor |
| 6 | E-06 called contradicted on a comparison no conclusion rests on | lowered | group E, synthesis, ref_29 | E-06, E-05 | Contradicted → Partially Supported; Major → Minor |
| 7 | A-06 rated Major | lowered | group A, synthesis | A-06 | Major → Minor |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [18] (C-003), for the statement that its preprint gives no unimplanted Nb wire J_C (C-01, C-03); [26] (C-006), for the 0.28 K value the paper quotes (B-10).
