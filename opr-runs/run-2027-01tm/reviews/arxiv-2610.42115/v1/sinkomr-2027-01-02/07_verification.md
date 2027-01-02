# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-014 (14 sources). Records of all 14 match their identifiers (record lookup). The quotations of C-001 to C-009 were matched against the downloaded copies (C-002 by eye, because a formula splits the word "magnitude"; C-005 against the published full text). C-010 to C-014 are refs. 12 and 40-43, which F-04 mentioned without having opened them; they were downloaded as preprints in this phase, and the DOI of ref. 43 was found by a web search. Ref. 34's correction was not read (C-008). The text of refs. 11, 23, 25, 28 and 30 is not relied on for any verdict other than as the paper's own citations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1, Topic 4: C_Lambda at 1.0e8 V/m, Lambda = 0.01, 0.015, 0.02, 0.0235 1/A | 0.17, 0.68, 1.66, 2.15 | 0.17, 0.68, 1.66, 2.15 | Independent code: tight binding of Eq. (1), t0 = 3.09 eV, a = 1.42 A, harmonics -8..8, plaquette sum over discs around K and K' | yes |
| Topic 4: the rows for 1e7 and 5.9e7 V/m | as tabulated | same to 0.01 | same code | yes |
| E-03, I-1: mass scale and resonance momentum | "0.022 equals 0.0235" | 0.016 (exact K gap) to 0.022 (Eq. 2); resonance 0.0236 | 0.108 eV and 0.146 eV over hbar v_F = 6.58 eV A; 0.155 eV over 6.58 eV A | wording corrected |
| E-05, I-1: gap marked in Fig. 5b | about 0.09 eV, about 0.6e8 V/m | 0.088 eV; 0.60e8 V/m | image: markers at +/-0.044 eV; g^2 = ((0.31+0.09)^2 - 0.31^2)/4, E0 = g x 0.31 / 6.58e-10 | yes |
| E-03: Extended Data Fig. 1 | plateau at 1, then 3, weak field | same | page 29 image and caption | yes |
| C-08, I-2: paper's own fit | -0.10, +0.106 eV | -0.101, +0.105 eV | six-Lorentzian fit to the traced curve of Fig. 3h | yes |
| C-08, I-2: refit, six Lorentzians | 0.23 (0.23-0.31) eV | 0.27 (0.20-0.32) eV on the data points; 0.21 (0.21-0.31) eV on the Fig. 3f line | Topic 3 | partly; replaced |
| C-08, I-2: five; four Gaussians; four Lorentzians | 0.30; 0.375; 0.37 eV | 0.28; 0.37-0.375; 0.37-0.375 eV | Topic 3 | yes within 0.02 |
| C-08: four Lorentzians "fit clearly worse"; other three within 3 AICc units | as stated | on the data points all five models lie within 6 units; on the Fig. 3f line the ordering differs | Topic 3 | no; replaced |
| B-03: vacuum field; circular amplitude | 7.5e8; 5.3e8 V/m | 7.49e8; 5.29e8 V/m | sqrt(2 x 90 / 121e-15 x 376.7); divided by sqrt 2 | yes |
| B-03: transmission needed; field with 0.38 | 0.13-0.19; 2.0-2.8e8 V/m | 0.133-0.189; 2.01-2.84e8 | 1.0e8 over each amplitude; 0.38 times each | yes |
| B-03: predicted gap at 2.0e8 V/m; field matching 0.203 eV | 0.59 eV; 0.96e8 V/m | 0.594 eV; 0.963e8 V/m | exact K-point formula | yes |
| C-09, E-01: exact gap at K; Eq. (2) | 0.216; 0.291 eV, about 35% high | 0.2156; 0.291; 35% | sqrt(0.31^2 + 4 x 0.2123^2) - 0.31; 2 x 0.685^2 x 0.31 | yes |
| D-04: gap at 10 mJ/cm2 | about 0.23 eV | 0.234 eV | field times sqrt(10/9) | yes |
| B-04: cross-correlation | 138 fs | 137.9 fs | sqrt(121^2 + 66^2) | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text by program: 31 exact. B-01 and E-02 run across page breaks and were read by eye; both are verbatim. Other quoted strings in the phase files were matched the same way; the misses were page breaks, a formula break and symbol substitutions, checked by eye. B-01's location was corrected from p. 7 to pp. 6-7.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json`, before or after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | For off-resonant light any gap at the Dirac point gives a non-zero Chern number, so a circular-only gap implies topology; theory is given later | partly | answered with evidence: the drive is not off-resonant; calculation at the stated field (E-03) | — |
| B-03 | The field follows ref. 29's procedure with this substrate's factor, and the simulation at that field reproduces the gap; no result depends on the exact value | partly | severity lowered, Major to Minor (verdict unchanged). The finding calls for the substrate and factor to be stated; every conclusion stands as written | Fig. 3b,d and p. 9 (simulated gap at 1.0e8 V/m matches the data); Fig. 4 and Fig. 2k (existence, polarization and timing do not use the field) |
| C-08 | Floquet theory fixes six levels (p. 16) and predicts 0.216 eV | yes, in I-2 | none: that assumption makes the value conditional on the theory, and six-peak solutions alone still span 0.20-0.32 eV | — |
| E-03 | The caption says the field is weak; low-energy topology is unaffected by higher-order resonances (p. 19) | partly | answered with evidence: at the stated field the first-order resonance overlaps the mass region. The caption's caveat is ignored by the conclusions on p. 14, so it stays Major | — |
| E-05, E-06 | Same as E-03; the gap at K never closes as the field grows, so its mass has the Haldane sign | yes, in I-1 ("not trivial", weak-drive expectation stated) | none: the abstract and p. 14 claim a Chern topology that the model does not give as 1 at this drive | — |
| F-01, F-02 | "Chern state" refers to the Haldane-mass state expected by theory; p. 19 notes that occupation is partial and response not quantized | yes | none: the wording on pp. 6 and 14 is of creation, and no topological quantity is measured | — |
| F-03 | A "route" is a prospect, and symmetry control is shown | yes | none: the sentence says the results establish the route for topology too | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refit numbers came from one trace of a line; the model ranking was stated more firmly than it holds | Redone on the plotted data points; numbers, table and wording replaced | 03/group_C, 05, 06, claims.json | C-08, C-07 | no |
| 2 | B-03 rated Major | Minor, moved to section 4 of the synthesis | 03/group_B, 05, 06, claims.json | B-03 | no (severity only) |
| 3 | B-03 summary implied that only an unusual substrate gives the stated field; a metal would give a low factor | Reworded | 03/group_B, claims.json | B-03 | no |
| 4 | Mass scale said to "equal" the resonance momentum | "Comparable", with both estimates | 03/group_E, 06 | E-03 | no |
| 5 | F-04 rested on sources not opened, while the run was recorded as all verified | Refs. 12, 40-43 opened and added; confidence Low to Medium; note that the ref. 43 preprint does not discuss time-reversal breaking | 03/group_F, 06, citations.json, claims.json | F-04 | no |
| 6 | Synthesis section 6 listed ref. 20 as supporting, against its "Supports in part" | Corrected | 06 | none | no |
| 7 | McIver field given as 4e7 V/m without saying it is the free-space value | Added the 2.6e7 V/m at-sample value | 04/ref_33 | none | no |
| 8 | A-04 and I-1 did not state the authors' strongest reply | Added, with the answer | 03/group_A, 06, citations.json, claims.json | A-04, E-03 | no |
| 9 | B-01 location | pp. 6-7 | 02, 03/group_B, claims.json | B-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened where `citations.json` says a preprint was read; the correction to ref. 34 was not read.
