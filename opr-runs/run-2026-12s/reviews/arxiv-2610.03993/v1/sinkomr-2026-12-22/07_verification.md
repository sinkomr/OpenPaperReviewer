# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Viefhaus et al. 2013 | metadata | could not open (text not read) | — | stays unverified; only A-06 (Cannot Evaluate) depends on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The record lookup matched all eight entries (titles of C-001, C-004, C-007, C-009 compared by hand or differ as noted). Quotations for C-001, C-002, C-003 and C-007 were matched against the downloaded text; the abstracts for C-004, C-005 and C-006 were fetched again. Schunck (C-002), Higley (C-003), Martinelli Fig. 2 (C-001) and Hossain (C-007) support the statements attached to them. The paper's references listed only in the reference triage carry no statement of the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 quadrature | 266 meV | 266 meV | sqrt(200² + 150² + 91²); 3.53 × 8.617e-5 × 300 K = 91 meV | yes |
| C-04, Fig. 8(c) edge | 0.28 ± 0.05 eV | about 0.30 eV | re-read at 300 dpi, 10–90 % | yes |
| D-10 | L = 0.23–0.29 | 0.27 at 2θ = 156°; H = 0.47 as the paper states | k(sin 22.5° + sin(2θ − 22.5°)) c/2π | yes |
| E-03 | 16.0 and 16.9 × 2π/c | 15.96, 16.93 | 0.5123 sqrt(hν − 5 + 15)/(2π/11.7) | yes |
| D-07 | 130 meV against 90–120 meV | difference 10–40 meV | from C-002 and p.20 | yes |
| D-09 | about 0.03 eV expected | 0.02–0.03 eV | Martinelli Fig. 2(c) read between H = 0.39 and 0.44 | yes |
| B-02 | 0.90–0.94 Å⁻¹ | 0.90–0.94 | 2 × (930/1973) × sin(73° to 83°) | yes |
| C-05 | ratios 45 and 30 | 45, 30 | 1.35/0.03, 0.9/0.03 | yes |
| C-03 | 0.34 eV | 0.342 | sqrt(0.233² + 0.2² + 0.15²) | yes |
| B-03 | 30 and 20 points | 31, 20 | 4 mm/130 µm, 4 mm/200 µm | yes |

## 3. Quotations

All 37 claim texts were matched mechanically against the paper's text: 37 exact. Paraphrased passages behind the Major findings (p.19–20, Sec. 6, Figs. 9–11) were read against the text and page images. Inaccurate paraphrases found are listed in section 6.

## 4. Consistency

Before correction, verdicts and severities agreed between blocks, synthesis table and `claims.json`. After correction `claims.json` was rebuilt from the registry and blocks, and the table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Principle shown by geometry, three detector regions and earlier PAX; Sec. 6 says better signal-to-noise is needed for dispersions | yes | none (no measured converter image or calibration; Sec. 6 still asserts simultaneous access) | — |
| B-04 | p.3 credits the earlier momentum-resolved work; Sec. 4.1 gives the real difference (line against 2D) | partly | severity lowered Major to Minor | Sec. 4.1 (p.15) and Introduction (p.3): correcting "non-imaging" leaves every conclusion standing; verdict stays Contradicted |
| D-05 | 220 meV is an older, poorer dataset; stability is named as a limit (p.19, Sec. 6) | no | answered with evidence; severity stays Major because the abstract states the value untested | — |
| D-06/D-11 | Elastic, magnetic and dd are plainly recovered; fit without phonon is poorer (p.20) | no | claim split; D-06 Supported, D-11 Unsupported Major | Figs. 8(d,e), 9(a) for D-06 |
| D-07 | 90 against 130 meV may be a real gain; not claimed in abstract or conclusion | partly | severity lowered Major to Minor | Abstract and Sec. 6 make no improvement claim, so withdrawing or quantifying the p.20 sentence leaves every conclusion standing |
| D-09 | Markers are "guides to the eye" (Fig. 10); Sec. 6 states statistical limits | partly | none; answered in the block | — |
| E-06 | Raw spectrum already shows a peak near 0.2 eV | no | severity lowered Major to Minor | Fig. 11(e) (p.22): the energy scale does not rest on the deconvolution; elastic admixture would pull the peak toward zero |
| E-08 | Only a capability is claimed, and both datasets come from one mounted crystal | partly | none; answered in the block | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 gave one verdict (Unsupported) to a claim whose first part holds | split into D-06 and D-11 | registry, group_D, synthesis, methods, Martinelli note, citations, claims | D-06, D-11 | D-06 Unsupported to Supported; new D-11 Unsupported Major |
| 2 | D-11 reasoning said no alternative fit was offered; p.20 reports a poorer fit without the phonon | block and synthesis corrected | group_D, synthesis | D-11 | no |
| 3 | Synthesis attributed 220 against 90–120 meV to settings only; the datasets also differ | stated | synthesis, group_D | D-05 | no |
| 4 | E-06 omitted that the raw spectrum shows the peak | block and synthesis rewritten | group_E, synthesis | E-06 | severity Major to Minor |
| 5 | B-04 and D-07 rated Major although no conclusion changes | see section 5 | group_B, group_D, synthesis | B-04, D-07 | severity Major to Minor |
| 6 | D-01 block suggested the paper omits the temperature | wording corrected | group_D | D-01 | no |
| 7 | C-009 record described as not looked up | record confirmed; status still unverified | citations, checklist | A-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Viefhaus et al. 2013), A-06 only.

Counts after verification (37 claims): 18 Supported, 9 Partially Supported, 4 Unsupported, 5 Contradicted, 1 Cannot Evaluate; 0 Critical, 5 Major, 14 Minor, 0 Cosmetic.
