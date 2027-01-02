# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files, the paper, the cited sources as downloaded in Phase 4 and the authors' deposited data, not the reasoning that produced the review.

## 1. Sources

Record lookup (`verify_citations.py`): 10 records match; the Zenodo DOI (C-010) is not in the registry queried (a DataCite DOI) and rests on the downloaded record and files. Titles the script could not compare (MathML in the record) were compared by eye. The recorded quotations of C-001 to C-009 were matched against the source text (C-006 spans a page break and was checked by hand). Passages behind the Critical and Major findings were re-read in C-002, C-003, C-004, C-005 and C-007, and the figures of the paper behind D-04, D-01 and E-07 were looked at again.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Suzuki et al. 2016 | metadata | could not open (as in Phase 4; publisher not re-requested) | — | stays unverified; D-05 rests on the paper's Fig. 5a, not on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). C-002 and C-003 are valid records with accurate quotations; the review's reading of them was narrowed (section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-08 | chirality maximum at Hs/√3 | 0.577 | χ = sin α cos²α × f(azimuth); d/dh [h(1−h²)] = 1−3h² = 0; Ref. [18]'s three-spin setup (common tilt ϑ, azimuth steps δψ) gives cos ϑ sin²ϑ (2 sin δψ − sin 2δψ), maximum at cos ϑ = 1/√3 for every δψ | yes |
| E-07 | 4 K line at 2.04 T, should be 2.19 T | same | Fig. 6b: blue line 2.04 T, red line 3.10 T; 3.10/√2 = 2.19 | yes |
| E-07, E-09 | humps at 2.1, 2.0 T; size −2.0, +1.7, +4.7 µΩcm at 2 K; 0.3-2 µΩcm | same | decomposition rerun on deposited data | yes |
| D-04 | α ≈ −0.45 and −1.8 | −0.45, −1.77 | ln(28.0/29.9)/ln(1.86/1.61); ln(26.0/27.8)/ln(1.62/1.56); inverted axis confirmed on Fig. 5a,b and positive σT on Fig. S5c | yes |
| D-01 | σxx high by 1.39-1.42 | 1.39, 1.41; Fig. S4b/S4a at 2 K 2.1/1.51 = 1.39 | 1.86/1.337; 1.62/1.145; H ⊥ c panels S4c,d are consistent with each other | yes |
| D-02 | 7-9 times below 1e4 | 6.7-9 | 1e4/1.5e3; 1e4/1.1e3 | yes |
| D-06, D-07 | σT 27.5 to 25.5; dips −22.6, −22.3 µΩcm | 27.4, 29.0, 29.5, 27.3, 26.6, 25.8, 25.5; −22.6, −22.3 | rerun | yes |
| D-08 | 2.6% at 6 K | 2.55% | 29.5/1156 | yes |
| A-06 | 3.44 eV-1 | 3.44 | 3γ/(π² NA kB²) × e, γ = 8.1e-3 | yes |
| B-04 | +5.1% and −14.7% at 5 T | same | rerun on deposited data | yes |
| C-02 | preprint nH = 3.13e19 cm-3 | 3.13e19 | read from the rendered page of arXiv:1903.12532v1 | yes |

## 3. Quotations

`build_claims.py --paper`: 36 of 42 claim texts matched exactly. C-04, D-03, D-04, D-07, D-08 and E-07 were not matched; each was compared by hand with the layout and plain text and is verbatim apart from extraction artefacts (subscripts, square-root signs, hyphenation, interleaved lines), and correctly located. Source quotations: see section 1.

## 4. Consistency

No differences found between blocks, synthesis table and `claims.json` before corrections. After corrections `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Abstract says "possible mechanisms" and Sec. VI "We suggest"; Weyl states are known in this compound | partly | none. "May contribute" is not a form the evidence supports for a claim about the main source: nothing ties the Hall signal to Weyl nodes | — |
| E-02 (was Critical) | Sec. I states that a gap opens and speaks of Dirac points near EF; Ref. [22] itself calls it a gapped Dirac point close to EF; Ref. [14] finds Weyl points in applied field | no | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major), confidence Medium | Sec. I (gap and field splitting); the narrower statement, a gapped point below TN and Weyl points when polarised, holds. Canted-state nodes are still not shown |
| E-09 (Critical) | Proposed as one of "possible mechanisms"; domains exist in this compound (Ref. [22]); the coincidence is approximate | partly | none. The predicted field is 0.58 Hs when worked through, no wall contribution is isolated or sized, and no weaker form of the attribution has positive evidence | — |
| E-10 (Critical) | Explicitly "we propose" (Sec. VII) | yes | none. A count of at least three needs the mechanisms separated; not even two are (D-07) | — |
| E-07 | Agreement within a few per cent; Hs has uncertainty; 2 K TMR peak is within 1% | partly | answered with evidence; verdict and severity kept (the claim says "exact", and it is the only quantitative support for E-09); confidence lowered to Medium | — |
| E-08 | Ref. [18] does state Hs/√2 | yes | none; the same source's map and algebra give Hs/√3 | — |
| D-02 | "border" is loose wording for a log-scale diagram and the text calls it a bad metal | partly | none: on the paper's own thresholds it is 6-9 times inside the bad-metal range, and D-05 leans on it | — |
| D-04 | Paper says few points prevent a precise exponent; σT changes weakly | yes | none: Sec. VI goes on to state α ≈ 1 and to infer intrinsic origin; the sign of the slope is wrong | — |
| D-05 | Worded "we believe", "hint" | yes | none: conclusions and the Weyl assignment use it | — |
| D-07 | Two slopes in Fig. 5a and an extremum at TN | yes | none | — |
| B-05 | Sec. V calls the chiral-anomaly reading "tentatively ascribed" | yes | none: Sec. VII states it "corroborated" Weyl nodes | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 did not consider the paper's Sec. I (gap stated) or Ref. [22]'s own "gapped Dirac point" wording | Narrower form stated; Contradicted to Partially Supported, Critical to Major, High to Medium | group_E.md, ref_14.md, ref_22.md, 06_synthesis.md, claims.json | E-02, E-10 (blocked-by) | yes |
| 2 | "No evidence that it sits at EF" dropped the source's word "exactly" and its "close to the Fermi level" | Reworded | group_E.md, ref_22.md, 06_synthesis.md | E-01, E-02 | no |
| 3 | D-09 said the 1% values were not located; Ref. [18] gives 0.009 | Reworded | group_D.md | D-09 | no |
| 4 | E-07 did not mention the close agreement of the 2 K MR maximum | Added; confidence High to Medium | group_E.md, 06_synthesis.md | E-07 | no |
| 5 | Refs. [14], [22] listed as contradicting the paper on the mechanism | Moved to supports in part; [22] still contradicts on θP | 06_synthesis.md, ref_14.md, ref_22.md | E-02, A-07 | no |
| 6 | Possible reply to D-04 (negative values plotted on a normal axis) not addressed | Noted that σT is positive (Fig. S5c) | group_D.md | D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (GdPtBi, Ref. [33]); only the remark that resemblance to that compound could not be checked (D-05). No Contradicted verdict or Critical severity rests on it.
