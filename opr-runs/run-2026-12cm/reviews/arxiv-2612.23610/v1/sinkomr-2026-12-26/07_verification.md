# Verification log

Done in a fresh context: yes. A separate agent with the phase files, the review folder, the paper and the source copies, and without the reasoning that produced the review.
Web access: yes (record lookups, one abstract, and re-downloads of three open copies to confirm which versions were read)

## 1. Sources

Citation ids were collected from phases 1 to 6. Sources the review mentioned by the paper's reference number only (3, 8, 22, 23, 39) had no entry and were added as C-015 to C-019. Records were checked with `verify_citations.py`: all 19 match; C-014 needed its DOI rejoined across a line break in the printed reference.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Sarkar et al., Nano Lett. 2024 | full_text | error | unsupported | C-04 sentence rewritten: the source reads hysteretic leakage as polarization-modulated and does not say loops arise from ionic and electronic conduction |

Valid: C-001 to C-009 (9 sources). C-004 at abstract level only. C-008, C-009 and C-010 had no Phase 4 quotation; the copies were opened here, and re-downloaded files were identical to the ones the review read (C-008 the OSTI manuscript, C-009 arXiv:1701.01128, C-010 arXiv:2407.09175).
Not opened: C-011 to C-019 (record only). No verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-4 | 1.45 uncertainties above 0.5 | 1.45 | (0.723 − 0.5)/0.154 | yes |
| B-05 | all points 0.70 ± 0.07 | 0.703 ± 0.073 | log-log least squares, 14 points; digitized points checked against the Fig. 1i crop | yes |
| B-05 | 13 nm or less 0.49 ± 0.18; 33 nm or more 0.04 ± 0.34 | 0.493 ± 0.179; 0.038 ± 0.344 | same, subsets | yes |
| B-05 | bootstrap 0.59 to 0.88 | 0.59 to 0.88 | 20 000 resamples | yes |
| B-05 (not in the review) | — | Au only 0.69 ± 0.09 | same, 10 points | contradicts "excess comes from partly different substrates"; corrected |
| B-04 | 0.73 ± 0.08 weighted; 0.63 ± 0.11 unweighted | 0.69 ± 0.07 (relative weights); 0.63 ± 0.11 | power-law least squares on w | yes within error (weights not stated) |
| C-05 | Pr ∝ f^-0.97; Pr × f 1270–1390 and 780–1920 | f^-0.98; 1275–1400 and 775–1920 | fit to the 11 digitized points | exponent corrected to -0.98; ranges corrected |
| C-05, I-1 | σ of order 1×10⁻⁸ S/cm | 1.0×10⁻⁸ S/cm | σ = 8 f Pr/E0 = 8 × 13 A m⁻² / 10⁸ V m⁻¹ = 1.0×10⁻⁶ S/m; for a triangular drive Pr = σE0/8f | yes |
| D-02, I-1 | spike 900 µC/cm², 40–100 × 2Ps | about 700–1200 µC/cm², 30–150 × 2Ps | dE/dt = 4 × 20 Hz × 320 MV/m = 2.56×10¹⁰ V m⁻¹ s⁻¹; excess height 1–3 A/cm², width 10–15 MV/m (0.4–0.6 ms); 2Ps = 8 to 24 | order yes; figures corrected (the earlier height included the baseline) |
| E-02 | Fig. 3f slope about 1.5 A/cm² | 1.5 A/cm² | 15 µC/cm² / 10 µs | yes, but the quantity is "Pr", not dP |
| E-02 (added) | dP slope at 6 V about 0.16 A/cm² | (27 − 5) µC/cm² / 140 µs | Fig. 3e | — |
| E-02 | asymmetry 1.4–1.5 | 1.4–1.5 (3f, 3e); 2.2 (3d) | 52/37; 27/18; 13/6 | yes |
| E-01 | about 90% of first pulse recurs | 89%, 93% | 103/116; 77/83 | yes |
| Summary | "about ten times the known value" | 2 to 7 times full reversal for the "Pr" of Fig. 3f | 52/24; 52/8 | no; sentence replaced |

## 3. Quotations

All 49 claim texts were matched against `paper.txt` by `build_claims.py`: 42 exact, 2 as words only (A-06, F-04), 5 not found (A-04, B-04, C-05, E-02, F-05). All seven were checked by hand and are verbatim apart from line-break hyphenation, a page number or figure break inside the passage, superscript degree signs and the typeset formula. Source quotations in `citations.json` were matched against the source copies; ligatures and page numbers inside two passages are restored or omitted.

## 4. Consistency

`claims.json` was built from the registry and the blocks after all corrections; `build_claims.py` reports no problem. Before the corrections the synthesis table agreed with the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | S3 holds the loops | yes: not supplied; loops alone do not establish switching | none | — |
| A-05 | the domain contrast visibly weakens from R1 to R3 | yes, as the narrower form | none | — |
| A-06 | S4 holds the values | yes | none | — |
| A-07 | widths came from all maps, including the unclear ones in S5, so Fig. 1i and p.4 need not conflict | no | verdict Contradicted → Unsupported; severity Major → Minor | p.5 ("The PFM maps shown in Figure 1 and Figures S2, S5 ..."). The Au points can come from S5; what is left is an unshown cause, a caveat after which the conclusions stand |
| A-08 | the paper itself says the 2 nm flake is unclear | partly; p.3 and the conclusion still say "down to 2 nm" | none (the stated limitation is ignored later) | — |
| A-11 | set-up is partly described in the text and Fig. S9 is cited | no | severity Major → Minor | p.6 (parallel-plate set-up, Fig. S9), p.10 (pulse delay). No conclusion rests on this sentence; the effect of missing details is carried by the electrical findings |
| B-05 | every refit of the pooled or Au-only data gives about 0.7, as earlier CIPS work does | partly | reasoning corrected; verdict and severity kept | — |
| B-07 | a larger exponent in a layered material suggests different physics | yes: Chen's and Catalan's readings | none | — |
| B-09 | the mechanism is cited to refs 28 and 30 | yes for 30 (different material); ref 28 read as abstract only | confidence High → Medium | — |
| C-01 | frequency dependence is itself a separation of time scales | yes: no decomposition is made | none | — |
| C-04, C-05, C-08 | p.7 says the loops include leakage and capacitance | yes (C-06): the conclusions go on to ignore it | none; C-010 use corrected | — |
| C-11 | low-frequency Pr rises as switching has more time | yes: leakage gives the same law | none | — |
| C-12 | Cu+ migration is established in CIPS | yes: possibility, not test | none | — |
| D-02 | the spikes sit at plausible coercive fields | yes: charge far too large | numbers corrected | — |
| D-05 | the other frequencies were measured but not shown | yes: not shown | verdict Contradicted → Unsupported; severity kept | p.9 and Fig. 3c: the figure is silent on frequency and does not oppose the statement |
| E-01 | PUND is standard | yes | none | — |
| E-02 | dP of +13/−6 is within the high-polarization 2Ps; "symmetric" means both signs appear; Fig. 3f is a different quantity | partly: Fig. 3f had been read as dP | reasoning rewritten without Fig. 3f as dP; verdict and severity kept (unequal values contradict "symmetric") | — |
| E-04 | growth with width is how switching behaves, +27 is near the high-state 2Ps, and S10 saturates | partly | verdict Contradicted → Unsupported; severity kept | p.10 (S10), p.8 (quasi-interlayer sites): the magnitude alone does not exclude the high state decisively |
| E-05 | S10 will show saturation | yes | none | — |
| E-07 | Fig. 3f shows activation with field | no: its Pr is undefined and matches the raw Pr* of Fig. 3d | verdict Contradicted → Unsupported; severity kept | p.9, Fig. 3d: a raw charge does not oppose the claim, it fails to show it |
| F-01 | the electrical data are the dynamics | yes: no domain observed | none | — |
| F-02 | S3 loops show control | yes: no writing or retention | none | — |
| F-04 | Fig. 3c gives J–E at four thicknesses | yes: not compared with domain width | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 3f ("Pr", undefined) treated as dP; its disagreement with Fig. 3e given as evidence | E-02 rests on Fig. 3d,e; Fig. 3f described as probably raw charge | group_E, 05, 06 | E-02, E-04, E-07 | E-04, E-07 → Unsupported |
| 2 | "About ten times the known value" | summary rewritten; full-reversal range given as 5 to 24 µC/cm² | 06 | E-02 | no |
| 3 | Spike charge and ratio | 700–1200 µC/cm², 30–150 × 2Ps | group_D, 05, 06 | D-02 | no |
| 4 | Exponent excess attributed to mixing substrates and to range dependence | Au-only refit added; statement narrowed | group_B, 05, 06 | B-05 | no |
| 5 | A-07 called a contradiction although p.5 explains the points | A-07 → Unsupported, Minor; moved to minor points | group_A, 05, 06 | A-07 | yes |
| 6 | A-11 rated above the rubric's test | Minor; moved to minor points | group_A, 06 | A-11 | severity only |
| 7 | D-05 verdict stronger than the evidence | Unsupported | group_D, 06 | D-05 | yes |
| 8 | C-010 cited for what it does not say | sentence rewritten | group_C, 06, citations.json | C-04 | no |
| 9 | Pr × f ranges | corrected | group_C | C-05 | no |
| 10 | B-09 confidence | Medium | group_B, 06 | B-09 | no |
| 11 | References mentioned without citation entries | C-015 to C-019 added | 06, citations.json | A-11, C-11 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than the corrected sentence in C-04.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref 43, PUND basis, E-01), C-012 (ref 40, C-11 and C-12), C-013 (ref 41, D-03), C-014 (ref 38, C-12), C-015 and C-016 (refs 3 and 8, the minor point that they do not fit their sentence, judged from titles), C-017 and C-018 (refs 22 and 23, a remark in A-11), C-019 (ref 39, a remark in C-11). No verdict or severity rests on any of them.
