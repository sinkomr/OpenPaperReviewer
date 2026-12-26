# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked; Ref. [15] read through a web-fetch agent)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Chellu et al. 2021 | full_text | error | other (recorded quotation was from Ref. [3]) | quotation replaced by the source's own sentence; it supports the same density |
| C-009 | Ubyivovk et al. 2003 | metadata | could not open | | kept as unverified; A-06 stays Cannot Evaluate |
| C-015 | Pryor and Flatté, erratum | metadata | could not open | | record confirmed only; kept as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-011, C-012, C-013, C-014 (12 sources). The record lookup matched all 15 entries. Read again in this phase: C-002 (quoted passages, PubMed Central), C-011 (abstract, OpenAlex), and the quoted passages of the downloaded C-001, C-006 and C-008. For the others the recorded quotation was checked against the statement it is attached to, not reopened. C-006's recorded quotation was replaced by a more informative one from the same preprint.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-02: Fig. 6 line positions | 946.87, 948.16 meV; ΔZ 1.29 | 946.87, 948.16; 1.292 (dotted lines 1.291) | vector y of drawn lines against the axis ticks, 2.5105 pt/meV | yes |
| I-1: g from Fig. 6 and Fig. 8b | 2.48; 1.31 | 2.48; 1.31 | ΔZ / (0.05788 × 9) | yes |
| I-1, D-04: Fig. 7 fitted separations | 0.96, 1.44, 1.55 | 0.93, 1.41, 1.54 | parabola through the top of each plotted curve | yes, within ±0.2 |
| I-1: Fig. 7 measured separations | 2.21, 2.26, 2.31 | 2.29, 2.33, 2.33 | same, through the markers | yes, within ±0.2 |
| I-1: fit/data | 43, 64, 67 % | 41-55, 61-79, 66-72 % | fit window 3 to 12 pt below the maximum | yes at the line top; range added |
| D-02: raw peaks, Fig. 2b | 2.6 meV | read on the rendered figure only | | consistent |
| D-03 block | 0.024, 0.14, ratio 5.8 | 0.024, 0.14, 5.8 | exp(-ΔZ/0.345 meV) | yes |
| A-09 | τloss 0.39 ns | 0.39 | Table II | yes |
| A-12 | 0.962 | 0.9615 | 4.545/4.727 | yes |
| B-04 | γhop(Eg) 0.28 ns^-1 | 0.281 | (1/0.39) exp(-4.2/1.9) | yes |
| D-06 block | 6.15 meV at 9 T | 6.14 | Eq. 14, m* 0.066, l0 24 nm | yes |
| A-01 | 14 orders of magnitude | 14.1 | 2.6×10^7 / 2×10^-7 | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text: 33 exact, 1 as words only (D-07), 2 not found (D-10, D-12). The three were compared by hand and are verbatim; page breaks and symbols defeat the match. Page numbers were checked against the printed pages and several were one too high (see corrections).

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No difference between scrutiny blocks, synthesis table and `claims.json` remains after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (I-1) | g is "effective" and taken from fits that model the kinetics; the raw separation need not equal ΔZ | yes: the time-resolved fit's ΔZ differs by about two, and the steady-state fits miss the data. No passage mentions the time-resolved ΔZ | none | — |
| D-04 (I-2) | Only kinetic parameters were claimed to be constrained, and the line shapes are followed over decades | yes: E1, a kinetic parameter, is refitted (Fig. 8e) and the 9 T separations are missed | none | — |
| A-09 | Transfer to dots is one of the losses inside τloss | yes | none | — |
| C-02 | The 2.6 meV is a raw reading of spectra; the g-factors are not derived from it | partly | severity lowered Major to Minor | Sec. III.D, Table III and Fig. 8b: g comes from fitted ΔZ; Abstract and Sec. V quote only those. Calling 2.6 meV a peak separation leaves every conclusion standing; the model inconsistency is carried by D-02 |
| D-03 | Fig. 8f carries error bars; γs is called an effective rate; the energy-independent τs limitation is stated | no: the review said no uncertainty was given, which is wrong | verdict lowered to Supported | Fig. 8f (error bars); Sec. III.C, p. 6 ("effective spinflip rate"); Sec. IV, p. 10. As model times the values stand; transfer to the steady-state fits is judged under D-04 |
| A-12 | The 96 % is a side remark that nothing builds on | no | severity lowered Major to Minor | Abstract and Sec. V draw no conclusion from it; removing it leaves every conclusion standing |
| E-01 | The paper says it studies the well to understand the coupled system, and that dot bands are deferred | partly | verdict lowered to Supported (was Partially Supported, Major) | Sec. I, p. 2; Sec. III.B, p. 4; last sentence of the Abstract. The conclusions speak of the well. A stated limitation cannot exceed Minor, and a headline claim holding only narrowly would have to be Major |

A-09 stays Major although it is not repeated in the abstract: it is the only capture time the paper gives, on the subject the paper announces.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-10 judged Contradicted on the 431 ps of Ref. [2]; Ref. [15], cited in the same passage, gives a decay rate of 1.04 ns^-1 with 98 % radiative share, so "about 1 ns" has a basis | A-10 rejudged: the comparison fails only because the 400 ps is not a transfer time (blocked by A-09) | group_A, synthesis, ref_2, ref_15, citations | A-10 | yes: Contradicted to Unsupported, confidence High to Medium |
| 2 | "Spin-flip times have no uncertainty": Fig. 8f plots error bars | D-03 rewritten; old finding I-3 removed, later findings renumbered | group_D, synthesis, methods | D-03 | yes: Partially Supported Major to Supported |
| 3 | E-01 rated Major against a limitation the paper states | rejudged | group_E, synthesis (old I-5 removed), methods | E-01 | yes |
| 4 | C-02, A-12 severity above what the conclusions support | Minor | group_A, group_C, synthesis | C-02, A-12 | severity only |
| 5 | C-008 quotation belonged to another source | replaced | citations | A-01 | no |
| 6 | A-06 relied on a search-result summary that was not opened | sentence removed | group_A | A-06 | no |
| 7 | Page numbers one too high in places (e.g. 400 ps is on p. 4) | corrected | registry, group_A, B, D, E, extraction, ref_2, synthesis | several | no |
| 8 | Fit/data ratios of I-1 depend on the fit window | range stated | synthesis | D-02, D-04 | no |
| 9 | Diamagnetic shift "5.8 against 6.1 meV" listed as an inconsistency; Fig. 7 data give 5.7 | item removed | methods | C-02 | no |

Final sweep: no source is marked as removed. The one corrected source (C-008) is used only for statements its own text supports.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Ref. [43]), behind A-06, Cannot Evaluate; C-015 (erratum to Ref. [59]), a minor note that the erratum exists, confirmed by its record only. No Contradicted verdict or Critical severity rests on either.
