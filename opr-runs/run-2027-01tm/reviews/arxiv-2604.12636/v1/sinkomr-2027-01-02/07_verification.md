# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be misattributed, nonexistent or unsupported as a record. Two statements attached to C-004 went further than the source (section 6); the source stays in use for the narrowed statements, as confirmed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Meng et al. 2023 | abstract | could not open (full text) | none | stays unverified; no finding rests on it |
| C-001 | Science Advances version of the paper | metadata | could not open | none | cited only to say it was not read |
| C-011, C-013, C-014 | Author and Publisher Corrections | metadata | not opened | none | noted as notices only |
| C-012 | Siddiquee et al., ref. 15 | metadata | not opened | none | record check only |

Valid: C-002 to C-009 (8 sources). Their quotations were matched mechanically against the text of the downloaded arXiv versions. The record lookup on `citations.json` found 14 of 14 records matching; the published forms of C-008 and C-009 were confirmed by a Crossref search.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 two-term model | ΔR = -0.215, Bc = 34 T, rms 0.001 µΩ·cm | rms 0.008 with those values; best fit ΔR = -0.19, Bc = 31 T, rms 0.001-0.002 | ΔR·B/(1+(B/Bc)²) minus the slope fitted at 12.5-13.5 T, against the six Fig. 2C points | no, corrected |
| D-03 derived carrier values | µ ≈ 300 cm²/Vs, 1.8 %, 1 × 10¹⁸ cm⁻³, MR 0.25 % | µ ≈ 320, 1.5 %, 7 × 10¹⁷, 0.24 % | µ = 1/Bc; fraction = ΔR·Bc/399; n = fraction/(ρeµ); MR = f(µB)²/(1+(µB)²) | corrected |
| C-03 intercept by window | -0.63, -0.54, -0.43 µΩ·cm | -0.63, -0.54, -0.43 | same model, windows from 12.5, 11, 9 T | yes |
| C-03 intercept/(R_H^Low - R_H^High) | 8.5-9.5 T, 40-60 K | 8.4-10 T | Fig. 2D over Fig. 3 differences | no, corrected |
| C-05, I-6 σ peak | 4.0 S/cm | 3.96 S/cm | 0.63 µΩ·cm / (399 µΩ·cm)² | yes |
| C-06 units | 201 emu/cm³ per µB/Fe; ratio about 30 | 201; 28 | 2 µB per cell of 92.3 Å³; 0.05/201 against about 7 × 10⁻³ | yes |
| C-06, E-02 error bars (figure re-read) | ±9 × 10⁻³, all include zero | ±7 to ±9.4 × 10⁻³; some lower ends at or just above zero | Fig. 4C at 600 dpi | no, corrected |
| E-02 | 9 × 10⁻³ µB | 9.1 × 10⁻³ | sin 0.26° × 2 µB (the 2 µB is a background value, not sourced) | yes |
| C-04 (sample) | factor 7.8 | 7.76 | 10^(0.61+0.28) | yes |
| E-03 (sample) | χ² ≈ 7, 14 d.o.f. | 6.96 | 15 Fig. 4D points, error 0.0035 | yes |
| E-05 (sample) | 0.8 meV per µB at 13.5 T | 0.78 meV | 5.79 × 10⁻⁵ eV/T × 13.5 | yes |
| G-04 (sample) | 1.2 and 2.2 µΩ·cm | 1.24 and 2.21 | R_H^High × 13.5 T | yes |
| D-05 R_H values (figure re-read) | crossing about 48.3 K | same | Fig. 3A points at 48 and 49 K | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text: 33 exactly; C-06, D-01, D-04, E-05, F-01, F-02 and F-03 were not matched because of hyphenation, symbols or interleaved line breaks and were checked by eye against the text, where they agree. One quotation in the synthesis (I-3) dropped the word "the" and was corrected.

## 4. Consistency

`claims.json` was built from the registry and the blocks; the script reported no problem. The synthesis table counts (7, 13, 14, 3, 3) agree with it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | ρxx maximum is the usual marker; "~60 K" is approximate; films are broadened | yes (B-01, I-4) | none | — |
| C-05 | The nonlinearity is plain in the data and thermopower and mobility exclude ordinary origin | yes (D-02, D-03) | none | — |
| C-06 | The paper says only "possibility" in the text; all 15 film moments are positive | partly | answered with evidence: shared substrate subtraction, saturation by 3-4 T, no feature at 49 K; the abstract drops the hedge; wording on zero corrected | — |
| C-07 | Temperature-parametric scaling plots are common and the claim is only of deviation | yes (C-07, I-5) | none | — |
| C-08 | Wording is "suggests" and "not ... alone" | yes (C-08) | none | — |
| D-02 | Mobility is detailed in Fig. S4D | yes: the text says it is estimated from R_H (p. 6) | none | — |
| D-03 | Low mobility and thermopower exclude multiband | yes (D-02, D-03) | numbers corrected; verdict unchanged | — |
| D-05 | Thermopower and high-field R_H cross at 45 K | yes (D-05) | none | — |
| E-02 | Stated as a possibility, "about 0.26°" | yes (E-02) | none | — |
| E-05 | "Can arise" is only a possibility, which symmetry allows | yes (E-05) | none | — |
| F-04 | A proposed mechanism resting on ref. 21 | yes (F-04); the text states it as fact (p. 8) | none | — |
| F-05 | Symmetry argument plus exclusion of alternatives | yes (F-05, I-3) | none | — |
| G-01 | Mn5Si3 and RuO2 are a special (altermagnetic) class, and 4 S/cm is near Mn5Si3's lower end | partly | none: both are collinear compensated magnets, which is the class the claim names, and neither value is below 4 S/cm | — |
| G-04 | The combined measurements point to topology | yes (G-04) | none | — |

Severities were re-rated on the rubric's tests; none changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Model parameters did not give the stated residual | ΔR, Bc and derived values replaced | group_D.md, 06 | D-03 | no |
| 2 | Range of intercept/slope-difference ratio | 8.4-10 T | group_C.md | C-03 | no |
| 3 | Fig. 4C error bars and "consistent with zero" overstated | ±7 to ±9 × 10⁻³, comparable to the values | group_C.md, group_E.md, 00, 05, 06, claims.json | C-06, E-02 | no |
| 4 | C-004 said to treat the same field dependence as ordinary multiband behaviour; it discusses it without fitting it | narrowed | group_C.md, ref_27.md | C-05 | no |
| 5 | C-004 attached to a standard practice (simultaneous fit with magnetoresistance) it does not set | marked as unverified judgement; C-004 kept for its two-band analysis | 01, 05 | D-02, D-03 | no |
| 6 | "FeTe films often show a rounded maximum" rested on one study | narrowed to that study | group_B.md | B-01 | no |
| 7 | Garbled unit expression | removed | group_C.md | C-05 | no |
| 8 | Quotation not verbatim | "the" restored | 06 | F-05 | no |
| 9 | Notices on C-008, C-009 not checked; five cited records missing from the source list | notice lines updated; C-001 and C-011 to C-014 added | ref_C008.md, ref_C009.md, 06, citations.json | none | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the replaced values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (abstract only; only the statement of what was read, and the paper's citation of it in C-10, which the review does not judge from it); C-001 (that a journal version exists and was not read); C-011, C-013, C-014 (that corrections exist); C-012 (the record of ref. 15). No verdict or severity rests on any of them.
