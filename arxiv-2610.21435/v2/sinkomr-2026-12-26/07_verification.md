# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Lucas et al. 2024 | metadata | could not open | none | kept as unverified; no Major or Contradicted finding rests on it |
| C-008 | Wang et al. 2026 | metadata | could not open | none | kept as unverified; E-03 rests on C-002 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-009, C-010, C-011 (9 sources).

The record lookup matched 10 of 11 entries. C-010 differed only in year (arXiv 2025, journal 2026 as the paper prints it); the reference text now states both. For C-001 to C-004 and C-009 to C-011 the recorded quotation was matched mechanically against the text of the preprint. C-005 and C-006 are abstract-only; their quotations were not fetched again, as no Major or Contradicted finding rests on them. No Major or Contradicted finding rests on any outside source. For C-007 and C-008 the open-copy search was run: OpenAlex lists publisher PDFs, which returned HTTP 503; arXiv title search gave no candidate.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | fr change +0.54, t = 4.0, p ≈ 0.01 | 0.538, sd 0.327, t = 4.04, p = 0.0099 | paired differences of Table A1(a): .24, .05, .81, .74, .84, .55; 5 d.o.f. | yes |
| C-04, I-1 | fq change +0.87, t = 5.8, p ≈ 0.002 | 0.872, t = 5.78, p = 0.0022 | 1.57, .98, .72, .74, .56, .66 | yes |
| C-05 | 6/6 fq and 5/6 fr above 0.2; 1/6 Ec above 1.1; mean Ec 0.33 | same | per-qubit 3D minus 2D | yes |
| C-06, C-08 | Si-facing fq shift +2.5 to +3.1, mean +2.9 | 2.50 to 3.14, mean 2.88 | Table A1(b) | yes (values are changes in error, not in frequency; wording fixed) |
| C-02 | 0.26 % at 0.2 µm | 0.26 | 2.6 × 0.2/2 | yes |
| F-03, I-3 | Q 4.6×10⁶ vs 3.7×10⁶, p ≈ 0.08 | 4.61 vs 3.74, ratio 1.23, p = 0.078 | 2πfT1 per qubit at 4.4 and 3.75 GHz, Welch; at 4.5 GHz: 4.71, ratio 1.26, p = 0.059 | yes, for 4.4 GHz (synthesis now says so) |
| B-07 | ratio 10.4, about ±5 | 10.4 (printed means); ±4 to ±5 | standard errors of 2 and 4 read points | yes |
| B-12 | 95 nm rms from tilt, bow about 125 nm | 95, 126 | 23 µrad × 14.3 mm/√12; √(158² − 95²) | yes |
| B-13 | 89 MPa, 228 nm, 240 nm | 88.9, 228, 240 | 16 N/0.18 mm²; × 10.28 µm/4 GPa | yes |
| D-02 | 0.375 and 4.66 nΩ | 0.375, 4.66 | 1.43 and 17.77 µΩ / 3810 | yes |
| E-08 | δIn from 0.15 to 1.15 ×10⁻⁷ leaving one out | 0.15 to 1.16 | least-squares refit with the x values of E-07 | yes |

## 3. Quotations

All 43 claim texts were run through the claim check against the non-layout text: 30 matched exactly, 3 as words only, 10 were not found. The Major and Contradicted claims among the unmatched ones (B-09, C-02) and the others (B-01, B-02, B-04, B-05, B-07, C-08, E-04, E-06) were checked by hand against the layout text and page 3; all are present, the differences being symbols, hyphenation and column breaks. Quotations inside the F-03 and G-01 blocks were also found. The numbers in B-12, E-01 and E-07 agree with the text.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. B-02 pointed to a claim B-14 that does not exist (now B-13).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Contradicted, Major) | The shift is under 1 %, within qubit-to-qubit spread, and errors are no worse | yes; the pairing removes the spread. Added that 0.54 is not below the 0.34 spread | none; severity Major on re-rating | — |
| C-05 (Contradicted, Major) | "Limit" is loose; changes are about 1 % or less | yes: the only limits in Sec. IV are 0.2 % and 1.1 %; even mean changes 0.54 and 0.87 exceed 0.2 % | none; Major on re-rating | — |
| C-06 (Partially Supported, Major) | Errors after bonding are no larger than before, so nothing unwanted occurs | yes, that is the narrower form stated | none; Major on re-rating (Sec. IV conclusion must be narrowed) | — |
| C-02 (Contradicted, Minor) | 0.2 µm is end to end, so deviation from the mean is ±0.1 µm | no | answered with evidence | Sec. IV counts spacing as deviation above the 10 µm target |
| B-09 (Unsupported, Major) | A repeat at the same orientation would reproduce the tool tilt, so rotation must be the cause; azimuth clustering shows a systematic tilt | partly | answered with evidence: no repeat tested and Sec. III names other causes of under-compression; Major on re-rating | — |
| F-03 (Partially Supported, Major) | The claim is limited to "within the sensitivity of the present measurements"; T1 values agree | yes: no sensitivity or reference frequency is given, and the Abstract and Sec. VI drop the qualifier | kept; description of the reference corrected | — |
| G-01 (Partially Supported, Major) | Eight low-tilt assemblies and long T1 show a working route | yes; follows from F-03 and the lack of yield data; headline rule gives Major | none | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Changes in error against simulation were described as changes in qubit frequency (the frequencies differ by design between the two geometries) | Reworded as changes in error, in percentage points | 06_synthesis.md, group_C.md | C-05, C-06, C-08 | no |
| 2 | Planar coherence reference said to be unclear as to identity; Sec. VI indicates a separate sample | Stated so, with the inference made conditional on its design; App. G before/after wording adjusted | 06_synthesis.md, group_F.md | F-03 | no |
| 3 | Norris bonding force given as 200 N; the source gives 10-40 N/mm² of indium, with 200 N used to size the spacers | Corrected | 06_synthesis.md, group_B.md, ref_12.md | B-03 | no |
| 4 | Reference to a nonexistent claim B-14 | B-13 | group_B.md | B-02 | no |
| 5 | Indium transition temperature compared from recall without saying so | Marked as recall | group_D.md | D-01 | no |
| 6 | C-010 year differed from the arXiv record | Both versions and years stated | citations.json | E-07 | no |
| 7 | C-007, C-008 open-copy search incomplete | Search run and recorded | citations.json, ref_8.md, ref_40.md, 06_synthesis.md | D-03, E-03 | no |
| 8 | B-12 listed as "established" with no note that no data are shown | Note added in the headline table | 06_synthesis.md | B-12 | no |
| 9 | Defence-pass replies not addressed (see section 5) | Added | group_B.md, group_C.md | B-09, C-02, C-04 | no |

Final sweep: no source was marked as an error, so none remains in use. A search of the phase files found no remaining "B-14" or "200 N against 16 N".

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Lucas), cited by the paper in App. D for previously reported critical currents (D-03 notes it was not opened); C-008 (Wang), cited by the paper for control-chip Q (E-03, which rests on C-002).
