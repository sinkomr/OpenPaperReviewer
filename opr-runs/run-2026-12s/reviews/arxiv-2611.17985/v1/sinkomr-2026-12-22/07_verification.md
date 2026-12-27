# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Look and Leach 2016 | abstract | error | unsupported | patched: no longer cited for a substrate-including inversion (05_methods, Topic 5); D-01 wording narrowed to what the abstract shows |
| C-011 | Li et al. 2009 | abstract | error | other | patched: B-04 now says the two-modulation phase lies between the two transitions; verdict unchanged |
| C-015 | JCGM 100:2008 | abstract | error | unsupported | patched: the resolution criterion is now stated as the reviewer's own (05_methods, checklist P-11) |
| C-017 | He et al., J. Solid State Chem. 200, 287 (2013) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014, C-016 (13 sources). Records of all 17 identifiers were matched by lookup. Recorded quotations were compared with the abstracts (fetched again) or the downloaded full texts; where an abstract's markup defeated the text match it was compared by eye. In C-016 "90 degree" was restored to "90°". The full text of C-015 is on a host the session's network policy does not allow.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | b_f,i +0.27 ± 1.74% | +0.27 ± 1.74% | (5.469−5.4542)/5.4542; 0.095/5.4542 | yes |
| A-04 | c_f,i −0.01 ± 2.67% | −0.01 ± 2.67% | (19.201−19.2033)/19.2033; 0.512/19.2033 | yes |
| A-04 | b_f,o −0.65% | −0.65% | (5.419−5.4542)/5.4542 (paper prints −0.605%) | yes |
| A-05 | a_f,o −0.26 ± 0.19% | −0.26 ± 0.19% | (5.388−5.402)/5.402; 0.01/5.402 | yes |
| A-05 | full strain +1.25% (b), +1.7% (c) | +1.25%, +1.68% | 3.905·√2/5.4542−1; 5·3.905/19.2033−1 | yes |
| I-2, F-01 | A/B = 1.43 ± 0.04; 45 ± 20% of Mn | 1.43 ± 0.03; 44 ± 20% | 58.8/41.2; (1.5−1.427)/(1.5−4/3) | yes |
| E-01 | offset 15-19% of illuminated current | 14-19% | 2.6/(18 to 14), values read from Fig. 11 | yes, within reading |
| E-02 | n=1 above n=2 by about 0.05 V, 200-320 K | 0.034-0.052 V | 0.315−0.265; 0.184−0.132; 0.095−0.045; 0.052−0.018 | no: now 0.03-0.05 V |
| E-03 | slopes about 2 mV/K | 2.0, 2.2, 2.4 mV/K | n=2 (0.405−0.132)/135; n=1 (0.315−0.095)/100; x=0.5 (0.209−0.063)/60 | yes |
| D-01 | α difference ≈0.004 nm⁻¹ | 0.0041 nm⁻¹ | ln(0.96/0.64)/100 nm | yes |
| D-02 | α differs by about 30% | 32%, 30% | 0.033/0.025; 0.021/0.016 | yes |
| C-04 | 20-30 meV at 260-290 K | ≈20-25 meV at 240-260 K, ≈15 meV at 270-290 K | read again from Fig. 8b at 300 dpi | no: corrected |

Figures 5, 6, 7, 11 and 12 were looked at again; the values the Major findings rest on agree.

## 3. Quotations

All 32 claim texts were matched against the paper's text: 30 exactly. A-05 (a word hyphenated across lines) and D-01 (a displayed fraction) were checked by hand and are verbatim. Two quoted phrases in the synthesis were not verbatim ("seem to be the origin"; "Weak order is sufficient") and were corrected. Other quotations in the scrutiny blocks were not all compared.

## 4. Consistency

No verdict, severity or confidence differed between the blocks and the synthesis table before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Critical) | The claim is hedged ("seems"), and the paper argues by elimination and names defects and strain together (III.B-C, VI) | partly | none: hedging does not supply a test; composition (Table I) and n still differ, and no passage controls them | — |
| A-04 | The values are central fit results and the errors may be misprinted | yes | none | — |
| A-05 | The well-resolved a_f,o is near bulk, unlike a fully strained film | no | answered with evidence; confidence High → Medium; verdict kept (in-plane state open, 100 nm films unmeasured) | — |
| A-07 | The supplement shows the count (III.A) | yes | none | — |
| B-01 | Features at about half spacing in two directions vanish on heating (Fig. 5) | no | answered with evidence; verdict kept because they appear only around the direct beam and are not indexed | — |
| B-02 | The sentence only says where the intensity reaches background, and Fig. 6 shows that | no | verdict raised to Supported; severity Major → none | III.B p16 and Fig. 6 p17: both curves reach zero near the stated temperatures. The use of 320 K as a suppressed transition temperature stays judged under B-05 |
| B-03 | Satellites are much broader than Bragg spots in the same exposure (Fig. 5) | no | answered with evidence; narrower statement now says short coherence is shown; verdict kept (comparisons not shown) | — |
| B-05 | The same technique saw order to 370 K in crystals, and the film shows none up to 343 K | yes | none | — |
| E-01 | The claim is qualitative; the curves rectify, and near room temperature they pass through the origin | no | severity lowered Major → Minor | III.E, Fig. 11a p26: the curves at 300 K and above pass through the origin, so the onset of Uoc and the comparison near 320 K stand; the offset calls for a caveat at low temperature |
| E-02 | The paper claims overall similar behaviour and discloses different scan rates (III.E p27-28) | yes | none; size of the gap corrected | — |
| E-04 | Three materials order the expected way; the paper states its assumption (V) | yes | none | — |
| E-05 | A weakly ordered junction does show a photovoltage, and V words it as "an indication" | yes | none: VI states sufficiency as a conclusion | — |
| F-01 | Measured strain is far below misfit, and faults are a known accommodation route (III.A, refs 22, 26) | yes | none | — |

Severity changes: E-01 Major → Minor (reason and passage above); B-02 Major → none with its verdict.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 judged a transition-temperature claim the sentence does not make | Supported | group_B, synthesis | B-02 | yes |
| 2 | E-01 rated Major though no conclusion changes | Minor | group_E, synthesis | E-01 | severity only |
| 3 | A-05 omitted the out-of-plane evidence against full strain | added; confidence Medium | group_A, synthesis | A-05 | no |
| 4 | B-01, B-03 omitted the strongest internal evidence | added | group_B, synthesis | B-01, B-03 | no |
| 5 | C-04 difference located at the wrong temperatures | corrected | group_C, extraction, synthesis | C-04 | no |
| 6 | E-02 gap stated as about 0.05 V throughout | 0.03-0.05 V | group_E, synthesis | E-02 | no |
| 7 | D-01 said ref 36 gives a different formula, from its abstract only | narrowed | group_D, methods, synthesis | D-01 | no |
| 8 | Three source errors (section 1) | patched | group_B, methods, checklist, ref_4, ref_11, citations | B-04, D-01 | no |
| 9 | Two inexact quotations | corrected | synthesis | F-02, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the form that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (ref 29), which no verdict or finding rests on. Many confirmed sources were read as abstracts only, and the supplement was not available.
