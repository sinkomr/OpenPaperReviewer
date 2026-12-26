# Verification log

Done in a fresh context: yes (claude-sonnet-5-6, effort medium)
Web access: yes

## 1. Sources

No source has result error or could not open. The record lookup matched all 12 entries (C-011 carries a correction notice on its record, noted in the table; the correction was not read and no Critical or Major finding rests on that source).

Valid: C-001 to C-007 and C-010 to C-012 (10 sources; recorded quotations found in the downloaded preprints; C-001's image relation with minus signs re-read). C-008 and C-009 are abstract only (status unverified, not re-opened); no Critical or Major finding and no Contradicted verdict rests on them. No uncited outside source was found by searching the phase files for citation ids.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, D-04: Fig. 6b quarter cycle | 1.0, 5.3, 9.5, 11.8 k_BT ln2 | same | 300 dpi render read against the k_BT ln2 line (4.02e-23 J) | yes |
| D-03, D-04: model, #3 | 1.0, 5.3, 9.5, 11.8, 12.3 | same | review's script rerun | yes |
| D-03: model, #1, #2, #4 at 150 kHz | 230, 55, 9.6 | 229.7, 55.5, 9.6 | same | yes |
| D-03: measured ÷4, #3, #4 | 10, 19 | 9.8, 19.7 | 1.58e-21, 3.17e-21 J / 4 / 4.02e-23 | yes |
| C-05: l_Ω, largest drive | 17/4.5, 17/8.4 nm | 17/4.4, 17/8.2 nm | vector paths of Fig. 5; (4/π)×3.47 = 4.4 nm | yes |
| C-05: simulated W, #3 at 0.3 kHz | 4.7e-22 J | 5.5e-22 J | vector path; simulation axis runs 0.01 to 100 kHz; matches 4× the Fig. 6b full-cycle curve | no |
| C-05: simulated W at "150 kHz" | 1.93e-21, 1.53e-21 J | 1.96e-21, 1.56e-21 J at 100 kHz | the simulations stop at 100 kHz | no |
| 00: simulated W at 1 kHz | 7.3e-22, 3.5e-22 J | 8.5e-22, 4.5e-22 J | vector path points at 1 kHz | no |
| C-05: work ratio range | 2 to 5 | #3 up to 4.7 at low frequency, 1.2 to 1.5 above 5 kHz; #4 2 to 4 | measured/simulated at matched frequencies | partly |
| E-04: model at 250 MHz | 0.50 at 174 fN; 27–29 at 350–400 fN | 0.498; 26.7, 28.1 | script rerun | yes |
| E-04: Supp. Note 6 W for #3 | 75 per cycle, 37 per switch | 19 per single-shot by the paper's ÷4 rule | 3e-21/4/4.02e-23 | arithmetic yes; comparison incomplete |
| E-03: #3 speed and time | 15 m/s, 1.3 ns | same | 3e-21/(4·9e-8·55e-9·10e-9) | yes |
| E-03: #2 | "8e-21 J, 30 nm give 220 MHz" as the note's inputs | note gives no inputs; Fig. 3 values give about 0.4 GHz | | no |
| E-05: retention, #3, #4; #2 rate | 70–170 µs; not stated | same; 1e-6 Hz (p. 7) | 1/(2r_k) | yes |
| C-02 | 1.31 | 1.31 | 10.2/7.8 | yes |
| A-01 | 4.7e-20 J | 4.7e-20 J | tilt energy at 18 nm | yes |
| A-07 | 3.7e-25 J | 3.7e-25 J | πdηΩl² | yes |
| E-07 | 1.5e-16 W | 1.5e-16 W | 1e-21 J × 1.5e5 s⁻¹ | yes |

## 3. Quotations

All 34 claim texts were matched mechanically against the paper's text: 31 exact, 2 as words only (A-02, A-03), 1 not found (D-06, a line-break hyphen in "single-shot"). The three were checked by hand and are verbatim. The quotations in D-04, D-03 and E-04 were read against the text and page images.

## 4. Consistency

No disagreement between blocks, synthesis table and claims.json before the changes below; claims.json was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | The 1D model describes motion projected on the force, so a smaller separation is right (cos θ ≈ 0.26, 0.5) | no | answered in part: added; work still differs 2 to 5 times; Major kept, confidence High to Medium | — |
| D-03 | Wells #3 and #4 are within about one order of magnitude, 12 included | partly | wording corrected to include #4 and not to treat 12 as a failure; verdict and Major kept, because the text says "the double-wells presented here" and #1, #2 are far above | — |
| D-04 | A slip that leaves the order-of-magnitude statement standing | yes, in D-04 | none; kept Major because it is the Discussion's one stated cost for a memory bit and changes by more than twofold (a judgement) | — |
| E-04 | The measured #3 plateau ÷4 is 9.8, and saturation is stated as an assumption | no ("no calculation gives it") | reasoning rewritten; model result marked as conditional; Major and Unsupported kept, confidence High to Medium | — |
| E-05 | "Open possibilities" needs no near-limit retaining bit: #2 retains for days and switches with zeptojoules | no | verdict raised to Supported (severity Major to none); retention kept as a caveat | p. 7: r_k = 1e-6 Hz for #2; Fig. 3b: about 1e-20 J per cycle; Introduction p. 2: 4e-19 J in earlier work |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Simulated work of Fig. 5 misread: the simulation axis ends at 100 kHz, and the 0.3 and 1 kHz values were low | values and ratios replaced | 00, group_C, 06 | C-05 | no |
| 2 | Projection explanation for the displacement mismatch not considered | added to C-05, I-2, summary, methods | group_C, group_D, 05, 06 | C-05, D-03 | no (confidence Medium) |
| 3 | D-03 left out that #4 meets the claim and read 12 as outside an order of magnitude | narrower statement covers #3 and #4 | group_D, 06 | D-03 | no |
| 4 | Inputs for #2 attributed to Supp. Note 6, which gives none | reworded, values from Fig. 3 | group_E, 06 | E-03 | no |
| 5 | E-04 omitted the paper's likely basis for "about 10" | rewritten | group_E, 06 | E-04 | no (confidence Medium) |
| 6 | E-05 judged against a stronger claim than written | Supported with caveat; finding I-4 removed | group_E, 05, 06 | E-05 | yes: Partially Supported/Major to Supported/none |
| 7 | Figure caption said "below the curve" where the plotted curve has ended | "below the model line"; reference lines named | 06 | D-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Zeldov et al.), the thin-strip force formula noted in E-05; C-009 (Gammaitoni et al.), the standard stochastic-resonance framework in C-03 and C-07, whose verdicts rest on the paper's own equations and data.

Not verified in this phase: the Fig. 3 and Fig. 4 readings for wells #1 and #2 beyond consistency with Supp. Note 1; the Zenodo archive; the published version.
