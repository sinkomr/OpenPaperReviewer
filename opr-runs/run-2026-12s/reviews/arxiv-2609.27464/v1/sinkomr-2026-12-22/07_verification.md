# Verification log

Done in a fresh context: yes (separate agent with the phase files and the review folder, without the reasoning behind the review; same model as the review)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | DOI record given for ref. 19 | metadata | record only | — | kept as unverified; no verdict rests on it |
| C-015 | Shklovskii and Efros 1984, book record | metadata | could not open (book not opened) | — | entry added; it was named in `04_references/ref_19.md` without one |

Valid: C-001 to C-013 (13 sources). Records of C-001 and C-003 to C-014 matched by `verify_citations.py`; the arXiv record lookup for C-002 returned HTTP 429, so its title and authors were confirmed from the PDF, and the authors were added to its reference. Sources reopened in this phase: C-001, C-003, C-005, C-007 (abstracts), C-002 and C-013 (full-text passages). For the others the recorded quotation was compared with the statement attached to it. C-013's argument starts from high mobilities in IGZO; the review's wording of it was narrowed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, 14 T In2O3, Fig. 5a vs Fig. 4 | diff 0.035-0.09 | 0.03-0.09 | pixel reading: -0.8 V -0.175/-0.215; -0.9 -0.14/-0.17; -1.0 -0.075/-0.12; -1.1 0.005/-0.045; -1.2 0.08/0.04; -1.3 0.17/0.12; -1.4 0.21/0.12; -1.5 0.085/0.045 | yes (range widened slightly) |
| C-07, IZO Fig. 5b vs Fig. 4g | sign differs at -1.2 to -1.4 V | yes at the stated labels | Fig. 4g -1.70 to -1.50 V: 1.88, 1.48, 1.00, 0.61, 0.35, 0.16; Fig. 5b "-1.7" to "-1.2": 1.91, 1.50, 1.02, 0.64, 0.33, 0.13 | numbers yes; reading changed to wrong labels |
| C-07, IZO region I | not stated | agrees | -2.0, -1.9, -1.8 V: Fig. 5b 0.25, 0.82, 1.84; Fig. 4f about 0.2, 0.8, 1.8 | added |
| C-08, eq. 6, IZO peak | about 1e3 | 1.07e3 | DOS = 7.4e17 m^-2 / 1.6e-19 J; T0 = 14/(kB DOS a^2) = 15 K; 5/2016 (qBa^2/hbar)^2 = 233; x (15/2)^0.75 | yes |
| C-08, eq. 6, In2O3 peak | about 90 | 85 | T0 = 3.9e5 K; 0.0091 x (1.96e5)^0.75 | yes, written as 85 |
| C-08, magnetic length, rc/a | 6.9 nm, about 1 | 6.86 nm, 0.98 | sqrt(hbar/qB); 0.5 (15.2/2)^(1/3) | yes |
| C-09/C-10 ratios | 160, 46, 2-270 | 160, 46, about 3-300 | 7.5e13/4.7e11; 9.2e12/2.0e11; Fig. 5c,d at -0.55, -0.2, -0.33 eV | fixed-energy range corrected |
| C-11 charge balance | 1.4-1.6 V vs 0.8 V | same | 9.2e12/(0.85 to 1.0e13 per V) = 0.92-1.08 V, plus 0.48 V | yes; trapped charge alone exceeds 0.8 V |
| C-11 peak slope and widths | 8-10; about 2.3 | 8.5; 2.4 | 1 + q g/Cox; 0.24 V / 0.10 eV | yes |
| B-10 mobility ratio | 0.39 (0.31-0.49) | 0.41 | nFree 2.65, nLoc 0.92, nHall 3.27 in eq. 1 | yes |

## 3. Quotations

All 39 claim texts were matched against `paper.txt` by `build_claims.py`: 38 exact. D-04 was not matched because of the subscript in "VDD" and agrees with the Abstract on reading.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the corrections; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 | The IZO mismatch is a legend error: the plotted points are measured curves and the fits follow them | no | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major), confidence High to Medium | Fig. 4g (p. 20), curves -1.50 to -1.70 V, and Fig. 4f coincide with the Fig. 5b points at high field; the model's ability to follow these MR shapes therefore survives. In2O3 offsets and the labels still need correction |
| C-08 | Eqs. 3 and 6 are misprints; Fig. 5a,b shows the fits work | partly | answered with evidence (for IZO the eq. 6 factor before T0/T is already 230; no other expression or validation is given); blocked-by C-07 removed because C-08 fails on its own | — |
| C-09 | The ordering IZO above In2O3 is robust even if absolute values are not | partly | severity kept: no independent measurement supports a ratio or ordering of DOS; confidence High to Medium | — |
| C-14 | A much larger positive MR in IZO implies a larger radius | no | severity kept: that ordering depends on the unvalidated model and DOS; confidence High to Medium | — |
| C-03 | Only the high-field positive part is meant as the signature | yes | none | — |
| C-04 | The claim concerns the 2 K measurements | yes: the sentence is general and the narrower form is stated | none | — |
| C-06 | Typographical errors only | yes, as an alternative | none: the paper gives no way to tell | — |
| C-10 | "Total" means the peak value (ratio 160) | yes | none | — |
| C-11 | Cox or n0 differ from this review's estimate | yes | answered with evidence: Cox would need to be about 3 times larger | — |
| C-15 | Ref. 23 is cited only for extended states in amorphous oxides | yes | none | — |
| B-10 | The paper calls the DOS approximate | yes | none | — |
| D-02 | The DOS difference is large enough to dominate other factors | yes | none | — |
| D-04 | A narrower VTR permits a lower VDD | yes: narrower form stated | none | — |
| D-05 | The device pair differs as expected from disorder | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The IZO mismatch was presented as fitted data differing from raw data, without noting that Fig. 5b points match Fig. 4g curves at other voltages, or that region I agrees | C-07 rewritten; synthesis I-1/I-2 reordered; summary revised | group_C, synthesis, 05_methods, claims.json | C-07, C-08 | C-07: Contradicted/Critical/High to Partially Supported/Major/Medium |
| 2 | C-08 was blocked by C-07 and leaned on the data mismatch | Rests on eqs. 3, 6, parameter values and charge balance | group_C, claims.json | C-08 | no |
| 3 | Fixed-energy DOS ratio 2-270 | about 3-300 | group_C, synthesis | C-09 | no; confidence to Medium |
| 4 | C-14 confidence | High to Medium | group_C, synthesis | C-14 | no |
| 5 | C-013 described without its high-mobility context | wording narrowed | group_C, synthesis | C-04 | no |
| 6 | Book record for ref. 19 had no citations entry | C-015 added | citations.json, ref_19, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (record showing the DOI given for ref. 19 belongs to another book) and C-015 (record of the correct book). No verdict or severity rests on either.
