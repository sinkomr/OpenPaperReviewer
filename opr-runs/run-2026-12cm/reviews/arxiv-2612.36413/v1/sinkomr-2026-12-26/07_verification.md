# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts read from arXiv copies downloaded in this run)

## 1. Sources

No source came out as error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). All 8 records match in `verify_citations.py`, and each recorded quotation was found in the arXiv text by a text match that ignores spacing and punctuation. For the sources under Major findings (C-001, C-002, C-003) and for C-004, C-005, C-006, the passages behind the specific statements attached to them were also read. All were read as arXiv versions; the published versions were not opened.

One description was narrowed: C-04 spoke of a "transistor method" in both [27] and [28]; the main text of [27] varies the resistance of the gated device itself.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, C-05, I-1 | F = 0.61 | 0.615 | 2e x 14.0 nA = 4.49e-27; 2.76e-27 / 4.49e-27 (Fig. 6c value and 6a current re-read at 300 dpi) | yes |
| D-03 | 0.785; about 0.80 | 0.785; 0.80 | 8.8e-28 / 1.12e-27; 7.2e-28 / 8.97e-28 | yes |
| D-07, I-2 | 27 % or 13 % | 26.6 %; 12.6 % | r from (1+r^2)/(1+r)^2 = F is 0.361, 0.144; r/(1+r) | yes |
| I-1 | thermal floor 0.18e-27 A^2/Hz | 0.176e-27 | 4k x 4.2 K / 1.32 MOhm | yes |
| A-03 | 8.8 kHz | 8.84 kHz | 1/(2 pi x 1 MOhm x 18 pF) | yes |
| A-04 | C = 87 pF | 86.6 pF | 1/((2 pi x 9.875 MHz)^2 x 3.0 uH) | yes |
| C-02 | 1333 per second | 1333 | 6 x 111.1 x 2 | yes |
| C-07 | about 0.2 % | 0.17 % | 33.3 kOhm in parallel with 15.6 and 83 MOhm | yes |
| C-08 | 0.036 W; 1.2e-11 W/Hz | 0.036 W; 1.2e-11 W/Hz | 3.3e-7 x (pi/2) x 7e4; 1.46e-17 V^2/Hz x 10^7.6 / 50 Ohm | yes |
| C-05, I-1 (added here) | 6.9 K; 5.4 K | 6.9 K; 5.4 K | F is proportional to the assumed T to first order: 4.2/0.61; 4.2/0.78 | new |

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`: 31 exact, 2 as words only (C-02, D-06), 5 not found (C-06, D-01, D-02, E-04, E-05). The five not found and the two word-only ones were compared by eye with the text: they differ only by line-break hyphenation, column or page breaks, or symbol layout. Other quotations in the phase files were matched against the paper and source texts; the only unmatched ones are E-04 and E-05 (the same breaks) and quotations from run files, not from the paper.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for D-09. No other difference found. In `04_references/ref_14.md` a row pointed to claim A-01, which is unrelated; corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Major) | Johnson noise 4kT/R at a known temperature is an absolute reference, and the calibration determines every term (Sec. VI, Eq. (9)) | no: the review said only the load dependence was calibrated | wording corrected; answered: one assumed temperature, no thermometer reading, no independent check, and the only known-F junction gives 0.61. Severity kept | — |
| D-02 (Major) | The paper reports the "obtained" F and itself calls it surprising (Sec. VII) | yes: the value as obtained is accepted; its physical reading is not | none | — |
| D-03 (Major) | Same, and six series agree (Fig. 7c) | yes: agreement shows repeatability, not the scale | none | — |
| D-07 (Major) | It is offered as an attribution, and 0.61 and 0.78 lie in the double-barrier range | yes: compatibility is not a test | none | — |
| D-09 (Major) | F need not be known in advance: the cited method takes it from the junction itself, so even a constant gain error cancels | no: the block said an unvalidated gain would not cancel, which is wrong | error corrected; severity lowered to Minor, confidence to Medium | Sec. VII, the sentence citing [14], with F fitted at the measurement point (Figs. 6c, 7c) and six series agreeing over about 1.5 h (Fig. 7). The conclusion survives with the caveat that F is measured in situ and stable |
| D-10 (Major) | Strong inelastic channels would bend the noise curve | partly | answered: linearity would not show energy relaxation in a double junction, which is what matters for the intended spectroscopy. Severity kept | — |
| E-01 (Major) | A device brings its own contacts, so a second bias lead is easy to add | yes: Figs. 1(a) and 5(a) show one sample lead and no device bias | none | — |
| E-02 (Major) | "paves the way" and "suitable for future use" (Sec. VIII) claim no demonstration | partly | kept, as a close call: no noise is measured on any located or biased device. The scale argument was weakened, since a constant gain error cancels in spectroscopy. An expert could accept the wording as it stands | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-09 said an unvalidated gain would not cancel | Constant gain error cancels when F is taken in situ; severity Major to Minor, confidence High to Medium | group_D, synthesis (summary, I-3, Sec. 4, Appendix A), ref_14, claims.json | D-09 | severity only |
| 2 | C-05 and I-1 described the calibration as fixing only the load dependence | It is a Johnson-noise calibration at one assumed temperature without independent check; temperature sensitivity added | group_C, synthesis, 05_methods | C-05 | no |
| 3 | E-02 rested partly on the absolute scale | Reason restated | group_E | E-02 | no |
| 4 | D-10 did not say what linearity would constrain | Added | group_D | D-10 | no |
| 5 | "about 40 Ohm" and "almost three decades" overstate the plotted range | "below 100 Ohm"; "more than two decades" | group_C, synthesis | C-04 | no |
| 6 | Description of [27] | Narrowed | group_C | C-04 | no |
| 7 | Plain-language summary said no reported number should be relied on | Limited to absolute noise values | synthesis | — | no |
| 8 | Record-check status of [28]; stray claim id in ref_14 | Corrected | 01, ref_28, ref_14 | — | no |

Final sweep: no source was marked as an error, so none needed to be removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The published versions and the supplement of [27] were not opened. Checklist item P-14 rests on unverified judgement.
