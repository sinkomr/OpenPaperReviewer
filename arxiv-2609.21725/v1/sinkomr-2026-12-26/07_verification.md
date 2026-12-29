# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source gave an error or could not be opened.

Valid: C-001 to C-015 and C-017 (16 sources; C-016 is not used anywhere). The record lookup matched all 16. C-005 first mismatched on year (chapter 1992, arXiv version 2005); the arXiv year was added to the reference and it then matched.

Content: the statements and numbers behind Critical and Major findings and behind Contradicted verdicts were compared with the text of C-001 to C-010. Abstracts of C-012 to C-015 and C-017 were read again through the OpenAlex API. C-011 was checked against its recorded quotation. C-014 and C-015 were listed as unverified in the draft although their abstracts had been opened and support the little the review says of them; they are now confirmed, and the paper's use of refs 12 and 33 remains unjudged.

## 2. Numbers

Pixel readings were repeated on the embedded rasters.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3, Fig. 2b strong peaks, odd d | 33.5, 33.9, 39.9, 35.7, 29.3 mV | same | e.g. d=13: 22.2 − (−11.3); d=19: 9.0 − (−26.7); axis 8.23 px/mV | yes; matches Fig. 2d within 0.3 |
| I-3, inner peaks, odd d | 27.7, 27.4, 34.1, 29.9, 22.8 mV | same | e.g. d=17: 26.1 − (−8.0); d=21: 2.6 − (−20.2); inner bumps visible on enlargement | yes |
| I-3, means | odd 28.4; even 28.3 (25.6 with d=22) | 28.38; 28.28; 25.58 | 141.9/5; 113.1/4; 127.9/5 | yes |
| I-2, Fig. 3a steps | 26.3–27.0 mV | 26.6, 26.5, 26.3, 26.5, 27.0 | differences of −72.5, −45.9, −19.4 and 13.6, 39.9, 66.4, 93.4 | yes |
| I-2, central pairs of Fig. 3a | inner 25.9; strong 33.0 mV | 25.9; 33.0 | 9.9 − (−16.0); 13.6 − (−19.4) | yes |
| D-02, Fig. S5a | step ≈ 45, central pair ≈ 51 mV | step 45.9 (45.3–47.1); central 52.8 mV | peaks at x = 420, 522, 641, 744, 847, 953 px; 2.2525 px/mV | central value no; corrected |
| I-1, tip gap | ≈ 1.5 meV | 1.55 meV | Fig. S3 peaks ±2.97 mV − 1.42; Josephson peak in Fig. S5c | yes |
| I-1, predicted splitting | 2.8–3.0 meV | 2.84 meV | 2 × min(1.55, 1.42), before any lever arm | yes, now "about" |
| F-01, β–β excess | 6.4 mV | 6.5 mV | 33.0 − 26.5 | corrected |
| I-2, vibration estimate | ħω ≈ 2.7 meV | 2.72 meV | ħ·√(100 N/m ÷ (17 × 3.44e-25 kg)) | yes |
| I-2, implied stiffness | ≈ 10⁷ N/m | 7.6e6 to 1.0e7 N/m | m ω² with ω = 27 meV/ħ and m = 4.5e-21 to 6e-21 kg | yes |
| I-5, critical fields | 1.2–5.2 T; 1.5 T at 15.9 nm radius | same | C-003 text (1.16 T at 55 nm, 5.2 T at 10 nm diameter); C-002 text | yes |
| B-10 (random) | ~18% | 18.8% | (3.2 − 2.6)/3.2 | yes |
| E-09 (random) | 0.278 and 0.277 eV | 0.278; 0.277 | means of the four spacings in Fig. 4d as recorded in Phase 0 | yes |
| E-07 (random) | ~9 and ~36 mV | 8–11; 36–38 mV | successive differences of the same values | yes |
| A-04 (random) | gaps at least ten times 1.42 meV | 14.8 / 1.42 = 10.4 | smallest shown gap | yes |
| I-3 (random) | 15 ML α–α ≈ 64 mV | 64.0 mV | 33.5 − (−30.5), Fig. 1c | yes |

## 3. Quotations

All 45 claim texts were matched mechanically: 42 exact, 3 as words only (A-06, B-07, E-04, each broken by a page number in the text extraction), 0 not found. The claim quotations in the scrutiny blocks of Critical findings match the registry.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks (45 claims, 0 problems). Verdicts, severities and confidences of C-04 and C-05 were changed in the blocks, the synthesis table and the headline table together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | α overtakes β on approach (Fig. 1e); a difference-gap feature should not outgrow the sum-gap peak | no | added to I-1, B-03 and F-01 as a weakness of the reviewer's hypothesis; rating kept, since it does not show that a mode exists | — |
| B-03 (Major) | as F-01; features at both polarities with negative dI/dV | partly, now yes | answered with evidence | — |
| F-03 (Critical) | the largest islands show Δε up to 0.99 meV; the claim says only "may" | yes: neither mode nor quench is shown | none | — |
| D-04 (Critical) | the spring constant is phenomenological and includes the tip (Supp. Note 2) | yes | answered: 10⁷ N/m is not physical and Pb phonons lie near 4 and 8 meV | — |
| D-02 (Major) | a plain staircase would put the strong pair across zero one step apart; it is 33.0 against 26.5 mV | no | stated in D-02 and I-2; verdict kept, because an added offset per side (tip gap, or the paper's 2ε) accounts for it | — |
| D-07 (Major) | the claim also names the voltage difference | yes | none | — |
| C-04 (was Critical) | even-layer strong peaks are the same process as β, so Fig. 2d compares like with like and the alternation is real | partly | verdict Unsupported → Partially Supported; severity Critical → Major | Fig. 2b and 2d (p. 14) with Fig. S5a (p. 25): the even-thickness 10 ML island has the same ~7 mV excess, so the strong-peak gap alternation survives. It survives only for that quantity, in one island per thickness |
| C-05 (was Critical) | the four largest gaps are all low-LDOS stacks | partly | verdict Unsupported → Partially Supported; severity Critical → Major | Fig. 2d (p. 14): d = 17, 19, 15, 13; same peak-assignment argument as C-04 |
| C-08 (Major) | ε = 0 is what is resolved in even layers | yes | added that Fig. S5a suggests the offset exists in an even layer | — |
| C-09 (Major) | the sentence says "suggests" | yes: no model or test | none | — |
| E-01 (Major) | two islands change by 0.6–1.0 meV | yes (narrowed form) | none | — |
| E-02 (Major) | these islands are thicker than those in the cited studies | yes (Alternatives); Medium confidence | none | — |
| E-04 (Major) | persistence at 2 T exceeds the Nb tip fields reported | yes, noted | none | — |
| E-05 (Major) | the two largest islands approach the gap scale | yes | none | — |
| F-02 (Major) | offered as a proposal | yes: nothing ranks the options | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The layer argument substituted α–α for odd d without weighing Fig. S5a, which indicates the even strong peaks are β-type | C-04 and C-05 narrowed; issue moved to Major and issues renumbered (staircase is now I-2, layer dependence I-3) | group_C, synthesis | C-04, C-05 | yes |
| 2 | Fig. S5a central pair given as 51 mV | 52.8 mV, step 45.9 mV | 00_extraction, group_D, synthesis | D-02, C-08 | no |
| 3 | Staircase account did not say the strong pair across zero is wider than the step | stated | group_D, synthesis | D-02, D-04 | no |
| 4 | Tip-gap hypothesis omitted α exceeding β at close approach | stated as a difficulty | group_B, group_F, synthesis | B-03, F-01 | no |
| 5 | Excess of β–β over the step given as 6.4 mV | 6.5 mV | group_F | F-01 | no |
| 6 | Methods topic said E_C uses different pairs for odd and even d as settled | reworded to the odd-d departure from the paper's definition | 05_methods | C-04 | no |
| 7 | Pb phonon energies not brought into the synthesis argument on the 27 meV | added with C-007 | synthesis | D-04 | no |
| 8 | C-014, C-015 marked unverified | confirmed (abstract) | synthesis, citations.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. Read as abstracts only: C-012, C-013, C-014, C-015, C-017. Preprints read in place of published versions are noted in `citations.json`.
