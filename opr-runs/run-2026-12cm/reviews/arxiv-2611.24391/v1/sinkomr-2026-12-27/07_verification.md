# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Korolyuk et al., Low Temp. Phys. 2025 [38] | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004 (4 sources). Quotations were matched against the downloaded preprints (C-001 to C-003) and the OpenAlex abstract (C-004, fetched again in this phase). `verify_citations.py`: 5 of 5 records match; the 43 references of the paper with an identifier were run again and all match.

Phase 3 (C-03) mentioned the paper's [31, 32] as background without opening them; the sentence now attributes the statement to the paper.

## 2. Numbers

The refit statements were checked with an independent digitization of the embedded images of Figs. 6 and 7 (own colour masks and axis calibration, two centroid methods) and a new least-squares search (numpy).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2: Table 4 rms, GO-3 | 2.0 % | 1.9–2.0 % | relative residuals of Eq. (5) | yes |
| D-02, I-2: two terms, GO-3 | rms 2.1 %, max 4.1 % | 2.06–2.15 %, 3.9–4.0 % | stated parameters; unweighted optimum 1.7–1.85 % | yes |
| D-02: three terms re-optimized, GO-3 | not given | 1.6–1.7 % | κpl = 0.096 | added |
| I-2: power law + one term, GO-6 | 1.0 % | 1.2 % (stated E = 310 K); 0.85 % (E = 272 K) | same data | corrected to "about 1.0–1.2 %" |
| D-06: κpl + two terms, GO-6 | 1.6 % | 1.5 % | κpl = 0.074; E = 17, 177 K | yes |
| I-2, D-06: κpl + three terms, GO-10 | 1.0 % against 1.8 % | 0.9 % against 1.9 % | κpl = 0.049; E = 5, 44, 494 K | yes, wording adjusted |
| D-06: κpl = 0, three terms re-optimized | not given | GO-6 0.90 %, GO-10 0.94 % | E = 2, 37, 245 and 2.2, 41, 460 K | added: Table 4 is not the optimum of its own form |
| D-06, I-2: range of the largest E | 200–2000 K | about 100–2000 K | rms ≤ max(1.25 × best, 2 %) | corrected |
| D-01: one term plus constant | 4.5–7.8 % | 5.1–8.3 % | best of grid search | corrected to "about 4.5–8 %" |
| D-03, D-05: Table 4 rms | 1.4–2.0 % | 1.4–1.9 % | GO-0.25 1.5 % | yes |
| C-03: slopes 4.3–10 K | 0.03, 0.11, 0.33, 0.34 | 0.04, 0.11, 0.33, 0.34 | fit of ln κ against ln T | yes |
| C-05: GO-3 / GO-0.25 | 1.10–1.14; 1.22 at 290 K | 1.11–1.13; 1.22 | medians of digitized points | yes |
| C-07: GO-6 below GO-3 | 6–10 % near 300 K | 7 % at 290 K; 14–20 % at 5–7 K | same | low-temperature part added |
| C-06: GO-10 against GO-6 | 7.7 % (fit, 7 K); 14 % at 290 K (data) | 7.8 %; 14 % | same | yes |
| A-03: d at 2θ = 7° | 12.6 Å | 12.6 Å | 1.5406 / (2 sin 3.5°) | yes |
| A-05: d values | agree with Table 2 | within 0.01 Å | Bragg's law | yes |

## 3. Quotations

All 34 claim texts were compared mechanically: 31 exact, 1 as words only (B-02, line breaks and superscripts; numbers checked by hand against Sec. 3.2), 2 not matched (E-02, E-05: hyphenated line breaks; both checked by hand and verbatim). Several page numbers in the registry were off by one and were corrected. E-02's quoted sentence is in the Abstract only; Sec. 5 restates it in other words.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` after the repairs; `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | XRD spacing, Raman carbon signal and the loss of the plateau were seen on one series | partly | answered with evidence: at the GO-3/GO-6 step the halo barely moves and the paper calls the width unchanged | — |
| A-03 (Major) | the maximum occurs in neat epoxy, lies outside the fit and GO(001) windows, and nothing is concluded from it | no | severity lowered to Minor | Secs. 2.2 and 3.1: excluded region below 8–10°, fit 15–28°, GO(001) at 10–13°; conclusions do not use it |
| A-04 (Major) | the wording is "suggesting", and exfoliation is not claimed | yes: the caveat does not cover detectability | none | — |
| A-06 (Major) | the link to GO is only "potentially"; the Conclusions report only the increase | no | verdict raised from Unsupported to Partially Supported, severity lowered to Minor | Sec. 3.1 "potentially associated"; Sec. 5 states the observed increase only, which A-05 supports |
| B-04 (Major) | Secs. 3.2 and 4.1 limit the statement to GO-6 and to the sensitivity | partly | block corrected (weak epoxy bands are visible in GO-6); severity kept, since the Abstract and Sec. 5 drop the limit and the C–H data are not shown | — |
| C-07 (Major) | composites differ, with GO-0.25 as a near-unfilled reference | yes: different hardener ratio, no neat κ | numbers completed | — |
| C-08 (Major) | GO-3 and GO-6 share the hardener ratio, so loading changes the shape | partly | answered; confidence lowered to Medium (one specimen each, no matched neat epoxy; judgement) | — |
| D-02 (Major) | the statement describes the sequential Table 4 partial sums | yes, extended with re-optimized three-term fit | none | — |
| D-06 (Major) | within the chosen form the three scales recur on refitting | no | added to block; verdict kept, since other forms fit as well | — |
| D-08 (Major) | the sentence speaks of the "phenomenological description", which does have a third term | no | verdict changed from Contradicted to Unsupported: data do not contradict three terms, they do not require them; severity kept | Sec. 4.1 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 judged Contradicted | Unsupported | group_D, synthesis | D-08 | yes |
| 2 | A-06 did not separate the observed shift from its attribution | Partially Supported, Minor | group_A, synthesis | A-06 | yes |
| 3 | A-03 rated Major though no conclusion depends on it | Minor | group_A, synthesis | A-03 | severity |
| 4 | Epoxy bands called mostly hidden in GO-6; narrower form "to GO-3" | weak bands visible at unchanged positions; narrower form to GO-6 | group_B, synthesis | B-04 | no |
| 5 | Alternative fits presented as better than the paper's form | Table 4 is not optimized; re-optimized form fits as well | group_D, synthesis | D-02, D-06, D-07 | no |
| 6 | Range of largest E, D-01 range, GO-6 power-law rms | corrected as in section 2 | group_D, synthesis | D-01, D-06 | no |
| 7 | Low-temperature GO-6/GO-3 step omitted | added | group_C, synthesis | C-07 | no |
| 8 | C-08 confidence High | Medium | group_C, synthesis | C-08 | no |
| 9 | Missing glyphs (κ, minus) in the refit figure | redrawn with another font | figures/refit_go3_go6.png | D-02, D-06 | no |
| 10 | Page numbers off by one | corrected | registry, group_A | several | no |
| 11 | Sec. 3.2 problems reordered after 1–3 (I-4 now A-04 only; A-03, A-06 listed as minor) | rewritten | synthesis | A-03, A-04, A-06 | no |
| 12 | [15] correction notice described as harmless without being read | wording limited to what was checked | synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([38]), cited only as the paper's precedent for the multichannel form (D-05); no verdict rests on it.
