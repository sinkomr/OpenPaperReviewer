# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012 (11 sources).

Records: `verify_citations.py` gave 10 of 10 matches before corrections and 11 of 11 after. The three titles it could not match in the record text (C-004, C-008, C-009; markup in the record) agree by eye. Recorded quotations of C-001 to C-007, C-009 and C-011 were found in the saved copies; the C-008 abstract was not saved, so its quotation was not re-read (it supports a Minor finding only). The sources behind Critical and Major findings (C-001, C-002, C-003, C-006) and C-004 (a Contradicted verdict) were re-read at the passages used. C-012 was added: reference [35] of the paper was cited for its author list without a table entry.

## 2. Numbers

Points were re-extracted from the vector figures and the Hall refits rerun; the extraction reproduced the saved arrays exactly.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, synthesis table | RMS 0.104 for the paper's 4-7 T fit | 0.108 | 0.104 belongs to the constant-RS fit over 0-7 T | no; corrected, row added |
| C-04, synthesis | R0 = 0.735; ρ-form largest remainders 0.16, 0.09 | 0.7345; 0.155, 0.091 | least squares, 2 K | yes |
| C-04, synthesis | a·r·M (4-7 T): −0.34 at 1.1 T, largest 0.38 | −0.337, 0.384 | as above | yes |
| C-04 | ρ about 8-fold; about 7 times larger at 1 T | 8.1; 6.8 | 1.55/0.19; 1.32/0.195 | yes |
| C-06, C-07, C-11 | 0.32, −0.15; 0.20 at 6 K = 64 % | 0.319, −0.146; 63.6 % | Fig. 3d points; 0.203/0.319 | yes |
| C-08 | about 70 times | 71 | 320/4.5 | yes |
| C-12 | S2 0.21; −0.063, −0.046, +0.029 at H = 0 | same | inset points | yes |
| C-02 | n = 8.5e20 cm^-3 | 8.5e20 | 1/(7.35e-9 × 1.602e-19) | yes |
| B-03 | 7.74, 8.19 µB | 7.74, 8.19 | sqrt(8C) | yes |
| B-05 | 2.99 against 3.29 µB | 2.99, 3.29 | Brillouin, J = 7/2, 7 T, 30 K | yes |
| E-01, E-04 | no visible H∥ab hysteresis | about 21 % MR at 0.25 T | Fig. 4a, both branches | **no; corrected** |
| E-04 | H∥c splitting about 2 % | 1.97 % | Fig. 4b | yes |
| E-06 (now E-08) | splitting gone at larger angles | 4.9 % at 90° against 4.7 % at 0° | Fig. 4d | **no; corrected** |

A-06 and B-02 (both Contradicted) were checked on enlarged images of Figs. 1e and 2a and hold.

## 3. Quotations

All 43 claim texts were matched against the raw text: 41 exact. B-04 and D-02 were not matched because a page break splits a word; both were read in place and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks; verdict, severity and confidence in the synthesis table were updated with them. `build_claims.py` reports no problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Critical) | The remainder vanishes above Hs, appears in S2, follows M(H); ρ-scaled fits do not remove all of it | partly | answered in the block; Critical kept | — |
| D-04 (Critical) | Worded 'may be attributed'; only a hypothesis | partly | answered; Critical kept (it presupposes the unshown term; Sec. VII says 'likely'); confidence High to Medium | — |
| C-04 (Major) | The standard decomposition; the ρ-forms are no better, and r² extrapolated from 4-7 T gives an absurd −4.4 | r² case was not disclosed | disclosed; 'topological part not excluded' stated; Major kept | — |
| C-06 (Major) | The numbers are simply the remainder of Eq. (1) | yes | none | — |
| C-11 (Major) | TN of the Hall crystal may exceed 6 K (6.8 K in Fig. 1e caption; 8 K called close to TN) | partly | Major kept; confidence High to Medium | — |
| D-02 (Major) | The signal is nearly gone at 8 K | partly | Major kept; confidence High to Medium | — |
| E-01 (was Major) | Fig. 4a does show a butterfly loop and a slight negative MR; the positive peak is discussed later | no; the review said there was no hysteresis | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 4a (loop, −1.7 % minimum); Sec. VI, paragraph on the MR peak near Ht. No conclusion uses the sign wording |
| E-04 (was Major) | Loops are large for H∥ab and present for H∥c; Sec. VI limits the H∥c statement to low temperature | no | verdict Partially Supported to Supported; severity removed | Fig. 4a, 4b, 4d; Fig. 2d inset. The claim as written holds for both directions |
| E-05 (was Critical) | Hedged ('likely', 'may'); spin-dependent scattering is evidently involved, and the H∥ab loop accompanies M(H) hysteresis | no | verdict Unsupported to Partially Supported; severity Critical to Major | Fig. 2d inset with Fig. 4a,c; Sec. VI 'may be associated'. The spin-scattering part stands; domains and pinning do not |
| F-01 (Major) | 'Suggest'; 'spin textures' may mean any field-induced arrangement | partly | Major kept; confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4a described as having no hysteresis; it has a large butterfly loop | E-01, E-04, E-05 rewritten and re-judged | 00, 03 group E, 05, 06, claims.json | E-01, E-04, E-05 | yes |
| 2 | E-06 accepted 'almost disappears at 90°' against Fig. 4d | Claim split: E-06 (peak shift, Supported), E-08 (new, Partially Supported, Minor) | 00, 02, 03, 05, 06, claims.json | E-06, E-08 | yes |
| 3 | RMS 0.104 given for the paper's fit | 0.108; 0-7 T constant-RS row added | 03 group C, 06 | C-04 | no |
| 4 | Refit argument omitted the r² 4-7 T result and that a ρ-aware remainder survives | Both stated, with why the window is degenerate | 03 group C, 06 | C-04, C-05 | no |
| 5 | Reference [35] used without a citation entry; remark on [47] rested on no opened record | C-012 added; [47] remark dropped from the synthesis | 06, citations.json | — | no |
| 6 | Confidence too high on judgement calls | C-11, D-02, D-04, F-01 to Medium | 03, 06 | those four | no |
| 7 | C-07 (Contradicted) had no Basis line | Basis added: Fig. 3c,d; Sec. V | 03 group C, claims.json | C-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References [18], [19] and [56]-[59] of the paper were not opened, and no finding rests on their content.

## Added after verification

The context that wrote the draft made one further check after Phase 7, because Phase 7 found that the two H∥ab sweep branches differ and the Hall refit depends on ρ(H). The resistivity curve used is that of Fig. 4c; repeating the refits with either sweep branch of Fig. 4a changes the largest full-range remainders by 0.01 µΩ cm or less, and the 1.1 T value of the 4-7 T a·r·M fit stays between −0.30 and −0.33 µΩ cm. No verdict, severity or confidence changed. This addition was not independently verified.
