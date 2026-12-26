# Verification log

Done in a fresh context: yes
Web access: yes (Crossref and arXiv lookups; journals.iucr.org was not allowed by the network settings and was not pursued)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Kliemt et al., arXiv:2203.05136 | full_text | error | misattributed (title) | title patched; statements stand |
| C-006 | McCusker et al. 1999 | abstract | error | unsupported | statements re-attributed to reviewer judgement or narrowed; dropped from C-10 basis |

Valid: C-001, C-003, C-004, C-005, C-007 (5 sources). All 7 identifier records matched in `verify_citations.py` (the C-002 title difference was found by reading the record and PDF). Quotations and the attached statements were checked against the downloaded texts for C-001 to C-005, and against the Crossref abstracts for C-006 and C-007. C-005 access raised to full_text because its quotation is from the introduction. Wortmann et al. and Mimura et al. appear only as reported inside C-003 and C-001.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | model 0.53 muB at 0.25 T; data about 1.05 | 0.53; 1.02-1.1 | 2.17 B_7/2(x), x = 2.35 x 0.25 = 0.59; Fig. 3b re-read | yes |
| C-04, C-05 | (200) 0.050, 0.059, 0.063, 0.105 deg; 0.027 against 0.079 | same | Figs. 5b, 7c,d re-read | yes |
| C-07, C-10 | 0.006 deg separation at 100 K | 0.0059 | 2 tan(6.22 deg) x 0.002/4.23 rad | yes |
| D-03 | weighted mean 4.194 A | 4.1937 | 0.47 x 4.208 + 0.53 x 4.181 | yes |
| D-06 | Debye C/3R 0.46 (50 K), 0.06-0.57 (20-60 K), about 0.95 (175-290 K) | 0.46, 0.062-0.567, 0.93-0.97 | numerical Debye integral, 215 K | yes |
| E-04 | refit -7.4e3 ± 1.0e3; residuals +3, -6, +4 K | -7367 ± 960; +2.8, -6.3, +3.5 | unweighted least squares | yes |
| E-04 | prediction "about 59 K" at 4.2535 A; miss "about 45 K" | 55.8 K (refit), 59.0 K (48 K point and slope); 76-80 K without offset | 96.67 - 7367 x 0.00555; 48 + 7355 x 0.0015 | partly; corrected to a range |
| E-06 | about 45 K | 44.8 K unweighted | 96.67 - 7355 x 0.00705 | yes; a weighted fit need not pass through the centroid (confidence already Medium). The drawn inset line reads about 54 K, also not 48 |
| D-02 | 0.070 A, 1.7 % | 0.070, 1.65 % | (4.242 - 4.172)/4.242 | yes |
| A-05 | 0.150, 0.268 % | 0.150, 0.268 | Table 1 | yes |
| D-07 | 0.3 GPa | 0.3 | 100 GPa x 3e-5 x 100 K | yes |

## 3. Quotations

All 44 claim texts were matched mechanically: 42 exactly, A-04 and C-06 as words only (both checked by hand against the Fig. 2 and Fig. 5 captions; correct). No claim text was missing. Paper values quoted in Major findings were checked against the text and Figs. 3, 5, 7, 8, 9, 10.

## 4. Consistency

Before this phase, scrutiny blocks, synthesis table and `claims.json` agreed. The synthesis and `run.json` said citation verification 'partial' although every entry was confirmed; now 'all'. After the changes below `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Tv is measured here; the comparison is an aside, perhaps meant for EPS | no | severity lowered Major to Minor | p. 6 and Fig. 3a,c: the Tv values come from this paper's susceptibility and no conclusion rests on [22]; the composition issue is carried by E-04 |
| B-03 | The text says "closely follows" the function | yes | none | |
| B-06 | The fraction may fall to one third below 87 K | yes | none | |
| B-10 | First order is not among the abstract's or conclusion's findings | no | severity lowered Major to Minor | Abstract (p. 1) and Conclusion (p. 16-17) describe a gradual transformation and do not rest on first order, so they stand without it |
| C-03 | The paper itself says earlier studies saw broadening | no | severity lowered Major to Minor | p. 8, "as reported in previous studies [1,22,36]": prior broadening is acknowledged; only the 'overlooked' framing needs correction |
| C-04 | Text says the main change is below Tv | yes | none (headline rule) | |
| C-05, E-01 | Two resolved components with different a at 87-120 K | yes | none | |
| C-07 | Splitting means the refined two-phase result | yes (single maxima; separation below width) | none | |
| C-09 | Ge5% splits below 60 K in Fig. S5 | yes (C-11; abstract names synchrotron) | none | |
| C-10 | Fit quality is shown in Fig. 8a | yes | none | |
| C-11, E-07 | Evidence is in the supplement | yes (not supplied) | none | |
| D-03 | Fraction change dominates the average | partly: components themselves move | none | |
| D-06 | p. 10 words it cautiously ("may instead reflect") | yes, the Conclusion says "clearly" | none | |
| D-08 | The paper calls the z changes minor; bond contraction follows from a | no | severity lowered Major to Minor | p. 14 (bond lengths, D-09) and p. 17 ("Minor changes"): the structural conclusions follow from the change in a, so only the z trend and Table 1 mismatch need correction |
| E-02 | "Rich" is relative, and smaller a means higher valence | no | verdict Unsupported to Partially Supported; severity stays Major | p. 8 (assignment of the two peaks by a) and Fig. 6b: two spacings coexist; domains and valence remain unmeasured |
| E-04 | The paper calls it a limited empirical trend (p. 15-16) | yes: Abstract and Conclusion still offer prediction | none | |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Kliemt title had an extra word | removed | citations.json, ref_uncited_kliemt.md | none | no |
| 2 | McCusker cited for statements its abstract does not make | re-attributed or narrowed | 01, 05, group_C.md, citations.json, synthesis | C-10 | no |
| 3 | "105 K at 5 % Ge fraction" (it is nominal; EDX 0.034) | restated | group_B.md, synthesis | B-02, E-04 | no |
| 4 | Line prediction given as a single 59 K, dependent on an offset | given as a range | group_E.md, synthesis | E-04 | no |
| 5 | Defence pass | see section 5 | group_B, C, D, E, synthesis, 04_references | B-02, B-10, C-03, D-08, E-02 | E-02 only |
| 6 | Verification line 'partial' | 'all' | synthesis, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for a statement it does not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's references [13], [18] and [37] were not opened and no finding relies on their content.
