# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Record lookups: all nine records match; C-008 (Ko et al.) returned HTTP 429 at Crossref at first, was confirmed through Europe PMC, and matched on a later run. Recorded quotations were matched against the opened texts for C-001, C-002, C-004, C-005, C-006, C-007 and C-009 (line breaks and hyphenation aside), and for C-008 against the article page.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Ko et al., Nature 638, 935 | abstract | could not open (the cited ξab value) | none | stays unverified; C-04 stays Cannot Evaluate |
| C-010 | Bhatt et al., Nature (2026), ref. 29 | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-009 (7 sources). C-002 carries a published author correction on the Hall-coefficient sign, which touches none of the statements used.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, B-04, synthesis 1: axis of the polar plot | maximum 117°, terrace normal 113°, "within about 4°" | maximum 117°, normal 112° | two-fold fit to 16 points re-read from a 400 dpi render; FFT of Fig. 2c gives stripes at 22°, period 550 nm | yes within reading error; synthesis and B-03 now say about 5° |
| D-04: drawn-geometry plateaus | 0.54, 1.35; finite difference 0.55, 1.35, 0.23 | the same | π × 0.12/ln 2 = 0.54; π × 0.30/ln 2 = 1.36; finite-difference script rerun (0.554, 1.345, 0.234 at n = 401) | yes |
| D-04: ratio to plotted | about 1.5 to 2.4 | 1.5 to 2.35 | 1.35/0.91 = 1.48; 0.55/0.23 = 2.4; 0.23/0.12 = 1.9 | yes |
| E-05: Fig. 5f against Fig. 1g | within 0.01 | within 0.01 | pixel traces rerun, red 2.5-55 K, blue 10-55 K | yes |
| E-05: across-step, 540 vs 250 nm at 20-30 K | 0.65-0.77 vs 0.56-0.70 | 0.65, 0.72, 0.77 vs 0.56, 0.62, 0.70 | same traces at 20, 25, 30 K | yes |
| Topic 2, E-01: Fig. 5 periods (random check) | 930, 550, 260 nm | 930, 550, 260 nm | FFT of a and c; filtered FFT of b; 214 px = 2 µm | yes |
| Topic 2: tilt of sample 2 terraces (random check) | up to about 30° | 28° | filtered FFT of Fig. 5b | yes |
| E-02: sample 3 at 2 K (random check) | red about 0.17; blue about 0 | red 0.15-0.19; blue about 0 from 6 K down | trace and enlarged panel | yes; synthesis wording "near 2 K" changed to "below about 6 K" |
| C-04: ξab from other sources | 1.7; 1.4-1.6; 2.2 nm | 1.7; 1.43, 1.56; 2.2 nm | read in C-002, C-004, C-009 | yes |

The 120 nm period (130 nm) was not reproduced by the quick FFT used here (noisy panel); no verdict rests on it.

## 3. Quotations

All 39 claim texts were matched mechanically against the paper's text: 34 exact, 2 as words only (C-04, D-04: symbols), 3 not found (C-05, D-02, F-02: hyphenation at line breaks). All five were checked by hand and are verbatim and correctly located, with elisions marked.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the changes below; `claims.json` was built from the registry and blocks. No mismatch was found in the draft.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The correlation is not from one device only: three films in Fig. 5 show the same across-step anisotropy | no (mentioned in passing) | verdict and severity kept; confidence High to Medium; reasoning and narrower statement rewritten | Fig. 5e-g (p. 15) answers the single-device objection; it does not show that the structure is a weak link or cover the direction-independent curves (Fig. 1b,e), so Partially Supported stays |
| C-05 | Barrier near ξ is a usual condition; the Josephson wording is one sentence that no conclusion rests on | partly | severity lowered, Major to Minor | p. 3 (the only statement); abstract p. 1 and summary p. 5 claim weak links without it, and the models on p. 3 use only local ρ(T), so every conclusion stands with a caveat |
| D-09 | "Natural explanation" is an offer, and geometry demonstrably changes the lower step (Fig. 4) | yes (geometry is one source) | none; the summary (p. 5) states that the framework reconciles the literature, which needs narrowing | — |
| E-05 | Same anneal protocol, comparable XRD, and the trend is "frequently" observed (p. 4) | partly | answered with evidence: no counts or data are given, XRD figure unavailable, compositions unstated | — |
| F-01 | Azimuth, two-axis data, STEM and models agree | partly | answered with evidence: they cover films with mapped terraces, not the general case | — |
| F-02 | The claim is about films on SLAO, with LaAlO3 and NdGaO3 films as a contrast (p. 5) | yes | none; those substrates differ in strain and thickness as well as steps (p. 5), so they are not a control | — |

Severity changes: C-05 Major to Minor (reason and passage above).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04, I-1 and F-01 treated the step correlation as resting on one device and said the Fig. 1 films carry no terrace data, although Fig. 5 gives mapped-terrace data on three films, one repeating Fig. 1g | reasoning, narrower statement and wording rewritten; B-04 confidence Medium | group_A, group_B, group_F, synthesis | A-04, B-04, F-01 | no |
| 2 | C-05 rated Major though no conclusion depends on it | severity Minor; finding I-3 moved to the minor points | group_C, synthesis | C-05 | no (severity only) |
| 3 | E-05 did not mention the paper's statement that the width trend is frequently observed | added, with what is missing | group_E, synthesis | E-05 | no |
| 4 | F-03 and F-04 omitted the explanation Liu et al. suggest (higher-order phases) | added | group_F | F-03, F-04 | no |
| 5 | Ref. 20 note attributed limitations to its authors that are this review's observation | reworded | ref_20 | none | no |
| 6 | Synthesis: angle "about 4°"; "zero near 2 K" for sample 3 | "about 5°"; "below about 6 K" | synthesis, group_B | B-03, E-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008, the value ξab 2-3 nm that the paper takes from ref. 1 (C-04; other opened sources give the same order); C-010, ref. 29, listed under references only, with no verdict resting on it.
