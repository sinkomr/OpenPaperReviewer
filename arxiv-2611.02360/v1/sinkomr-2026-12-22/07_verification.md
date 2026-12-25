# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Aoki et al., PRL 116, 037202 (2016) | full_text | error | unsupported | The review named "magnetization data" as added support for the transition; the paper finds no magnetization anomaly up to 33 T. Statement rewritten in D-06 and synthesis I-1; D-06 re-judged, verdict unchanged. |
| C-013 | Kuroda et al., Nat. Mater. 16, 1090 (2017) | metadata | could not open (not opened; known through ref. [19]) | — | stays unverified; no Critical or Major finding rests on it |
| C-014 | Shoenberg, Magnetic Oscillations in Metals (1984) | none | could not open | — | stays unverified; named only as a checklist benchmark |

Valid: C-001 to C-010, C-012 (11 sources). The record lookup matched all 13 entries with an identifier (C-011's title differs only by markup). Abstracts of C-001, C-005, C-008 and C-009 were re-read through OpenAlex; C-002, C-003, C-004, C-006, C-007, C-010 and C-012 were checked in the downloaded full texts; C-011 was downloaded from arXiv.

## 2. Numbers

`reanalysis/reanalysis.py.txt` was rerun and reproduced `output.txt` exactly before it was extended (correction 3). Calibration checks: the digitized Fig. 4(a) trace spans 1/B = 0.0244–0.1101 T⁻¹, matching the paper's 41.5 and 9.09 T limits; its window spectra match the inset; spectrogram amplitudes are of the order of the Fig. 4(b) colour scale (up to about a third higher by eye); the Fig. S4 effective field of about 9.5 T is consistent with the 7–17.5 T range (harmonic mean 10 T).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | record 0.0857 T⁻¹; a quarter of 0.0859 is 0.0215 | same | 0.1101 − 0.0244; 0.0859/4 | yes |
| D-05 | Fig. 4(b) limits imply a window of about 0.021 | 0.0104, 0.0108 | 0.0348 − 0.0244; 0.1101 − 0.0993 | yes (added) |
| D-04 | A345 0.16–0.53; 0.33 at 15–22 T; residual up by a few to 12 % | same | output.txt, windows below 0.045 and 0.045–0.067 | yes |
| D-04 | resolutions 64–86 T | 86, 64, 67 | 1/width | yes |
| C-01 | 37 %; 38, 3, 31, 17 T; mean 22 T; random 15 T | 37 %; same; 22.25; 14.9 | 34/92; Table I differences | yes |
| C-05 | 0.87, 1.9, 1.8, 3.6, 1.7, 1.9 | 0.87, 1.89, 1.82, 3.60, 1.71, 1.91 | m*/m_band from Table I | yes |
| C-03 | 804, 874, 998, 839 T | same | 2×402, 2×437, 2×499, 402+437 | yes |
| C-04 | mean mass 1.40 | 1.395 | (1.36+1.51+1.28+1.43)/4 | yes |
| A-04 | 1.21 µB | 1.210 | √(0.83² + 0.88²) | yes |

## 3. Quotations

All 33 claim texts were matched against `paper_raw.txt`: 32 exactly; D-03, split across pages by Fig. 4, was checked by hand and is verbatim. D-01 marks its omission with an ellipsis. Page locations were checked per PDF page: C-07 is on p. 2 (not p. 3) and D-06 to D-11 are on p. 5 (not p. 4). Corrected.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | A lost frequency plus a new one is the signature on which the CeIrIn5 study argues for a transition; Fig. 2 shows high-field changes at other angles; Fig. 4(c) has a feature at the same field | partly | answered with evidence (D-06, I-1): that study had more (mass of the new frequency, all orientations, thermopower and torque); Fig. 2 is not field-resolved; Fig. 4(c) is treated in D-08. Verdict and severity kept: no narrower form of a topology change is established | — |
| D-04 (Major) | Fig. 4(b) shows the δ ridge bending away and fading at the highest fields | yes | answered with evidence; kept. The paper's statement of disappearance must be narrowed to a loss of relative weight | — |
| C-01 (Major) | Assignments follow angle dependence, not nearest frequency; the text says "reasonably well" (p. 3) | yes; now said in I-3 | none; headline narrowed, so Major | — |
| C-05 (Major) | The body names γ, δ, ε, ζ (p. 2), so α is implicitly excluded | yes | none: the abstract states it for all effective masses, and a headline claim that holds only in narrower form is Major by the rubric | — |
| E-01 (Major) | "Confirm" refers to this compound's success | yes | none: the sentence is about functional antiferromagnetic materials generally | — |
| E-02 (Major) | D-01 and D-02 show the spectrum changes with field whether or not there is a Lifshitz transition | yes | none: the narrower form is stated; no transport property is shown to need it, and the claim extends beyond this compound | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | CeIrIn5 said to add magnetization support; it reports none | rewritten; C-011 corrected, full text; a null magnetization no longer implied to exclude a transition | group_D, 06, citations.json, ref_23 | D-06 | no |
| 2 | D-06 lacked the authors' best reply | added | group_D, 06 | D-06 | no |
| 3 | D-02 cited 0.030 and 0.043 T⁻¹ upper-branch checks that the script did not print | script extended, output regenerated; block states the measured values and the non-monotonic rise | reanalysis, group_D | D-02 | no |
| 4 | D-04 did not say the fits are poorly constrained, nor that weak weight near 350 T is present in the top-field windows | added | group_D, 06 | D-04, D-06 | no |
| 5 | D-05 rested on record length alone | added the check from the spectrogram limits | group_D | D-05 | no |
| 6 | blocked-by listed on claims that also fail on their own grounds | removed (depends_on kept) | group_D, group_E, claims.json | D-08, D-09, D-11, E-01, E-02 | no |
| 7 | Wrong page numbers | C-07 to p. 2; D-06 to D-11 and refs [21], [23] to p. 5; refs [17], [19] to p. 2 | 01, 02, 04, claims.json | as listed | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Mn3Sn factor of five, C-07, known only through ref. [19]); C-014 (checklist benchmark P-16 and P-20; no verdict rests on it). Refs. [12]–[14] were not opened (B-02, confidence Low).
