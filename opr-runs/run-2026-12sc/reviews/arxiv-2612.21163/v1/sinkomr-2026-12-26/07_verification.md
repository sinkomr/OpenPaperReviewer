# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources).

Record lookup: 6 matched. C-006 and C-008 were flagged on year only; the arXiv record gives the preprint year (2018, 2024) and the reference gives the journal year (2019, 2025). The script's lookup for C-007 failed (HTTP 429); its arXiv abstract page was opened in this phase and the title agrees, and the journal reference is the paper's own [14]. C-001 was read as the arXiv version, not the journal version.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-2: Q0 from a 35 kHz linewidth | 6.3–7.2 × 10^5 | 6.35–7.18 × 10^5 | 2.01 × f / (0.7 × 35 kHz), f = 7.74, 8.75 GHz | yes |
| A-02: ring-down range | about 8.2–8.8 GHz | 8.21–8.81 GHz | 9.00 − 0.188 × (4.2, 1.0 mm) | yes |
| A-01: lowest sliding-mechanism Q0 | 1.1 × 10^6 near 7.9 GHz | same | [C-001] Fig. 5b at 300 dpi, gap 5.8 mm | yes |
| B-03: Fig. 3 ratio | ≈1.5 | 1.51 | 0.0265 / 0.0175 aW, panel enlarged at 400 dpi | yes |
| B-03: time factors | 2.25; 1.84; √1.5 = 1.23 | 2.25; 1.837; 1.225 | 1.5^2; 1.5^1.5; ∫L²/(1+0.5L)² = π/(2·1.5^1.5) against π/2 | yes |
| C-03, I-1: baseline loss | 30% (M = 3, 5 kHz); 12%; 1–9% (M = 12–30) | same | rerun of the review's linear model | yes |
| C-03, I-1: bin-edge weakening of ε | up to 25–35% | 19–26% (20–35 kHz); 24–34% overlap alone | same model, √(recovered at centre / at edge) − 1 | no: corrected |
| C-04: independent estimate | εrand ≈ 1.8 × 10^−13 | 1.83 × 10^−13 | Eq. (9) with 6.645 σR, σR = 3 × 10^−20 W, Veff 4.5 × 10^−5 m³, 20 kHz | yes |
| C-04: polarization ratio | 4.1 against 4.2 | 4.14; 4.19 | 8.7/2.1; √((1/3)/0.019) | yes |
| B-05: rates | 200 against about 370 Hz/s; about 13 MHz/day | 374 Hz/s; 12.8 MHz/day | 1003.8 MHz / (42 d × 0.74); 200 Hz/s × 0.74 d | yes |
| B-07: noise temperature | ≈13 K | 12.7 K | 0.0175 aW / (k × 100 Hz) | yes |
| C-05: factor between 0.025 and 0.019 | about 1.15 | 1.147 | √(0.025/0.019) | yes |

## 3. Quotations

All 28 claim texts were matched against the paper's text: 22 exactly, 6 as words only (A-02, A-06, B-04, B-05, C-04, D-06), none missing. The six were checked by hand against the text and agree apart from line breaks, superscripts, subscripts and the marked ellipsis in C-04. The source quotations for C-001, C-002, C-003 and C-005 were found in the source text; those for C-004, C-006, C-007, C-008 and C-010 in the abstracts.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table agrees with it after the two changes below. No confidence value differed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | [17] shows Q0 above 10^6 across its explored range, has spacer points near 7.87 GHz and simulations to 7.5 GHz; the 35 kHz linewidth may be an outlier | partly | answered with evidence: the sliding-mechanism values stop near 7.9 GHz, are about 1.1 × 10^6 there and falling, several times below the spacer value; the paper gives no Q0 for this run | — |
| A-02 (Major) | [17] states Q0 above QDM over its full explored range, and every ring-down point shown is above 10^6 | no | verdict lowered from Contradicted to Partially Supported; severity kept, since the statement must still be narrowed | p. 2 cites [17]; [17] Fig. 5b has ring-down values above 10^6 over about 8.2–8.8 GHz, so nothing is inconsistent with the claim there. No passage extends them to 7.74 GHz |
| B-03 (Major) | "signal-to-noise ratio" may be defined differently; the limits use the measured scatter, so they are unaffected | yes | none: Fig. 3 shows the ratio of about 1.5, and the cost matters for the scheme the Letter proposes to others | — |
| B-04 (Major) | stepping is impossible with this mechanism anyway, and the conclusions claim no speed | yes (B-02) | none: p. 3 asserts a comparable scan rate and the introduction offers the method as a practical route for wide-band work, which needs that qualification | — |
| C-03 (Major) | losses are modest, and Eq. (1) recovers most of a narrow excess | yes (C-03 block gives the sizes) | none: the 95% probability is stated but not tested; the bin-edge figures were corrected | — |
| C-04 (Major) | the values are quoted as approximate means, and an independent estimate agrees in scale | yes | none: a headline 95% limit still lacks a recovery test and an uncertainty | — |

Other change, outside the Major findings: C-07 severity lowered from Minor to Cosmetic. It is an error of citation form (a 2021 compilation cited for later limits); the Fig. 5 caption (p. 5) cites the individual experiments [8]–[57], and no conclusion depends on it.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Contradicted although the source shows no value inconsistent with the claim, only a narrower range | Partially Supported; reason added to the block | group_A, ref_17, synthesis | A-02 | yes |
| 2 | C-07 severity above what the rubric's test gives | Cosmetic | group_C, ref_5, synthesis | C-07 | severity only |
| 3 | Bin-edge weakening overstated against the review's own model | 19–26% with fit response, 24–34% overlap alone | group_C, synthesis | C-03, C-04 | no |
| 4 | "no cryogenic point between 7.74 and about 7.9 GHz" overlooked the source's spacer test near 7.87 GHz | restricted to the sliding mechanism; spacer value and simulations mentioned | group_A, synthesis | A-01 | no |
| 5 | I-2 implied the 35 kHz linewidths occur at known frequencies | said that the paper does not give the frequencies | synthesis | A-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Sources marked abstract in `citations.json` were not read in full. The paper's other references were checked, at most, as bibliographic records, and no verdict rests on them.
