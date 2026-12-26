# Verification log

Done in a fresh context: yes (separate agent, without the reasoning behind phases 0 to 6)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Furusaki et al. 1992 | metadata | could not open | none | stays unverified; used only as a checklist benchmark and a note in D-07 |
| C-010 | Beenakker 1992 (ref. 57) | metadata | could not open | none | entry added (it was cited but missing from the table); formula checked in C-004 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). Records of the nine entries first in the table matched the lookup, as did C-010. The quotations of the eight opened sources were found in the retrieved copies. C-006's quotation was replaced by one that states what the source is cited for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-10 | 432, 364, 261, 128 µV | same | 1.6×270, 1.3×280, 0.9×290, 0.4×320 | yes |
| B-11, B-14 | 10 of 14 at T ≥ 0.95, two 0.92, 0.83, 0.63 | same | count in Table S1 | yes |
| B-14, A-05 | 11 of 31 non-split-gate junctions failed | same | count of measured th and cl rows | yes |
| C-06 | GS/theory 0.59–0.63 | 0.59–0.64 | Fig. 3c re-read at 600 dpi; 2GN²/(2−GN)², e.g. 3.4e-3/5.65e-3 at GN = 0.101 | yes |
| C-05 | S7c below theory by up to about 2 | about 3.7 | GN 0.46, GS 0.048, theory 0.179 | no, corrected |
| B-02 | 0.17–18 K | same | ħI/2ek: 7 nA 0.17 K, 750 nA 17.9 K | yes |
| B-07 | 21 µm at 10 mK | same | ħvF/(2πkT), vF = 1.73e5 m/s | yes |
| B-01 | ℓ ≈ 13 µm | 13.3 µm | ħ kF μ/e | yes |
| B-04, B-06, F-02, C-03, B-13 | 0.40; 40–55; 0.29; 0.987; 362 Ω µm | same | as in the blocks | yes |
| C-11 | median 0.145 mV, 13 devices | about 0.145 mV | Fig. S5 re-read | yes |
| D-04 | steps about 5% of eΔ/ħ | 3–6% | 1.3/45, 2.5/45 | no, corrected |

## 3. Quotations

All 50 claim texts were matched by script against the paper's text, then with hyphenation and spacing removed. B-02 contained words from the neighbouring sentence ("across the device set") and E-02 omitted "the"; both were corrected in the registry and blocks. The others that the script reports as unmatched differ by symbols, line breaks or a page break. Other quotations from the paper in the review were not all matched one by one.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated to the blocks for B-01, B-14, C-05, C-06 and D-04.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-10 | No trend on the chip with most devices; one chip's series does not make the dependence systematic | yes | none: the fall of a factor 3.4 is monotonic and undiscussed, so reproducibility needs narrowing | none |
| B-14 | p. 3 says "most junctions"; low points are long junctions of a chip whose 0.59 µm junction gives 0.96 | partly | reply added to the block; confidence High to Medium; Major kept, as the abstract says "consistently" | none |
| C-05 | Agreement over four decades; Fig. S8d shows the result depends on how GN is defined | partly | answered with evidence; confidence High to Medium | none: the plotted 50 mT definition leaves the deficit |
| C-06 | GN taken at −0.5 mV puts much of D2 on the curve (Fig. S8d) | no, the block had dismissed S8 | answered in block and synthesis; confidence High to Medium; verdict kept, since the sentence cites Fig. 3c | none |
| D-04 | Steps do track modes, Fig. S9 discloses the illumination, and the text explains the small height | yes | confidence High to Medium; Major kept, as the abstract presents the steps as showing contact quality | none |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 judged Contradicted on a 16.1 µm junction that has Rn but no supercurrent data | narrower statement holds | group_B, synthesis, methods | B-01 | Contradicted to Partially Supported |
| 2 | S7c deficit given as up to about 2 | about 4 | group_C, synthesis | C-05 | no |
| 3 | Fig. S8d reply not addressed | added | group_C, synthesis, methods | C-05, C-06 | no |
| 4 | Step height given as about 5% of eΔ/ħ | 3–6% | group_D, synthesis | D-04 | no |
| 5 | A length mismatch (0.5 µm against 370 nm) was reported; 0.5 is the design name in Table S1, whose SEM length is 0.37 µm | removed | synthesis | D-04 | no |
| 6 | Claim texts of B-02 and E-02 not verbatim | corrected | registry, group_B, group_E | B-02, E-02 | no |
| 7 | Ref. 57 missing from the citations table | C-010 added | citations, ref_57, synthesis | C-03, C-05, C-06 | no |
| 8 | Summary omitted "in most devices" for the plateau range | added | synthesis | C-04 | no |
| 9 | Apparent interchange of the By and Bz labels in Fig. S11 not noted | noted | group_E, synthesis | E-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (checklist item P-15 benchmark; D-07 note that ref. 67 was not opened) and C-010 (the attribution of Eq. 1 to ref. 57; the formula itself is confirmed through C-004). No verdict of Contradicted rests on either.
