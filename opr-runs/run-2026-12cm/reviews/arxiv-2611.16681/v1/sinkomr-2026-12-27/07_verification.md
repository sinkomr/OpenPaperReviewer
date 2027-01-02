# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error, and none that the review relies on could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (15 sources).

How checked: `verify_citations.py` found all 15 records matching (the titles of C-003, C-004, C-008 and C-012 carry markup in the record and were compared by hand). The recorded quotations of C-001 to C-004, C-006, C-007, C-009, C-010 and C-013 to C-015 were found in the downloaded texts. C-001, C-009 and C-010 were searched for the statements resting on them. The abstracts of C-011 and C-012 (behind E-03) were re-read. The quotations of C-005 and C-008 (abstract only, no Critical or Major finding) were accepted as recorded in Phase 4. C-010 carries a published correction notice; nothing rests on the corrected content.

References of the paper that were not opened (28, 37–40, 43, 58 and background entries) are named in the blocks as not opened; no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, C-03 | core about 0.65, bulk 0.1 at +80 meV | 0.52–0.66 against 0.07 | pixel reading of Fig. 4c | roughly; restated as about 0.6 against under 0.1 |
| I-2, C-03 (added) | core/bulk 0–0.1 eV integral 10–13 | 10.0, 11.1, 13 | trapezoid at 20 meV steps: cores 0.035, 0.038, 0.045; bulk 0.0035 (a.u. eV) | yes |
| C-03 (added) | cores 5–10 times bulk at 80 meV for wide-range normalisation | 4.8 and 10 | core/bulk at 80 meV about 8.2; integral ratio 1.7 (0 to 0.4 eV) and 0.8 (−0.4 to 0 eV) | yes (approximate) |
| I-3 (old), C-04 | 49 meV FWHM at 20 mV rms | 49.0 meV; 4.9 meV at 2 mV rms | √3 × √2 × V_rms | yes |
| C-04 | splitting about 6 meV, gap about 38 meV | 6, 38 | Fig. 5i: levels 4 and 10; continuum −12 and +26 meV | yes |
| A-02, I-6 (old) | 120° domains differ by 30° | 30° | 120 mod 90 = 30 | yes |
| A-02 | no boundary near 30° | labelled 3.8, 7.0, 18.5, 68.3 (= 21.7), 5, 4.8° | from Figs. 2e, 2f, 4a | yes |
| I-1, E-01 | b·M = 0 for edge, stack along c | 0 | M along c*, b = (a,0,0); source text of C-001 states the stacking direction is M | yes |
| A-06 (Contradicted) | 0.4 nm is 28% below c | 0.724 of c | 0.40 / 0.5526; c = 5.5258 Å found in the text of C-004 | yes |
| A-04 (random) | 3.8° panel spacing 3.6 nm; Eq. 1 gives 5.7–5.9 | 3.6; 5.7 (a = 0.377) to 5.9 (a = 0.39) | 67 px mean spacing, 55 px per 3 nm; a / (2 sin 1.9°) | yes |
| A-04 (random) | 7.0° panel spacing 2.8 nm | 2.8 | 52 px, 55 px per 3 nm | yes |
| C-07 (random) | 1.5 nm; ratios 1.5–1.8 | 1.51; 1.46–1.79 | 4 × 0.377; 2.2/1.51, 2.7/1.51 | yes |
| A-01 (random) | spacings 4.9 and 3.5 nm in Fig. 4a | 5.0 and 3.4 | 211 and 143 px, 85 px per 2 nm | yes, within ±0.3 |
| Minor, Fig. 5h (random) | jump about 0.85π | 0.86π | +0.43π to −0.43π | yes |

## 3. Quotations

All 37 claim texts were matched by `build_claims.py` against the paper text: 31 exact, 5 as words only (B-01, B-02, C-05, D-01, D-02; symbols or a page number in the text layer) and 1 not found (B-06). B-06 was checked by hand: it is verbatim on p. 8, split by the hyphenation "V-/shape" and a line break. Locations of the claims behind Critical and Major findings were checked against the printed page numbers; E-01 and A-08 are verbatim in the Abstract, and the further pages listed for them restate the claim in other words.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No disagreement between blocks, synthesis table and `claims.json` remains after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | A DFT-based model gives in-gap states at dislocation cores where the spectra change | yes | none; Critical kept | — |
| E-05 | The model has spin-resolved pairs, spin tests are deferred as future work, and screw dislocations in a stack along c do meet b·M = π | partly (screw point missing from the synthesis) | screw point added to I-1; Critical kept, since the attribution is stated as a conclusion despite the deferred tests and concerns cores modelled as edge dislocations | — |
| A-01 | Fig. S1 compares growth on SrTiO3(001) and (111) | yes (not available) | none | — |
| A-02 | Small-angle boundaries come from slight misalignment of islands | yes | none | — |
| A-08 | "Route" is a forward-looking statement about a demonstrated spontaneous network | yes | none; Major kept, since p. 4 asserts tunable densities and wafer-scale compatibility | — |
| C-03 | The sentence describes the 0.1 V maps; the Fig. 4c heights have another, unstated, setpoint | no | answered with evidence (rescaling and wide-range normalisation); confidence High → Medium; Contradicted and Major kept | — |
| D-02 | Introductory model framing; the Results compute 0D states and claim no measured 1D channel | no | severity Major → Minor | p. 10–12: the calculation "generates a 0D topological state" and the states are "localized at the dislocation cores". The measured and computed conclusions concern point states; the protected-mode conclusion is carried by E-05 |
| D-05 | Antiferromagnetic order keeps a combined time-reversal and translation symmetry | yes | none | — |
| E-02 | Strain varies between cores while spectra do not, and strain does not explain confinement | partly | answered in the block; Major kept | — |
| E-03 | Fig. S6 shows the same V shape at 5.2° and 68.3° | no | answered in the block; Major kept | — |
| E-04 | Screw and edge cores give similar V shapes | yes | none | — |
| C-04 | The statement is limited to the resolution of the measurement, and the maps used 2 mV | no | severity Major → Minor; reasoning corrected | p. 10 "within the energy resolution and dislocation spacing range investigated"; Fig. 4 caption (Vmod = 2.0 mV). Neither the Abstract nor the Conclusions rests on weak coupling |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 and its synthesis entry applied the 20 mV resolution without saying that Fig. 4d–i state 2.0 mV | Reasoning rewritten: the absence of any discrete level carries the verdict; 2 mV stated; moved from Major to the minor points; later Major headings renumbered | group_C, 06, 05 | C-04 | no; severity Major → Minor |
| 2 | C-03 did not test whether spectra and maps can be reconciled by the setpoint, nor answer the authors' reply | Rescaling of Fig. 4c added; defence added; "cores dark" figures restated | group_C, 06 | C-03 | no; confidence High → Medium |
| 3 | D-02 rated Major for introductory framing | Rated Minor; moved to the minor points | group_D, 06 | D-02 | no; severity Major → Minor |
| 4 | I-1 did not say that the b·M objection applies to edge but not screw dislocations | Sentence added | 06 | E-01, E-05 | no |
| 5 | E-02 and E-03 did not answer the authors' best replies | Sentences added | group_E | E-02, E-03 | no |
| 6 | "Modulation and setpoints not stated per figure" was too broad | Restricted to point and line spectra | 05, 06 | — | no |
| 7 | "6°" in A-02's synthesis entry could be read as a printed label | Said that the angles are the review's measurements, with the labels | 06 | A-02 | no |
| 8 | Verification line said partial although all 15 sources the review relies on are confirmed | Set to all | 06, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Four sources were read as abstracts only (C-005, C-008, C-011, C-012), and several as arXiv versions, as noted in `citations.json`. The benchmarks for checklist items P-11, P-12 and P-15 are the review's own derivations or judgement, not outside sources.
