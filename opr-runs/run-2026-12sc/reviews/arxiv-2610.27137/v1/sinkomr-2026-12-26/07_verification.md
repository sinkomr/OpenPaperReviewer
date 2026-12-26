# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All eight DOI records match (`verify_citations.py`). The quoted passage of each of C-001 to C-007 was found in the arXiv text of the source.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Rosenthal et al. 2021 | full_text | error in one statement attached to it | unsupported | B-08 literature sentence rewritten; verdict unchanged |
| C-007 | Yan et al. 2016 | full_text | error in the location recorded in the note | other | Supplementary Note 12, not Note 10; note corrected |

Also: the B-06 block named Geerlings et al. without a citations entry. The source was opened (arXiv:1211.0491v2) and added as C-008.

Valid: C-002, C-003, C-004, C-005, C-006, C-008 (6 sources).

## 2. Numbers

Figure values behind the Major findings were checked against renderings of Figs. 1, 3, 4 and 5.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 prefactor | 11.0 | 11.00 | (0.11² + 0.240²)/(0.11 × 0.240²) | yes |
| C-09 floor | 2.8e-3 photons, 58 mK | 2.80e-3, 58.5 mK | 11.0 × 1.6e-3/(2π); hf/(k ln(1 + 1/n)) at 7.1717 GHz | yes |
| C-04 full/linear rate | 0.96, 0.74, 0.34, 0.21 at n = 0.1, 1, 10, 30 | 0.96, 0.74, 0.34, 0.21 | full expression (C-003, C-007) over linear, angular rates | yes |
| D-03 average | 32.6 dB, 28.9 to 34.7 | 32.6, 28.9 to 34.7 | 10 log10 of the 11 static/pulsed pairs | yes |
| D-02 slopes | 1.04, 0.54, 0.64 | 1.04, 0.54, 0.64 | least squares, dB of n per dB of power | yes |
| D-05 gap | 7 to 16 dB | 7 to 16 | 32 − 25 and 41 − 25 | yes |
| B-03 error ratio | about 5 | 5.2 | 0.93/0.18 | yes |
| C-05 | about 25 (linear, angular) | 23 to 32 | 145 to 200 divided by 2π; full expression gives 350 to 660 | yes |
| B-06 | 1.6 standard errors | 1.64 | 0.18/0.11 | yes |
| B-09 | 7.9 photons, 8e-6 | 7.94, 7.9e-6 | Bose-Einstein at 2.9 K, then −60 dB | yes |
| B-05 | 35, 31 mK | 35.4, 30.8 mK | hf/(k ln((1 − p)/p)) at 3.393 GHz | yes |
| new, C-04 | about 40 dB (33 to 47) | — | same 11 pairs, both converted with angular rates and the full expression | added in this phase |

## 3. Quotations

All 43 claim texts were matched against the paper text by `build_claims.py`. E-05 matches as words only and was checked by hand: correct. E-02 read "ferritebased", an artefact of text extraction at a line break; the paper has "ferrite-based". Corrected in the registry and block. The script cannot match the corrected form against the extraction used; it was found with `pdftotext -raw` and `-layout`.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The C-06 severity change was carried to the synthesis table. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | Fig. 6 ground-state histograms nearly overlap, both fidelities exceed 99%, and p. 3 and the conclusion claim only no degradation within sensitivity | partly | reply added to the block. Severity stays Major: the claim as worded ("unchanged") is a headline claim that holds only in narrower form | — |
| C-04 (Major) | Conclusions are worded in dephasing, not photons; only a noise floor is needed | yes, after adding the check | answered with evidence: the correct conversion moves the average to about 40 dB, which bears on the agreement with the on/off ratio | — |
| C-06 (Major) | The headline suppression is reached at low static powers, where the conversion is near linear | no | severity lowered to Minor | Abstract and conclusion (suppression of dephasing above 30 dB); Fig. 3b, equal rates at static −31 dBm and below; Fig. 3a. These do not use the high-power static points, and their effect on 32 dB is already rated under D-03 |
| D-03 (Major) | Only "more than 30 dB" is claimed, and every estimate meets it | yes, after adding the reply | none: 32 dB is the figure p. 4 sets against the on/off ratio, and it is not robust | — |
| D-05 (Major) | The text's 25 to 30 dB is only 2 to 7 dB below 32 dB | no | answered with evidence: Fig. 1c reads about 25 dB at the resonator, no uncertainties, Fig. 3a caption gives about 40 dB. A further hypothesis (reflecting boundary) added | — |
| E-01 (Major) | "Potential" claims only candidacy; during readout the signal must pass anyway | yes, in Topic 3.2 I-4 and the E-01 block | none | — |
| E-02 (Major) | A chip with no ferrite magnet evidently removes their footprint and fields | yes ("The device avoids ferrite magnets") | none: replacement, heat load and the switch's own shielding need are untested | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 compared the source's excess photons with this paper's sensitivity | sentence rewritten; C-001 marked corrected | group_B.md, citations.json | B-08 | no |
| 2 | Wrong supplementary note number for C-007 | Note 12 | citations.json | — | no |
| 3 | Geerlings et al. cited without an entry | C-008 added | group_B.md, citations.json, 06 | B-06 | no |
| 4 | E-04 did not say that the multiplexed signals were test bit streams, not qubit readout | block reworded | group_E.md | E-04 | no |
| 5 | Clerk and Utami Eqs. 45-46 described as low-occupation forms | described as coupling-ratio expansions | ref_C-003.md | — | no |
| 6 | E-02 quotation had lost a hyphen | "ferrite-based" | registry, group_E.md | E-02 | no |
| 7 | "Switch held open" was ambiguous (it meant transmitting) | "held transmitting" | 06 | D-04 | no |
| 8 | C-06 severity | Major to Minor | group_C.md, 06, claims.json | C-06 | severity only |
| 9 | Additions from the defence pass | replies and the 40 dB conversion check | group_B, group_C, group_D, 05, 06 | B-03, C-04, C-06, D-03, D-05 | no |

A two-line stray script (`mk.py`) with no review content was moved out of the output folder.

Final sweep: no source is marked as removed, and the two corrected statements were searched for and no longer appear in their old form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All sources were read as arXiv versions; published versions were not opened.
