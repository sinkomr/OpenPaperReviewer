# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Kuiri (2020) | abstract | error | unsupported | E-02 reworded: the abstract does not give the tanh fitting form; status corrected |
| C-014 | Sunshine and Ibers (1986) | metadata | could not open | - | kept as unverified; used for a year only |
| C-020 | Lüdecke et al. (2000) | none | could not open | - | added as unverified; no finding rests on it |

Valid: C-001 to C-009, C-011 to C-013, C-016 (13 sources; records looked up, quotations compared with the abstract or, for C-002, the arXiv text). Added in this phase and valid: C-017 (path-point coordinates), C-018 (ref. 39, quoted in E-03 without an entry), C-019 (ref. 2 record). `verify_citations.py`: 17 matches, 2 without identifier (C-017, C-020), no mismatch.

C-016 is valid only for the Raman-tensor description. Several sentences had attached it to "polarisation does not change a mode's self-energy", which the abstract does not say. That statement now stands as elementary lattice dynamics.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, I-1 | N3 λ ratio 4.2±0.6 | 4.21±0.60 | 10.44/2.48; relative errors 0.515/10.44 and 0.33/2.48 in quadrature | yes |
| E-04, I-1 | N6 λ ratio 2.9±0.7 | 2.85±0.69 | 5.25/1.84 | yes |
| E-06 | N3 δ ratio 3.0±1.4 | 2.96±1.42 | 0.29/0.098 | yes |
| E-06 | N6 0.64; N14, N16, N19 1.32, 1.21, 1.31 | same | 0.54/0.839; 1.83/1.388; 1.74/1.44; 6.72/5.137 | yes |
| D-06 | N6 HO at 300 K: 80.5 (δn form), 75.9 (1+2n) | 80.48, 75.92 | n = 1/(exp(1.4388 ω0/600)-1); tanh(1.4388 ω0/1200) | yes |
| D-06 | N14-N19 follow δn | VO: 181.5, 215.9, 275.3 cm-1, as plotted in Fig. S4c | ω0 - δn at 300 K | yes |
| E-02 | HO N3 48.0 at 3.5 K | 48.04 (δn), 47.94 (1+2n) | tabulated parameters | yes |
| A-06 | 2Δ/kBTc about 16; Δ/kBθD about 2.2 | 15.6; 2.27 | 82 meV/(0.08617×61); 41/(0.08617×210) | yes |
| C-01 | 18 Bu optical | 18 | ten 4i sites give 20Ag+10Au+10Bg+20Bu, minus Au+2Bu | yes |
| C-01 | density about 7.6 g/cm3 | 7.59 | 4×973.4 g/mol over 852.29 Å3 | yes |

Geometry behind B-05: with primitive vectors (a-b)/2, (a+b)/2, c, the conventional point (0,1,0) has primitive coordinates (-1/2,1/2,0), which is Y2 in the C-centred path convention [C-017]. Γ-Y2 therefore runs from 0 to 1 b*, and 0.483 b* lies where Fig. 3a has no imaginary branch. The reading holds. The authors' own path coordinates are not stated, so confidence stays Medium. The lowest-branch values quoted in the block (+10 to +20 cm-1 midway) were inaccurate and were corrected.

## 3. Quotations

All 48 claim texts were matched against `paper_raw.txt`: 43 exact. A-01, A-07, A-08, D-07 and F-05 were not found mechanically (line-break hyphen, symbols, interleaved reference numbers) and were checked by hand; all agree with the paper. None of them is Critical or Major. The C-002 quotation was found in `refs/watson.txt`.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table and issue headings were updated with the two severity changes; each Critical or Major claim has one issue heading.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 | "Nearly five-fold" for N3 is within 1.3 errors of 5 | partly | none: central values are 4.2 and 2.9, the abstract says "exceeding five", and HO/VO fits of one zone-centre Ag mode give no directional coupling | - |
| E-05 | E parallel to b and to c sample different directions of the crystal | yes, I-1 | none: both are backscattering from one face with the same phonon momentum; the Raman tensor changes intensity, and the background may change line shape, not the mode frequency | - |
| E-06 | δ is larger in VO for four of five modes | no | answered with evidence: N6 reverses; N14, N16, N19 agree within errors; δ belongs to the mode | - |
| F-01 | Orbital weight and atom-projected phonon DOS locate the channels | yes | none | - |
| F-02 | Zone folding and anomalies show strong coupling; ARPES finds no nesting at q | yes, I-3 | none | - |
| F-04 | The sentence says only "suggests" | yes | none: its sole support is the δ anisotropy of E-06 | - |
| F-06 | Phonon anomalies are spectroscopic evidence | yes | none: they do not show cooperation of two instabilities | - |
| B-05 | The path end is q_b = 0.5 | partly | answered with evidence (C-017) | - |
| E-02 | Fig. S3a labels the 48 cm-1 peak N3 and Fig. S4a shows a continuous ridge to 56 cm-1 | no, the block called it a peak beside N3 | answered with evidence: VO has no matching peak, so the two fits cannot be compared as one mode's frequency; wording corrected | - |
| E-10 | The single BWF line fits well | yes | answered with more evidence: Fig. S3a uses two peaks (N2, N3) in the same window | - |
| D-09 | Anomalies at Tc show coupling | yes | none | - |
| F-03 | More folded modes are seen for E parallel to b | yes | none: the observation stands, the explanation does not | - |
| D-03 | Diffraction shows fluctuations to about 200 K | yes | severity lowered, Major to Minor | Sec. 2.5, p. 8 gives the diffraction support; neither Abstract nor Conclusion rests on the Raman fluctuation claim, so every conclusion stands without it |
| A-05 | The same Introduction reports ARPES: no nesting at q, possible at 2q [20] | yes, I-6 (old) | severity lowered, Major to Minor; confidence High to Medium (abstract only) | Introduction, p. 2: the doubt about nesting at q rests independently on ref. 20; Abstract and Conclusion do not use ref. 27, so correcting the sentence leaves them as written. The mechanism claim is judged under F-02 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 severity and confidence | Minor, Medium; moved to minor points | group_A, synthesis | A-05 | no |
| 2 | D-03 offered the 274.25 cm-1 mode as explanation, though Table S1 assigns it to N19 | argument corrected; Minor; moved to minor points | group_D, synthesis | D-03 | no |
| 3 | E-02 and I-1 did not say the paper labels the 48 cm-1 peak N3 | rewritten; replacement peak marked as hypothesis | group_E, synthesis | E-02 | no |
| 4 | C-016 cited for a statement it does not contain | citation limited to the Raman tensor | group_E, synthesis, citations | E-02, E-04, E-06 | no |
| 5 | Tanh form attributed to ref. 48 | reworded | group_E, citations | E-02 | no |
| 6 | B-05 garbled Y1/Y2 sentence and wrong midway values | rewritten, C-017 added | group_B, synthesis | B-05 | no |
| 7 | E-06 and E-10 lacked evidence available in the paper | added | group_E, synthesis | E-06, E-10 | no |
| 8 | F-05 cited C-004 for a wave vector its abstract does not state | citation removed from the sentence | group_F | F-05 | no |
| 9 | Ref. 36 year stated without the 2002 online date | qualified | synthesis, 01, citations | - | no |
| 10 | Sources without table entries | C-017 to C-020 added | citations, synthesis | E-03, B-05 | no |

Final sweep: after corrections, no sentence in the phase files still attributes to a source what was found unsupported.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (publication year of ref. 36); C-020 (only the mention of an uncited diffraction study). No Contradicted verdict or Critical or Major finding rests on either.
