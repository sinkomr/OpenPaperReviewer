# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Satchell et al., arXiv:2611.13157 | full_text | error | unsupported | Also used for magnet remanence mimicking a diode; the source concerns the sample's own remanence and self-field in Josephson junctions. Statements reworded; status corrected. |
| C-011 | Correction record for ref. 15 | metadata | could not open | — | kept, marked unverified |
| C-012 | Correction record for ref. 18 | metadata | could not open | — | kept, marked unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010 (9 sources). Record lookup: C-001 to C-010 match. Quotations were found in the downloaded texts; those of C-004 and C-005 were compared with the OpenAlex abstracts, which contain them. C-001 Eqs. (1)-(4) were read and agree with the field condition the review states. C-007 concerns a 14 T solenoid (note added).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | ΔIc = min(2j, δjc) | same | Ic+ = min(jc+δ-j, jc+j); Ic- = min(jc+δ+j, jc-j) = jc-j for j ≥ 0; difference = min(δ, 2j) | yes |
| C-04 | antisymmetry centre ≈ -4 Oe | -4 to -5 Oe | zero crossings in Fig. 2h read from the image | yes |
| D-01, D-04 | peak field ±8-10 kOe at ≤0.8 mA, tenfold span | ±5.3 kOe at 0.8 mA, ±7.8 kOe at 0.6 mA; about ±0.9 kOe at 6 mA | Fig. 3b peak positions; 7.8/0.9 ≈ 8.7 | no, corrected |
| G-01 (added here) | non-reversing 0.07 mA, reversing 1.12 mA | — | means of Fig. 5e: +1.19 and -1.05; (1.19-1.05)/2; (1.19+1.05)/2 | — |
| F-01 | about 40 % | 39 % | 12/31 mΩ, Fig. 5b and inset | yes |
| F-05 | read margin about 2 % | 1.8 % | (11.0-10.8)/11 | yes |
| C-06 | η(0°) = 5.7 % | 5.7 % | 1.2/(11.2+9.8) | yes |

## 3. Quotations

All 35 claim texts were matched mechanically: 29 exact, 2 as words only (B-01, G-01), 4 not found (A-02, E-02, G-02, G-03). B-01, A-02, E-02, G-02, G-03 and G-01 were compared by eye with the text extraction; the mismatches come from symbols and line breaks. The quoted conclusion sentence added to D-05 is on p. 18.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` was left after `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (was Major) | A field-free diode cannot be odd in H at fixed M; the paper gives the exact relation; the offset does not touch the field-free result | partly | severity lowered to Minor; verdict stays Contradicted | p. 13 (ΔIc(+H,+M) = -ΔIc(-H,-M)); p. 16, Fig. 5c,e. A rewording of one sentence on p. 6 leaves the conclusions standing |
| G-01 (was Major) | Current writing with no applied field reverses the diode symmetrically; a magnet remanence or trapped flux cannot follow the write current | partly (noted, not weighed) | verdict changed to Supported | Fig. 5c,e and p. 16; non-reversing part 0.07 mA of about 1.2 mA. Orientation control is in Fig. 2. Calibration and "precise" remain caveats |
| E-01 (was Major) | The CoPt stray field is the local field the formula needs; sign arguments hold for any nonzero value | no | severity lowered to Minor | pp. 13-14 (stray field controls vortex motion and breaks TRS). min(2 abs(j), δjc) with the sign of j keeps every orientation zero, sign change and M reversal |
| D-04 | Odd in H, confined to the transition, non-monotonic as for vortices | partly | answered with evidence; stays Major | — |
| D-05 | "Consistent with" is hedged; Fig. 2 gives the orientation dependence | partly | answered with evidence; stays Major (conclusions on p. 18 go further) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-01 did not weigh the symmetric reversal in Fig. 5e | Verdict Partially Supported/Major to Supported; block and synthesis rewritten | group_G, 05, 06, claims.json | G-01 | yes |
| 2 | C-04 severity overstated | Major to Minor | group_C, 06, claims.json | C-04 | severity only |
| 3 | E-01 severity overstated | Major to Minor | group_E, ref_29, 06, claims.json | E-01 | severity only |
| 4 | Second-harmonic peak fields misread | ±5-8 kOe at 0.6-0.8 mA; up to about eightfold | group_D, 06 | D-01, D-04 | no |
| 5 | C-006 used for magnet remanence | Reworded; marked corrected | 01, 05, 06, group_C, group_G, citations.json | C-04, G-01 | no |
| 6 | E-02 implied refs. 40-42 were all checked | Says only ref. 42 was opened | group_E | E-02 | no |
| 7 | Correction notices for refs. 15 and 18 had no table entry | Added as C-011, C-012, unverified | 01, 06, citations.json | none | no |
| 8 | Typo "about about" | Fixed | group_C | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012, the statement that refs. 15 and 18 carry corrections. No claim verdict rests on either.
