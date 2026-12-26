# Verification log

Done in a fresh context: yes (a separate agent given the phase files, the review files, the paper and the downloaded source texts, not the reasoning behind the review)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No errors and none unopened.

Valid: C-001 to C-012 (12 sources). Record lookup (`verify_citations.py`): 12 matches; the C-002 title was compared by hand (chemical formula); the C-009 record carries a correction notice whose content was not examined (already stated in the limits). The recorded quotations were matched against the downloaded source texts by script; C-001 and C-009, set in two columns, were confirmed by reading the lines. The passages behind the Critical and Major findings (C-001, C-002, C-003, C-008, C-009, C-012, and the abstracts of C-005, C-006) were re-read in those texts. Sources were not downloaded again.

One added search (pith.science and github.com blocked) for an earlier calorimetric jump in a superconducting nickelate, behind the word "missing" in D-07, found only the La6Ni5O12 preprint already cited. A single search does not establish that none exists; no verdict rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1: Fig. 3c γsDOS | 0.69 ... 0.955, 1.06, 1.00 | same | read from a 300 dpi render | yes |
| D-03: Fig. 3e / Fig. 3c at 55 K | 3.7 | 3.72 | 3.55 / 0.955 | yes |
| D-03: weak-coupling BCS jump | 43 % | 143 % | ΔC/γTC = 1.43 | no, corrected |
| D-04: γ recomputed from Δ(T) | 0.01, 0.12, 0.57, 1.01, 3.54, 1.76, 1.00 | same | BCS DOS, Gaussian R = 2.5 meV, finite differences | yes |
| D-04, I-4: Δ(60) = 0 and 10 meV | 4.31 at 55 K; 3.39 at 65 K | same | same script | yes |
| D-04 strongest reading: peak height | 1.8 to 4.3 | 3.4 to 4.3 | maxima are 4.31, 3.54, 3.39 (1.92 is not the maximum) | no, corrected |
| B-04: change by 70 K | 16 % | 16 % | Fig. 3b: -0.16 of -1.00 | yes |
| D-02: slope 90-70 K | 0.008 per K | 0.008 | 0.16 / 20 K | yes |
| B-01: 2Δ/kBTC | 6.3; 11.5 | 6.34; 11.5 | 32.8 / (0.08617 × 60 or 33) | yes |
| A-01: strain | -2.14 % | -2.14 % | (3.751 - 3.833) / 3.833 | yes |
| E-04: γ-γ spread | about 4 % | 3.8 % | (1.35 - 1.30) / 1.33 | yes |

Fig. 4 was looked at again for E-02 and E-05: weak intensity at the γ momenta in all four films, and the LSAT β contour on the bulk one, as stated.

## 3. Quotations

All 30 claim texts were matched by `build_claims.py --paper`: 28 exact; F-02 matched only as words and E-02 not found, both because a page number splits the sentence in the text extraction. Both were checked by hand and are verbatim. Quoted phrases in the scrutiny, synthesis and reference files were matched by script; the rest of the unmatched strings are the review's own wording or two-column source text. Page locations were spot-checked and agree.

## 4. Consistency

No difference found between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt afterwards. No verdict, severity or confidence changed in Phase 7.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The 65 K excess comes from the 60-70 K interval, which borders the onset; p. 4 claims only a qualitative jump | partly | answered with evidence: one unreplicated point, and 55 K is below normal | — |
| D-05 | Extracting entropy from a measured gap is standard (refs. 1, 2, 31) | yes | none | — |
| D-07 | ARPES is the available route on thin films (p. 4) | yes | none | — |
| B-04 | TC is defined as the transport onset (p. 3), and no gap is seen above it | partly | answered in the block; Fig. 3b weight above onset noted as possibly normal-state | — |
| B-05 | The onset is the usual TC for a gap comparison | yes | none | — |
| B-06 | The sentence means no gap above TC, with refs. 28, 29 | yes | none | — |
| C-01 | p. 3 frames the node question as one along the diagonal | partly | none: the abstract says nodeless, without that restriction | — |
| C-02 | p. 3 defines the d-wave alternative as a diagonal node on dx2-y2; a diagonal gap excludes it on every band | no | reasoning corrected; severity kept at Major | Not lowered: p. 3 answers only the d_x2-y2 part. The sentence covers all d-wave forms in all RP nickelate films, so only a narrower form stands, and the rubric requires Major for a headline claim in that state |
| C-03 | With d-wave excluded, s-wave (s±) is the remaining option of p. 3 | yes: magnitude cannot separate s± from s++ | none | — |
| D-02 | 10 K steps cannot place a drop more finely than at the onset | yes | none | — |
| D-04 | The figure is presented as derived from Δ | yes | none (peak-height range corrected) | — |
| D-06 | No gap at 70 K, and the statement is qualitative | yes | none | — |
| E-02 | "Underlying Fermi surface" includes weight at gapped or broad momenta, and MDC peaks are shown | yes | none | — |
| E-05 | Fig. 4m shows the NdAlO3 contours clearly shifted from bulk | yes | none | — |
| F-01 | MDC peaks at γ are shown in the non-superconducting films | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Weak-coupling BCS jump given as 43 % | 143 % | group_D | D-03 | no |
| 2 | D-04 peak height "1.8 to 4.3" included a non-maximum value | 3.4 to 4.3 | group_D | D-04 | no |
| 3 | The 65 K point was called above the onset without saying it derives from the 60-70 K interval | stated, and why it is still not a resolved jump | group_D, synthesis | D-03 | no |
| 4 | d_x2-y2 described as disfavoured on one band only | a diagonal gap on any band disfavours it for the film | group_C, synthesis | C-02 | no |
| 5 | B-04 did not say the above-onset weight change may be normal-state | caveat added | group_B | B-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not checked: extended data (not in v1); the content of the correction notice on ref. 34; publisher versions where a preprint or accepted manuscript was read.
