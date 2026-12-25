# Verification log

Done in a fresh context: yes
Web access: yes (nothing new was fetched; the source copies downloaded during this run were read, and the record lookup was run). A permission check in this session blocked a list of pages (NIST constant pages, some abstract pages); they were not fetched by any route.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Lockwood and Cottam 1988 (ref. 24 of C-001) | none | could not open (not attempted: only its report in C-001 is used) | — | entry added as unverified; marked second-hand |

Valid: C-001, C-002, C-003 (3 sources). Records matched by identifier lookup; each recorded quotation was found in the downloaded text. The C-001 quotation was replaced by the 7 T sentence, which carries more of the findings than the phonon positions did.

The paper's other references were not opened and no finding relies on their content; they have no entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 | 0.399 um | 0.3986 um | 1e4/1326 - 1e4/1400 | yes |
| B-03, I-1 | 2.4 nm (2.0-5.7) | 2.43 (2.02-5.72) | 1/(1/λ - shift), λ = 532, 488, 633, 785 nm | yes |
| C-04, I-2 | 3.0e-7 eV | 2.96e-7 | 2π·2.8e6 · 4.3e-15 · 5.2 · 400/532 | yes |
| C-04 | 1.1e7 as frequency | 1.09e7 | 2.8e6 · 5.2 · 400/532 | yes |
| C-01 | 3.7e-3 eV; factor 7e9 | 3.72e-3; 7.0e9 | 4.136e-15 · 9e11 | yes |
| C-05 | 6.0e-5 eV; 87 meV | 6.02e-5; 86.8 | 4.136e-15 · 1.456e10; 700 cm-1 · 0.124 meV | yes |
| E-03, I-3 | 0.49 cm-1; over 150 | 0.486; 152 | 2 · 5.79e-5 eV/T · 0.52 T | yes |
| B-04 | 16 points within 0.001 um rms | 20 points, 0.45 px = 0.0006 um rms | marker centres in the Fig. 3b image, 721 px/um | rms yes; count corrected |
| B-01 | 610 nm | 609.9 | 1e7/(18797 - 2400) | yes |
| D-03 | 4e-13 | 3.9e-13 | exp(-200/7) | yes |
| A-03 | Fe/Ni 0.03 | 0.029 | 35/1187 | yes |

Figure values checked: Fig. 2b zero-field frequencies (1.0 and 0.1 THz), Fig. 3b markers, Fig. 4a band heights.

## 3. Quotations

All 31 claim texts were matched against the paper's text: 30 exact; E-02 did not match only because of a line-break hyphen in "two-magnon" and is verbatim on reading. C-01 was mislocated (p. 6 for p. 5), and the data statement was cited as p. 11 (it is p. 10).

## 4. Consistency

claims.json was built from the registry and blocks. No disagreement was found between blocks and the synthesis table other than the changes below, applied to all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | A mid-infrared photodiode is named | yes: no source in that range | none | — |
| B-02 | The two traces plainly differ | yes: acquisition not established, no control | none | — |
| B-03 | 400 nm is an equivalent wavelength, or Fig. 3 is separate data | partly | answered in the block; verdict kept | — |
| B-04 | Saturation is not what drift does | no | answered in the block; verdict and severity kept | — |
| C-01 | Only the exponent is wrong; a splitting still exists | partly | answered: C-05 depends on the value; Major kept | — |
| C-02 | The expression is from [41-50] | yes: not opened, no derivation | none | — |
| C-03 | An obvious unit slip | yes: it changes the energy by 1000 | none | — |
| C-04 | The exponent should read -7 | yes | none | — |
| C-05 | "Comparable" refers to the 74 cm-1 | partly | answered in the block | — |
| D-04 | Thickness excludes Py spin current | yes | none | — |
| D-05 | Zero-field non-degeneracy is established | yes: no link to the shift | none | — |
| E-01 | The band pattern is NiO's | no | verdict lowered to Partially Supported; severity kept | Fig. 4a and p. 8: the spacing of the multiphonon bands matches published values, so the vibrational assignment holds; the positions and calibration remain open |
| E-03 | Large shift, only the upper band, low power chosen | partly: the p. 4 power statement was not addressed | answered in the block; verdict kept | — |
| E-05 | The agreement is the stated conversion | yes | none | — |
| E-06 | Selectivity implies magnetism | yes | none | — |
| F-01, F-02 | Two techniques agree | yes: not independent (E-05) | none | — |
| F-03 | The NiO thickness implies magnons | yes: no transport measured | none | — |
| F-04 | It is only a prospect | yes: "establishing" rests on F-02 | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 verdict ignored a narrower form that holds; "a first-order mode cannot be TO+LO" was unfair | Block rewritten on both points | group_E, synthesis, claims.json | E-01 | Unsupported to Partially Supported |
| 2 | E-02 called Contradicted although the claim can hold by integrated area | Reworded; confidence High to Medium | group_E, synthesis, claims.json | E-02 | Contradicted to Partially Supported |
| 3 | B-04 point count wrong | 20 points; split peak tops noted | group_B | B-04 | no |
| 4 | C-01 location | p. 5 | group_C, registry, claims.json | C-01 | no |
| 5 | D-01 judged the subject of [32, 33] without titles or reading them | Sentence removed | group_D | D-01 | no |
| 6 | Constants from recall not marked | Marked | group_C, synthesis | C-03 | no |
| 7 | 7 T figure not flagged in the synthesis body as second-hand and bulk; quotation did not cover it | Flagged; quotation replaced | synthesis, group_E, citations.json | E-03 | no |
| 8 | Duplicate [50] in a reference list; wrong page for data statement | Fixed | synthesis, 05_methods | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: the earlier 7 T Raman study [C-004], read only as quoted in C-001 (E-03, D-04, F-01, I-3); it is context, and no Contradicted verdict or Critical severity rests on it alone. Statements from recall (zero-field non-degeneracy in D-01, physical constants, powder XRD ratio, EDS sensitivity, native oxide thickness) have no source opened; D-01 (Supported) and A-05 (Minor) rest partly on them.
