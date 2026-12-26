# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Cotrufo et al. 2024 | full_text (preprint) | error | unsupported | reworded: source shows passive bias-free Fano nonreciprocity with a thermo-optic contribution, not specifically Kerr |
| C-009 | Siddiqi et al. 2005 | full_text (preprint) | error | unsupported | removed from C-04; no critical-slowing result found in it |
| C-010 | Fan, Suh, Joannopoulos 2003 | metadata | could not open | | kept, marked unverified; A-03 does not rest on it |
| C-011 | Shi, Yu, Fan 2015 | metadata | could not open | | kept, marked unverified in E-04 and the synthesis |
| C-013 | Fan et al. 2012 | metadata | could not open (PMC returned a download page; Purdue host blocked) | | kept, marked unverified; no verdict rests on it |

Valid: C-001, C-002, C-004, C-005, C-006, C-008, C-012 (7 sources; records match and quotations found in the copies read). The record lookup matched all identifiers in the table. No Major or Contradicted finding rests on an outside source. The 49-reference record check of Phase 1 was not rerun.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, photons from stored-energy formula | 1.7-2.7e8 | 1.6-2.6e8 | 2γ1P/γ² = 3.27e7 x 6e-8 / 1.13e15 = 1.73e-15 J; /(h x 10.0254 GHz = 6.64e-24 J) = 2.61e8; divide by 1+y² for y = 0.80 and -0.08 | no, corrected |
| B-06, y at -4.6 dB | 0.8 or -0.08 | same | (y+3.25)² + 0.0035 = 10(1+y²) | yes |
| B-06, loss-independent lower bound (added) | - | 1.1e8 | resonant amplitude ≥ sqrt(0.347) - sqrt(0.0347) = 0.40; |a|² ≥ 0.162 P/(2γ2 = 1.36e7) = 7.2e-16 J | - |
| B-06, chip power | -40.9 dBm | -40.9 dBm | 0.7 - 41.6 | yes |
| A-10, detuning from linear zero | 1.23 half-linewidths, 6.6 MHz | same | (10.0494-10.0254)/0.00535 = 4.49; 4.49-3.25 = 1.24; x 5.35 MHz = 6.6 | yes |
| A-10, low-power backward level | about -26 dB | -25.9 dB | -14.6 + 10log10((1.5625+0.0035)/21.25) | yes |
| C-01, lost forward power | 89 % | 89 % | 1 - 10^(-0.96) | yes |
| C-01, Fig. 5f 30 dB crossing | about 1 µs | about 0.6 µs (2 µs), 0.5 µs (5 µs) | read from a 900 dpi crop, log time axis | no, corrected |
| C-01, C-02, Fig. 5e | switching near 3 µs; about 13 dB at 2 µs | same | forward about -28.5 dB, backward about -41 dB at 2 µs (900 dpi crop) | yes |
| A-05 | 45.8 and 31.5 dB | same | λ+/λ- with c = 3.25, ε = 0.059 and 0.31 | yes |
| D-04 | 1.9 dB, ceiling about 39 dB | 1.88 and 38.7 dB | γi = f/(2 x 3e4) = 0.17 MHz; Z x 5.35/4.14 | yes |
| B-07 | ceiling lower by about 3 dB | 2.9 dB | Z x 5.35/5.47 | yes |

## 3. Quotations

All 35 claim texts were matched by script: 32 exact, 3 as words only (B-06, B-07, D-04; differences are superscripts and symbols, checked by hand), none missing. One description of the paper was wrong: B-02 and the synthesis said Methods places a source transient at 10.016 GHz. Methods says that event's origin is unclear; only the Fig. 4 caption calls both events source transients.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | The -9.6 dB level, the 0.2-1.6 µs delays and the bonded state are all stated; the claim is about contrast, and 2 µs pulses reach about 33 dB in Fig. 5f | partly | severity kept, confidence High to Medium, reply added | Time-domain operation states the limits, but the Conclusions set the pulse claim beside the -4.6 dB CW value, and Fig. 5f is a grid maximum, so the passages do not fully answer |
| A-10 (Contradicted, Minor) | "Barely" is relative to the forward shift of about 4.8γ | no | answered; confidence High to Medium | - |
| B-06 (Contradicted, Minor) | Couplings or background change at high power | no | answered in the block; lower bound added | - |
| C-02 (Contradicted, Minor) | "Same value" means the 2 µs grid maximum of Fig. 5f | partly (block) | kept: the sentence follows a stated setting, at which Fig. 5e gives about 13 dB at 2 µs; Fig. 5f note added | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 5f 30 dB crossing given as about 1 µs | about 0.6 µs | group_C, synthesis, claims.json | C-01 | no |
| 2 | 10.016 GHz event called a source transient placed there by Methods; downward agreement understated | origin unclear per Methods; Fig. 5d downward width cited | group_B, synthesis, methods, extraction | B-02 | no |
| 3 | Photon range 1.7-2.7e8 | 1.6-2.6e8, plus lower bound 1.1e8 | group_B, synthesis, claims.json | B-06 | no |
| 4 | C-007 cited for Kerr-Fano | reworded, status corrected | group_A, citations.json, synthesis | A-01, A-08 | no |
| 5 | C-009 cited for critical slowing | removed; statement marked as unverified recollection | group_C, citations.json, synthesis | C-04 | no |
| 6 | Unread sources not marked where used | marked unverified | group_E, synthesis | E-04 | no |
| 7 | A-08 block pointed to C-07 for the delayed shift | C-05 | group_A | A-08 | no |
| 8 | Confidence of C-01 and A-10 too high for a judgement call | Medium | blocks, synthesis, claims.json | C-01, A-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement in error (C-009 appears only as a removed entry).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (coupled-mode theory basis, A-03), C-011 (dynamic-reciprocity limit, E-04), C-013 (the reference's role as prior passive diode, E-03 context). No Major, Critical or Contradicted finding rests on them.
