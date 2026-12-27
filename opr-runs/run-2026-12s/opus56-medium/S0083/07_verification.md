# Verification log

Done in a fresh context: yes
Web access: yes (Crossref, Europe PMC, arXiv and nature.com)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Block et al., Sci. Adv. 5, eaav8965 (2019) | full_text | error | other: named as the nearest work to ref. 14, but C-014 is nearer | patched in place; the values taken from it (95 and 1.1 cm²/s) are right |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013 and C-014 (13 sources; C-014 was added in this phase). All records were matched in Crossref by the script (14 of 14).

References 14, 21 and 28 of the paper were searched again. Title searches in Crossref, arXiv and Europe PMC found none of them (the Crossref bibliographic search for ref. 28 failed once; an ACS Photonics search for its title gave no match). Journal listings confirm that the cited first pages are taken: Nature Nanotechnology 16, 630–643 (nucleic acid therapeutics); Nature Materials 19, 170–175 (spin galvanic effect); ACS Photonics 5, 3097–3106 (terahertz rotational spectroscopy). For ref. 14, the first author, journal, volume and year match a graphene paper at pages 1195–1200 [C-014], which the review had missed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, threshold in Fig. 1c | 0.50 | 0.50 | dashed line on the 600 dpi crop | yes |
| B-02, crossings at 0.707 | 3.2 and 5.1 GHz | 3.1–3.2 and about 5.1 GHz | read on the log axes of Fig. 1c | yes |
| B-02, half-amplitude points | 5.7 and 19.4 GHz | 5.68 and 19.41 GHz | √3/(2πτ), τ = 48.5 and 14.2 ps | yes |
| B-02, record length | "resolves only 6 GHz"; low points "come from padding" | not decisive; not known | cutting a 48.5 ps exponential at 150 ps moves its half-amplitude point only from 5.7 to 5.8 GHz; points about 0.7 GHz apart mean padding or a record of about 1.4 ns | no, corrected |
| B-02, effect of an offset (new) | 19.4 to 4.2 GHz | 4.23 GHz | transform of exp(−t/14.2 ps) + 0.1 over 150 ps | yes |
| C-01, C-02, Fig. 2c and 2d | 38–50 ps; 82 against 12 pA at 4 µm; 235, 225, 162, 35, 12, 12, −5 pA | same | read on 600 dpi renderings | yes |
| C-03, D needed | 440 and 1800 cm²/s | 444 and 1778 cm²/s | L²/2t, L = 2 and 4 µm, t = 45 ps | yes |
| C-03, paper's own D (new) | below 2.6, tenfold 26 cm²/s; 0.5 µm | 2.58; 25.8; 0.48 µm | μkT/e at 100 cm²/Vs; √(2Dt), t = 45 ps | yes |
| C-04, Fig. 3 amplitudes | 161 and 127 pA; 164 and 160 pA | same | read on the crop; 161/127 = 1.27 | yes |
| C-05, decay constants | about 39 and 20 ps | 39.0 and 20.0 ps | 50/ln(90/25); 50/ln(38/3.1) | yes |
| B-04, carrier density | about 10¹⁴ cm⁻² | 1.0–2.0 × 10¹⁴ cm⁻² | 12.5 pJ, 1.66 µm spot, 1.82 eV, 5–10% absorbed | yes |
| D-01, gap | 1.5 THz | 1.50 THz | 50 cm⁻¹ / 33.36 | yes |
| D-02, twice the top acoustic frequency | 480 cm⁻¹ | 480 cm⁻¹ | 2 × 240 cm⁻¹ (LA at M, C-004), above 402.7 and 423.9 cm⁻¹ | yes |
| D-04, Fig. 4a at 50 ps | 0.53, 0.36, 0.12 | 0.534, 0.361, 0.121 | digitized again | yes |
| D-04, free bi-exponential fits | slow 173, 91, 58; fast 23, 8, 12 ps | 173.1, 90.7, 58.5; 22.8, 8.1, 12.1 ps | least squares on the digitized traces | yes |
| D-04, fits with one constant fixed | partners 222, 130, 13.5 ps | 216, 127, 13.6 ps | least squares, rms residual about 0.01 | rounded in the text |
| D-05, Fig. 4c | 32, 45, 65; 29, 45, 70 ps | same | read on the crop | yes |
| D-08, ratios | 2.4 and 3.4 | 2.41 and 3.42 | 70/29; 48.5/14.2 | yes |

Individual constants from Fig. 4a are loosely determined: the 13 nm trace accepts any fixed value from 32 to 65 ps. The order of the traces and the conclusion of D-04 do not depend on this. Read as the slower constant, 32 ps cannot describe a 5 nm trace that is still at 0.29 at 148 ps; read as the faster one, 65 ps cannot describe a 30 nm trace that reaches 1/e at 17 ps.

## 3. Quotations

All 29 claim texts and all quotations from the paper in the phase files were matched against its text. The script did not find D-03 and E-01; both contain a hyphen at a line break and are verbatim when hyphens and spaces are ignored. C-04 is verbatim with a marked omission. Axis labels of Fig. 3e and 3f were checked on the image. Quotations from sources were matched against the fetched texts or abstracts.

## 4. Consistency

No verdict, severity or confidence differed between blocks and synthesis before this phase. `claims.json` was rebuilt from the registry and blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The slow photocurrent is linear in bias (Fig. 3f), and evaporation conditions are given. | yes, in A-01: that is a fitted photocurrent, not a contact test | none | — |
| A-02 | A 14 ps decay on the platform shows that the readout is fast. | yes, and credited; "intrinsic" still lacks a response function | none | — |
| B-02 | Half current is the −3 dB point in optical decibels. | yes, in B-02; the values still do not follow from the lifetimes and depend on the baseline | record-length argument replaced; severity kept, since "intrinsic" must be narrowed | — |
| B-04 | Cold diffusion takes hundreds of picoseconds over microns, so the extraction must be hot. | yes: recombination also ends a photocurrent | none | — |
| C-03 | Hot carriers move so fast that no delay is seen. | in part | answered with evidence: the paper's own mobility and tenfold gain give 0.5 µm in 45 ps | — |
| C-04 | Fig. 3e is flat within 6% over 21 biases. | yes: the fits drawn in Fig. 3a and 3c do not match it | none | — |
| C-05 | The fit at −0.3 V is poor, so 20 ps is not a real lifetime. | yes, in Alternatives | confidence lowered to Medium, since two fits without uncertainties carry the verdict; no lifetime against bias is shown anywhere | — |
| C-07 | The WSe2 device is only an example of a Schottky contact. | yes: the material changes with the contact | none | — |
| C-08 | Three independent observations agree, and the current is thermoelectric. | yes: a thermoelectric current needs no super-diffusion, and no spread is measured | none | — |
| C-09 | The signal exists at zero bias and keeps its sign. | yes, credited; a built-in field remains | none | — |
| C-10 | Fast hot-carrier spreading is established; ref. 14 may be a citation slip. | now yes: the closest record concerns graphene and gives no value for a TMDC | answered with evidence (C-014) | — |
| D-02 | A gap does slow some channels, and one mode has a calculated 38 ps lifetime. | yes, in D-02 | none | — |
| D-03 | Ref. 25 itself reports hot phonons. | yes: with them, cooling takes 0.6 ps | none | — |
| D-04 | τ(ph-ph) is one component of a bi-exponential fit, not the whole decay (p. 12). | yes: no single component gives 32, 45 and 65 ps | none | — |
| D-05 | Fig. 4c agrees within error bars at three thicknesses. | yes: the agreement rests on values that Fig. 4a does not give | none | — |
| D-06 | The link holds across thickness and material. | yes, in D-05 and D-08 | none | — |
| D-08 | The trend in MoSe2 has the predicted sign. | yes: metal and thickness also change, and no phonon data exist | none | — |
| E-01 | "Viable paradigm" is a modest phrase. | yes: the Discussion says "deterministically tailored" (p. 11), and the link it needs is not shown | none | — |

No verdict or severity was lowered. No passage of the paper answers a Critical or Major finding.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The nearest work to ref. 14 was said to be on gold; a closer record, on graphene, was missed. The comparison with gold alone understated known diffusivities. | C-014 added; text rewritten; the paper's own numbers used for the comparison | 01, 02, group_C, ref_14, review_sources, 06, citations.json | C-03, C-08, C-10 | no |
| 2 | The 6 GHz resolution argument was given weight it does not have, and padding was stated as fact | Replaced by the effect of a baseline offset; point spacing described | 00, group_B, 05, 06 | B-02 | no |
| 3 | Confidence in C-05 was High although the verdict rests on two fits without uncertainties | Medium; caveat added to I-5 | group_C, 06, claims.json | C-05 | no (confidence only) |
| 4 | C-010 was said to show a bias-independent term; its abstract does not | Statement reduced to what the abstract says | group_C | C-04 | no |
| 5 | "Average-power figure is missing", although the paper gives 1 mW (Fig. 1 caption) | Changed to average photocurrent | group_E | E-03 | no |
| 6 | Partner constants of the fixed fits were given too precisely | Rounded | group_D | D-04 | no |
| 7 | Decay into acoustic pairs was "found"; in C-003 it is a calculation | "calculated" | group_D | D-02 | no |
| 8 | The much longer lifetimes in C-002 (about 1 ns at 10 layers) were not mentioned | Difference and its likely reason (carrier density) stated | review_sources | D-04, D-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-006 as the nearest match to ref. 14, and no source marked nonexistent or unsupported in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003, C-005, C-010, C-012 and C-013 were confirmed from abstracts only.
