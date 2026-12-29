# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. C-001 is not in Crossref (the record lookup reports "not found"); its title and creators were confirmed through the Zenodo API and its files were read. C-009 to C-014 (paper references [2], [32]-[35], [37], named in passing) were added in this phase; their records match and their content was not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-008 (8 sources). Supporting quotation of C-006 replaced by one that states the orbital and hole-number dependence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-01: D4L file | FC = 0.9819 | 0.9819(11) | fit of a·pᴺ+b to mean of the 5 × 42 stored fractions; FC = (1+p)/2, p = 0.9638 | yes |
| E-01: D4L file settings | 2026-03-11; (0, 0, 20) mT; 98.62 MHz; 270 ns, amplitude 8; 5 × 600 | same | HDF5 attributes, array shapes, instrument snapshot and qubit settings | yes |
| I-1, E-02: field in the paper's frame | θ = 90.75°, ϕ = -30° (December); 90.0°, 0° (March) | same | magnet (9.99, 0.26, 17.33) and (0.01, 0.00, 20.00) mT through the record's "qd" frame rotation: x = Bz, y = -Bx, z = -By | yes |
| I-1, E-02: DC gates | not compared (draft) | 31 of 35 differ, maximum 311 mV (PN); seven December files identical | snapshot gate values, March against December | corrected |
| I-1, E-01: resonance frequencies | "probably D4L" from the SI 4.1 range (draft) | December: 64.1, 55.9, 85.2, 72.6 MHz (D3, D4, D3L, D4L) against 63.32, 54.49, 84.35, 72.58; D4L at March field: 52.2 and 69.7 MHz against 98.62 | least-squares fit of f = (µB/h)‖g·B‖ to the tracked points of gfit_V2x2.csv and gfit_pair_2026-03.csv | corrected |
| E-01: Table S3 fidelities | 99.47, 98.99, 99.72, 99.03% | 99.47, 98.99, 99.73, 99.04% | 1-(1-FC)/1.875 from the rounded FC of Fig. 3 | yes, to rounding |
| E-05: compiled gates | 2.000 X, about 1.84 Z per Clifford | 2.000 X, 1.84 Z per random Clifford (1.99 X, 1.83 Z counting recovery) | count over the four compiled sequences | yes |
| E-05: primitives | 3.125 and 2.2 | 3.125 and 2.208 | breadth-first search over the 24 single-qubit Cliffords | yes |
| I-3, D-04: HH-LH splitting | 64 and 25 meV | 63.9 and 25.0 meV | 0.376 eV·nm² × (21.85 − 4.85) / L² | yes |
| F-01, I-4: axis rotations | 68.0, 75.1, 70.2, 82.6° | same | differences of Δϕ in Table S9, modulo 180° | yes |
| D-03: anisotropy | 1.47, 1.95, 2.73, 2.86 | same | gy/gx from Fig. 3e | yes |
| F-05: β in plane | at most 39.5° | SI 6.3 states 6.8-39.5° (five holes) | read from text; β maps not recomputed | yes |

The E-02 and E-01 findings were re-derived from the files with scripts written in this phase. The authors' package was not installed or run.

## 3. Quotations

All 35 claim texts were matched against the paper's text: 31 exact. C-02, D-07, E-04 and F-01 were not found by the program (hyphenation, symbols or a page break); C-02, D-07 and F-01 match after removing spacing and punctuation, and E-04 was read in place (Sec. III, split across pp. 6-7). All four are verbatim. The quotations from SI 6.3 and reference [29] used by F-05 and G-01 were found as quoted.

## 4. Consistency

No claim's verdict, severity or confidence differed between its scrutiny block, the synthesis table and `claims.json` (built by `build_claims.py`).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Refit reproduces 0.982; a later cooldown is still D4L, and 99% holds | partly | text corrected: the file does not establish the dot; verdict and severity unchanged (headline claim survives for three sites) | — |
| E-02 | The sentence describes the intended protocol; a remount could explain the field direction | yes, after adding the gate-voltage difference | answered with evidence | — |
| E-03 | D3L exceeds D3 at matched conditions, and D4L T2* was measured at the stated setting | yes | none; the fidelity comparison still rests on one vertical pair | — |
| D-04 | The attribution is offered with a model, and SI 8 states it is underdetermined | yes | none; Sec. III and the Introduction draw on the attribution without that limit. Added that SI 8 imposes a lower dot at least as wide as the upper | — |
| D-07 | "Pointing to ... viable tools" is a suggestion | yes | none; neither variable is varied alone | — |
| F-05 | SI 6.3 states the spin-basis assumption, and 39.5° approaches 45° | yes | none; Secs. IV and V use the angle for hopping gates without the assumption | — |
| F-06 | A three-hole Rabi trace (Fig. S11e) and EDSR tracking show the spins are drivable; the 3-to-5-hole rotation recurs at a second DC point (SI 6.2); neighbours change little (Tables S7, S8) | no: the draft said no drive data exist | statement corrected; a headline claim that stands only in narrower form stays Major | — |
| G-01 | Ref. [29] is cited, and its bilayer operation was preliminary | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No ... drive data exist at three or five holes": Fig. S11e has a three-hole Rabi trace and the g-tensors come from EDSR | restated as no dephasing time or gate fidelity | group_F, synthesis | F-06 | no |
| 2 | The D4L run was called "probably D4L" from the SI 4.1 frequency range, and the result "a fidelity of about 99% for D4L" | dot and operating point not established; reviewer fits added | group_E, synthesis | E-01, E-03 | no |
| 3 | "Gate voltages could not be compared" | compared: 31 of 35 DC settings differ | group_E, synthesis, 05_methods | E-01, E-02 | no |
| 4 | "No shuttle steps" listed as a departure, though D4L is in the readout pair | removed | group_E | E-01 | no |
| 5 | Imposed size constraint on the lower dot not mentioned | added | group_D, synthesis | D-04 | no |
| 6 | SI 4.3's unshown ramp and field checks at (3,1), (5,1) not mentioned | added | group_B | B-04 | no |
| 7 | Sources named by paper reference number had no table entry | C-009 to C-014 added | citations.json, synthesis | B-01, C-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (correction notice on reference [2], background only); C-010 to C-013 (that Pauli spin blockade readout in planar dots is established, B-01); C-014 (that the shuttling protocol follows reference [37], C-01). No verdict or severity rests on them.
