# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Siebenaller, PhD dissertation, Ohio State (2025) | none | could not open | none | keep as unverified; a second search did not find it; no Critical or Contradicted verdict rests on it |

Valid: C-001 to C-013 and C-016 (14 sources). Their records were confirmed by identifier lookup. Every recorded quotation was matched mechanically against the text fetched for this review. The passages from C-001, C-002, C-004, C-005, C-006, C-007, C-011 and C-013 were read again in context, because Major findings rest on them. Number C-015 was never used.

Context checks that changed wording: C-005 adds that the bulk and interface sinusoids differ by 90 degrees in phase, and that well-above-gap light gave a bulk response in BiFeO3; both are now stated. C-002 quotes a gap of about 2.2 to 2.3 eV, which favours the paper; now stated in B-02. C-004 gives "~2.7" eV for CuScP2S6 and the same 1:1:3 P2S5 flux route, as the review says.

## 2. Numbers

The axis calibration of the digitisation was checked against the tick marks of Figs. 2a, 3d and A5, and the script was run again with a second analysis.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-04: power minima | 0.44, 0.87, 2.2 mW at 1072, 1009, 937 nm | same | Fig. A5, log panel | yes |
| I-1: photon energies of minima | 1.156, 1.229, 1.323 eV | 1.157, 1.229, 1.323 | 1239.84/nm | yes |
| I-1: current at peaks | 0.95, 0.67, 1.6 pA | 0.95, 0.68, 1.64 | 1.96 x 0.48; 0.75 x 0.91; 0.57 x 2.88 | yes |
| I-1: current at power maxima | 1.7, 2.4 pA | 1.72, 2.38 | 0.34 x 5.07; 0.32 x 7.45 | yes |
| I-1: fit | I0 = 0.8 pA, R2 = 0.94 | 0.81 pA, 0.94 | PR = I0/P + b, b = 0.18 nA/W | yes |
| C-02: "hardly depends" on power | not supported | current rises about 2 to 3.5 times | direct fit I = a + bP: a = 0.63 ± 0.05 pA, b = 0.24 ± 0.01 nA/W; below 1.195 eV b = 0.14 ± 0.04 | no, corrected |
| C-04: peak 3 on its minimum | 1.312 against 1.323 eV | 11 meV, 8 nm apart | 1239.84/1.312 - 937 | wording corrected |
| C-05 | 171 meV, 1378 cm-1 | 170.8 meV, 1378 cm-1 | 2 x 85.4; x 8.0655 | yes |
| C-05: highest Raman mode | near 620 cm-1 (77 meV) | same | Fig. A1, axis to 700 cm-1 | yes |
| D-07: slopes at the top of the range | 0.44, 0.38 "through 0.5" | 0.46 ± 0.07, 0.42 ± 0.14 | log-log fit of points, 120-165 W/cm2 | no: compatible with 0.5; corrected |
| D-07: slopes over labelled square-root regions | 0.68 (0 deg) | 0.68 ± 0.02 (0 deg, 45-165), 0.68 ± 0.05 (90 deg, 80-165) | same; the paper's drawn lines average 0.69 and 0.74 | added |
| D-04 | 7.7e-9 electrons per photon | 7.65e-9 | 2.5e-9 x 3.06 | yes |
| D-01 | -0.3 pA at 3.88 eV | -0.32 pA | 5.7 nA/W x 57 uW | yes |
| A-07 | FWHM 4.0 nm | 4.0 nm | 2.355 x 1.70 | yes |
| A-08 | 8997 | 8997 | 5.83E-4/6.48E-8 | yes |

## 3. Quotations

All 38 claim texts were compared with the paper's text: 37 match exactly. B-01 joins two parts of one abstract sentence with an ellipsis; both parts are verbatim. C-01 is reported as not found by the script because the text extraction reads "twophoton" at a line break; the PDF has "two-photon". All other quotations of 12 characters or more in the phase files were matched against the paper and the sources. Two were not verbatim: "1PA and 2PA induced photocurrents" (A-05), now a paraphrase, and "dR/R" for "∆R/R" (B-03), now corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. After the changes below, verdict, severity and confidence agree in the blocks, the synthesis table and `claims.json`. D-03 (Unsupported) had disagreed in standard with D-08 (Partially Supported), since both say only "consistent with"; see section 5.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Peak 3 is not on its power minimum; the peaks are evenly spaced and fall in height like side bands; the text calls the origin undetermined. | yes, I-1. The power minima are nearly evenly spaced and fall in the same order, the third peak is on a low-power shoulder, and the recovered current has no maximum at any peak. The abstract and conclusions drop the caution. | answered with evidence; the 11 meV offset is now stated | — |
| C-02 | The current is larger where the power is larger, so it is light-driven. | no | verdict raised to Partially Supported, severity lowered to Minor | Sec. III.C, p. 4: "measurement of the entire lower band tail is not possible". The conclusions (p. 7) claim only 2PA photocurrent, which does not need the 1.15 eV point. |
| C-05 | The paper allows that the 1.15 eV feature may be one-photon, so the spacing would be 85 meV. | in the block: 85.4 meV is still above every mode shown | none | — |
| C-06 | It is offered only as a possibility. | no | severity lowered to Minor | Sec. III.C, p. 5: "may be a more likely explanation" and "cannot conclusively determine the exact origins of peaks 1-5". The 50 meV value is not used in the abstract or conclusions. |
| C-01 | The onset matches half the gap and the lamp spectrum shows no response below the gap. | yes, I-4: the lamp noise is about ten times the signal | none | — |
| D-03 | "Consistent with" claims only compatibility, and sign changes are known in shift-current materials. | in part | verdict raised to Partially Supported; severity stays Major, since the same mechanism is carried to the conclusions | Sec. III.D, p. 6: "further theoretical studies are required to clarify the precise origin" |
| D-04 | One Schottky contact cannot give both signs at similar strength. | yes: there are two, and the paper calls them "back-to-back" (p. 7) | quotation added | — |
| D-06 | Ref. [37] finds a bulk response for light well above the gap, as here. | no | answered with evidence: that was shown by measurement in BiFeO3, with absorption anisotropy, which is missing here | — |
| D-07 | The curves are linear at first and fit P^1/2 later. | in part | numbers corrected: about 0.7 over the labelled regions; verdict and severity stand | — |
| D-08, D-09 | Three strands agree, and the paper asks for further theory. | yes, I-2. All three share one untested alternative, and the title states shift current. "Equally expected" was too strong and is now "can also come from". | wording corrected | — |
| A-04, A-05 | Ref. [4] has the Cc refinement and may supersede ref. [3]. | yes, I-3 says so | none | — |
| B-02 | Three techniques agree, near the computed gap; the 2.7 eV value is later. | in part | support from ref. [2] added; the missing uncertainty and edge analysis remain | — |
| E-01 | The abstract speaks of a platform, not a finished device. | yes, I-6 | none | — |

Severity was re-rated on the rubric's tests for all of these; only C-02 and C-06 changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Current below 1.34 eV said to hardly depend on power | part of it follows the power, to about 1.19 eV | group_C, 05, 06 | C-02 | yes: Unsupported, Major to Partially Supported, Minor |
| 2 | Severity of a hedged value not used in the conclusions | Minor | group_C, 06 | C-06 | severity only |
| 3 | "Consistent with" judged by two standards | aligned with D-08 | group_D, 06 | D-03 | yes: Unsupported to Partially Supported |
| 4 | Slopes said to pass through 0.5 | re-derived with uncertainties | group_D, 06 | D-07 | no |
| 5 | Peak 3 said to fall on its power minimum | 11 meV offset stated | group_C, 06 | C-04 | no |
| 6 | Interface effects "equally expected" | "can also come from" | group_D, 06 | D-04, D-08 | no |
| 7 | Phase difference in ref. [37] omitted | added | group_D, 06 | D-06 | no |
| 8 | Gap value in ref. [2] omitted | added | group_B, 06, citations.json | B-02 | no |
| 9 | "Not sub-band gap" ignored the photon-energy reading | qualified | group_C, 06 | C-04 | no |
| 10 | Two quotations not verbatim | corrected | group_A, group_B | A-05, B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (ref. [4]). The review says only that it was not opened and may hold the Cc refinement (A-04) and the SHG pattern (D-11).
