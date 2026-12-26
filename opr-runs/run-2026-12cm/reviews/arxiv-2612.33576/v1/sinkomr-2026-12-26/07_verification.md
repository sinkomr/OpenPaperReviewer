# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (some repository and publisher hosts blocked)

## 1. Sources

Record lookup (`verify_citations.py`): 14 of 14 identifiers in the draft table matched. C-015 was added afterwards from its OpenAlex record.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Athle et al. 2022, the paper's [10] | abstract | could not open | — | stays unverified; E-05 stays Cannot Evaluate |
| C-014 | Bakradze et al. 2011, the paper's [36] | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-013, C-015 (13 sources).

- C-001 (basis of several Major findings): full text re-read. Coverage of about three monolayers, 2.5 retained amido ligands per Hf, no adsorbed DMA at 280 °C and N 1s at 398.6 and 396.9 eV are all there.
- C-012: the recorded quotation (from the abstract) did not support the binding-energy statement of B-04. The open full text was read and a supporting passage recorded.
- C-002, C-004 to C-007, C-009 to C-011, C-013: recorded quotations or statements compared with the abstracts again. C-004 carries the Contradicted verdict on C-07: its full text was not reached, so the verdict rests on the abstract (Medium confidence).
- C-015 (the paper's [23]) was added: it is the authors' best support for the dimethylamine assignment and the draft had not used it.
- C-003: the quotation is in the accepted manuscript. The synthesis misplaced the study (see section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-10, I-1: O in the Zr layer | 1.6×10^16 and 1.1×10^16 O/cm2 | 1.59 and 1.12×10^16 | 5.68 × 28.7×10^-8 / 123.22 × 6.022×10^23 × 2; 5.0 × 23×10^-8 likewise | yes |
| B-10, I-1: O in TiO2 | about 6×10^15 per nm | 5.9-6.4×10^15 | 3.9-4.23 × 10^-7 / 79.87 × 6.022×10^23 × 2 | yes |
| B-10: shortfall at half removal | factor 2 to 3 | 1.9-2.7 | (1.1 to 1.6×10^16) / 6×10^15 | yes |
| B-07: monolayer of HfO2 | 3.3 Å; 7.7 Å is 2.3 monolayers; 2.1×10^15 Hf/cm2; 5 times the OH density | 3.31 Å; 2.33; 2.13×10^15; 4.8 | n = 9.68 / 210.49 × 6.022×10^23; n^(-1/3); n × 7.7×10^-8; / 4.45×10^14 | yes |
| B-06: rough thicknesses | TZ 14-26 Å; TH 2.5 Å | 13.7-25.5; 2.46 | 8.5 ln 5, 8.5 ln 20; 7.82 ln(1/0.73) | yes |
| B-11: cycle-3 Zr trace | about half the gain after the first pulse interval | 0.45 of 0.9-0.95 | read from Supp. Fig. 4a | yes |
| B-02: Zr trace in Fig. 1a | 0.55 rising to 0.9 | 0.55 to about 0.8 | re-read at 350 dpi | no, corrected |
| B-03: Hf trace in Fig. 1b | 0.6-0.7 rising to 0.95; "40% gain" | about 0.66 to 0.9; about a third | re-read at 350 dpi; 0.9/0.66 = 1.36 | no, corrected |
| E-04: Supp. Fig. 8b | 1.6 eV at 1.1 MV/cm | 1.6 eV at 1.0; 1.15-1.25 at 1.1-1.3 | re-read of the figure | no, corrected |
| E-02, I-6: leakage ratios | 6 at +5, 8 at -5 MV/cm | 6 and 7-9 | 5.5×10^-3 / 9×10^-4; 2.6×10^-4 / (3 to 3.5×10^-5) | yes; I-6 now says 6-8 |
| D-01, D-02: oxide fractions | about 97% and 67% | 97.5% and 66.5% | read from Fig. 4 | yes |
| C-08: exp(-0.09 eV / kT) | 0.11 | 0.110 | kT = 8.617×10^-5 × 473.15 = 0.0408 eV | yes |

## 3. Quotations

All 39 claim texts were compared with the paper's text: 34 matched exactly, F-01 matched as words only (spacing in "Hf0.5 Zr0.5 O2"), and B-07, B-10, E-05 and E-06 were not matched because page breaks or figures split them. Those five were checked by hand and are verbatim. Short quotations used in the defence pass and in Supp. Notes 3 and 5 were checked in the text.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and the built `claims.json` before the changes below. All changes were applied to all three.

## 5. Defence pass

Severities in the table are those after this pass.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The rate drops sharply; "saturates" is a loose word and nothing rests on it | no | severity lowered to Minor | Abstract and Conclusion (p. 8) claim extended or continued growth, not saturation; they stand with "slows" |
| B-03 | The first pulse carries most of the uptake | yes: the slow rise is what leaves self-limitation unshown (F-02) | none (Major) | — |
| B-06 | The large contrast between TZ and TH survives any model error | yes: contrast accepted, absolute values not | none (Major) | — |
| B-07 | Retained ligands thicken the layer [35] | yes: no expected value is given | none (Major) | — |
| B-10 | It is worded "likely", and Ti 2p shows oxygen leaving | yes: budget and third-cycle figure | none (Major) | — |
| B-11 | The cycle-3 rise resembles TDMAHf on TH, with no binding-energy shift | yes: the trace has no plateau | none (Major) | — |
| B-12 | Same preparation and temperatures; oxide remains in both runs | yes: dose, background and starting spectra are not controlled | none (Major) | — |
| C-01 | [20], [23] assign such species; the paper calls it unexpected (p. 5) | partly; [23] was missing | evidence added, severity lowered to Minor | p. 5 states the caveat; the Abstract speaks only of "reaction products", which stands whatever the species is |
| C-04 | "Ligand removal" means detachment from the metal; the products stay | no | verdict raised to Supported | p. 5: "detachment of the dimethylamido ligands from the metal"; weak amido signal in Fig. 3a |
| C-06 | Incorporation is only suggested ("may") | partly | answered with evidence (Supp. Fig. 4b); none (Major) | — |
| D-01 | The binding energy is the accepted ZrO2 value [25, 26] | yes: energy does not give O:Zr, and N is present | none (Major) | — |
| E-04 | 0.75 eV holds where most of the hysteresis was fitted | no: severity was not justified | severity lowered to Minor | p. 7 ("plausible") and Conclusion p. 8 ("may involve") do not need the exact value; 0.75-0.88 eV over 2-5 MV/cm (Supp. Fig. 8) |
| E-09 | Worded "may" and "potentially" | no | answered with evidence; none (Major) | — |
| F-01 | The two runs plainly differ | yes: accepted as observation | none (Major) | — |
| F-02 | It says "largely"; ligands are retained and removed by water | yes: no saturation test or expected value | none (Major) | — |
| F-03 | It is a statement of importance, not of mechanism | yes: no buried interface was examined | none (Major) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Ligand removal" read as nitrogen leaving the surface | Partially Supported, Major → Supported; added to what the paper establishes | group_C, synthesis | C-04 | yes |
| 2 | Severity of B-02 above what the rubric's test gives | Major → Minor | group_B, synthesis | B-02 | severity |
| 3 | Severity of C-01; [23] not considered | Major → Minor; C-015 added | group_C, synthesis, citations | C-01 | severity |
| 4 | Severity of E-04 | Major → Minor; issue I-7 moved to minor points | group_E, synthesis | E-04 | severity |
| 5 | C-06 did not use the paper's own evidence against burial | Supp. Fig. 4b argument added; C-05 given the matching caveat | group_C, synthesis (I-4) | C-05, C-06 | no |
| 6 | E-09 hedge not answered | defence added; alternation in the device films stated as a condition | group_E, synthesis | E-09 | no |
| 7 | Jones et al. called a study from the same beamline community; it was made at SOLEIL, not MAX IV | wording fixed | synthesis | B-12 | no |
| 8 | Figure readings for B-02, B-03, E-04 (section 2) | values corrected | group_B, group_E, extraction, synthesis | B-02, B-03, E-04 | no |
| 9 | Thickness uncertainty said to cover only the IMFP; the note says "primarily". 28.7 Å (note) and 28 Å (text) not distinguished | wording fixed, both values given | group_B, synthesis | B-06, B-10 | no |
| 10 | B-04 cited C-012 beyond its recorded quotation | full text read, quotation replaced | group_B, citations | B-04 | no |

No source was marked as an error. Final sweep: a search of the phase files found no remaining use of the old readings or of the misplaced beamline statement outside this log.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-008 ([10]), the trap energies in E-05 (Cannot Evaluate); C-014 ([36]), only the mention that the paper cites it for oxygen transport. The +0.93 and +0.09 eV values attributed to C-004 could not be checked, since only its abstract was read.
