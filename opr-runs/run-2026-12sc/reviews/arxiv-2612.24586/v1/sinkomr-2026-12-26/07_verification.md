# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source gave an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-015, C-017, C-019 (17 sources). Quotations of C-001 to C-007, C-010 to C-012, C-014 and C-015 were matched mechanically against the text files opened in this run; those of C-008, C-009, C-013 and C-019 against abstract records. C-017 (the paper's ref. 7) was opened in this phase so that A-04 no longer names an unopened source.

Record lookup: one mismatch on the first pass, C-007 (the arXiv record is dated 2004, the reference text 2005). The identifier was changed to the journal DOI; the second pass gave 17 matches. C-003 carries a publisher correction, confirmed in the Crossref record.

The textbook (ref. 19 of the paper) was not opened. No statement of the review rests on it, so it has no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-03: oven slope, inset of Fig. 4a | 1.4–1.6, then about 2.0 Ω/K | 1.4–1.5, then 1.8 Ω/K | inset ticks 0.6 and 1.6 are 777 px apart; peak 158 px above the 1.6 tick: 1.6 + 0.20 = 1.80 | no, corrected |
| I-1, C-03: PPMS slope, main curve of Fig. 4a | 1.4–1.6 Ω/K, no maximum near 350 K | 1.33 (290–310 K), 1.51 (330–350 K), 1.60 (350–380 K) | colour-separated pixels, linear fits in 20 K windows | broadly; wording changed to "rises gently, no distinct peak" |
| C-07, I-2: slope maxima from Fig. 6a | 200–209 K at every field | 0 T 205–209; 3–9 T 197–208 K | linear-fit derivative, windows 10–30 K (1 T trace not separable from the axes) | nearly; range and wording corrected |
| C-07: maxima in Fig. 6b | 0 T and 9 T at the same temperature | about 204 and 205 K | axis ticks on the enlarged panel | yes |
| C-10, I-6: 240 K trace | 0.09 V near 1.2 mA | 0.094 V at 1.25 mA | 600 dpi panel, 0.5 V = 697 px | yes |
| C-08, I-2: fit of Fig. 4b points | 87–97 T; 1.8 ± 1.3 K/T | 87 and 97 T; 1.76 ± 1.28 K/T; 56–354 T at ±1σ | T on H and H on T regressions; σ = 10/√60.8 | yes |
| I-2, C-08: shift against error bar | 19 K, about one bar | 251 − 232 = 19 K; half-width 10 K | — | wording made precise |
| I-3, D-02: moment after subtraction | −1.1 emu/g per tesla | −2.2/2 = −7.7/7 = −1.1 | values at 100 K | yes |
| D-02: onset at 7 T against 1 T | higher by about 20 K | not readable: curves merge near zero | enlarged Fig. 5b | no, removed |
| I-8, D-04: moment at 400 K | proportional to field | 1.51–1.55 emu/g per tesla | moment/field, 1–7 T | yes |
| B-06 | factor about 1.5 | 1.46 | 40.2/27.5; ratio 3R/2H 1.80 from 73/27 and 60/40 | yes |
| E-03 | length about 2 nm at 90 T | 1.9 nm | ξ² = Φ0/(2π × 90 T) | yes |
| I-2: intergranular field "many orders smaller" | from C-005 | ≤ 3.3 × 10⁻⁴ T for ξJ ≥ 1 µm | Φ0/(2π × 1 µm²); the length is the reviewer's estimate | yes as an estimate; now labelled as one |
| C-11 | cross-section near 200 µm² | 200 µm² | 4 mA / 2 kA cm⁻² | yes |
| C-06 | R(9 T)/R(0) about 1.5 near 200 K | 1.34 (Fig. 4a), 1.43 (Fig. 6a) | curve readings | no, changed to 1.4 |
| I-4, B-10 | about four orders of magnitude | 140 Ω / 0.0205 Ω = 6.8 × 10³ at 300 K | — | yes |

## 3. Quotations

All 42 claim texts were matched against the pdftotext extraction: 40 exact, 2 as words only (B-03, D-02), 0 not found. Both were read by hand: B-03 agrees with p. 3, D-02 runs across the break between pp. 4 and 5.

## 4. Consistency

`claims.json` was built from the registry and the blocks. `build_claims.py` reported no difference or problem. The synthesis table was edited for A-01, B-06 and C-07 together with their blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Onset near 400 K, Tc at the derivative maximum, agrees with magnetization | yes (I-1, I-3) | none | — |
| C-04 | A shoulder appears in both samples | yes (C-04) | none | — |
| C-08 | The slope of Fig. 4b gives 88 T by the standard formula | yes (I-2) | none | — |
| D-02, D-06 | The ferromagnetic fit follows ref. 10 and gives one Tc at all fields | yes (the common onset follows from the fit window) | none | — |
| B-10 | XRD shows that sorting changes the powder | yes (XRD measures stacking, not superconductivity) | none | — |
| E-01 | The wording is hedged ("would favor"; p. 6, other defects "cannot be discarded") | yes: a hedge does not supply a link | none | — |
| E-09 | Decantation was reproduced and gave a 3R-richer fraction | yes (E-09) | none | — |
| B-04 | Area fit and Rietveld agree | yes (B-05) | none | — |
| C-05 | A 1 kΩ series monitor excludes a missing current | yes (C-05) | none | — |
| C-06 | The separation of the curves grows with field | yes (graphite magnetoresistance) | none | — |
| C-07 | The curves of Fig. 6a shift with field just as in Fig. 4a: the behaviour is similar | partly | verdict lowered from Contradicted (High) to Partially Supported (Medium); severity stays Major | Fig. 6a shows the field series; Fig. 6b's broad maxima (about ±10 K) neither show nor exclude the 8 K fall of Fig. 6c, so the paper's data do not contradict it |
| C-10 | At the lowest currents the voltage is zero within the plot's resolution | yes: finite from about 0.35 mA, far below the fitted 1.7 mA; the 220 K trace is flat to 3 mA | none | — |
| C-01, D-03, D-04, C-12, E-03 | Sample placement is difficult; the Curie fit is phenomenological; ferromagnetism may be impurity or intrinsic; grains form a Josephson network | yes (blocks) | none | — |
| A-01 | The paper's introduction words the premise as a report and cites it | partly | severity lowered from Major to Minor | Introduction, p. 2 ("Recently it has been reported that magnetic field separation processes sort out…"): rewording "shown" to "reported" leaves every conclusion of this paper as written |
| B-06 | The abstract and Results give the correct numbers | partly | severity lowered from Major to Minor; verdict stays Contradicted | Abstract and Results A, p. 3 (27 to 40 %; 73/27 to 60/40): once "doubles" reads "rises by half", the rise in 3R and the Conclusion's focus on rhombohedral defects are worded as before |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Inset slope of Fig. 4a misread (2.0 Ω/K) | 1.8 Ω/K; lower range 1.4–1.5 | group_C, 06 | C-03 | no |
| 2 | "No maximum" in the PPMS slope stated too flatly | "rises gently, no distinct peak" | group_C, 05, 06 | C-03 | no |
| 3 | C-07 Contradicted on a shift the data cannot resolve | Partially Supported, Medium; "does not move" reworded | group_C, 05, 06 | C-06, C-07 | yes |
| 4 | R(9 T)/R(0) of 1.5 | 1.4 | group_C | C-06 | no |
| 5 | Onset higher at 7 T by 20 K, not readable | onset does not move down with field | group_D, 06 | D-02 | no |
| 6 | Intergranular field "many orders smaller" attributed wholly to C-005 | formula from C-005, length marked as the reviewer's estimate | 06 | C-08, E-03 | no |
| 7 | Severity of A-01 | Minor; finding moved from 3.2 (I-10) to section 4 | group_A, 06 | A-01 | severity only |
| 8 | Severity of B-06 | Minor; moved from I-9 to section 4 | group_B, 06 | B-06 | severity only |
| 9 | Ref. 7 named but not opened | opened; added as C-017 | group_A, 06, citations.json | A-04 | no |
| 10 | C-007 identifier and year disagreed | journal DOI | 06, citations.json | C-06 | no |

Final sweep: no source was marked as an error, so none is left in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
