# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Lyalin et al., arXiv:2607.27813 | full_text | error | other (incomplete report: the correction restores the DL sign reversal) | patched in D-01, F-02, I-1 |
| C-007 | Ding et al., PRL 132, 236702 | abstract | error | unsupported ("near compensation") | patched in E-09 |
| C-010 | Colino et al., PRB 60, 6678 (paper ref. [19]) | metadata | could not open (not attempted beyond the record) | — | entry added; no finding rests on it |
| C-011 | Erratum to paper ref. [27] | metadata | could not open (publisher returned 403) | — | entry added; B-02 keeps its caveat |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-009 (7 sources). Record lookup: 11 of 11 match (C-004's title holds markup in the record; compared by hand). C-002 was upgraded from abstract to full text (arXiv:1810.05674). C-002 and C-008 abstracts were checked through OpenAlex; quotations for C-001, C-003 to C-006 and C-009 were matched against the preprint texts.

C-001, checked for overstatement: in-plane harmonic Hall; Co(2)/Cr(10) and Cr(10)/Co(2) at 300 K; no Gd; unreviewed preprint. Without a Nernst term B_DL has the same sign in both orders. Cr alone shows a field-linear cos φ signal. With the term, Cr(10)/Co(2) B_DL changes sign (-0.093 to +0.026 mT), and efficiencies go from -154 and +34 to -76 and -10 (or -14) ×10^3 Ω^-1 m^-1.

## 2. Numbers

Values from Figs. 3, 4, 5, 6 and 8 were re-extracted from the PDF's vector coordinates with an independent script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, F-01: B_DL/E × R_AHE, t = 0-5 | 1.03, 0.97, 0.86, 1.06, 0.81, 0.43 | 1.03, 0.97, 0.86, 1.06, 0.81, 0.43 | 9.9×0.1044, 20.65×0.0469, 33.45×0.0258, 24.9×0.0426, 20.4×0.0397, 12.1×0.0353 | yes. Label corrected: per unit current as well as field, since the current differs between samples |
| F-01: flat within about ±15 %, 0-4 nm | ±15 % | -15 %, +12 % | about the mean 0.95 | yes |
| E-05, I-3: Co/Gd/Cr ratios give Fig. 6, not Fig. 3 | 375 at 4 nm against 297 | 742, 702, 481, 376, 221 against Fig. 6 740, 700, 480, 375, 220 | ratio × 1263 × 3/(3+t) | yes, but Fig. 3 is a 50 mT moment and Fig. 6 is Ms: not an inconsistency |
| E-05: Cr/Gd/Co at 1 nm | about 420 | about 440 | 2.37e5/(3.038e15 × 4e-9 × 44.3e-9) | corrected |
| E-05: disagreement "up to about 50 %" | 50 % | about 30 % | 440/630; 100/76 | no; removed |
| E-09: margin with Fig. 3d Ms | about 4.1 | 4.07, but from the wrong Ms | 19.17×215/1013; Fig. 4a 300 K loop gives about 100 at low field, 115 at 1 T, the value used | argument removed |
| I-4, E-09 | 4.87 against 4.08 | 4.87 against 4.08 | vector read | yes |
| E-06 | at most 2.15 and 3.94 | 2.15, 3.94 | 1.39/0.65, 19.17/4.87 | yes |
| D-05 | 19 ×10^-9 T m/V; ρ off by "at least 20 %" | 19.0; at least 16 % | 4π×10^-7 × 10 nm/(2×33 µΩ cm); 1 - 16.0/19.0 | second part corrected |
| D-04 | FL efficiency sign opposite | +0.035 | 0.305 × 0.145/1.262 | yes |
| C-02 | 365 and 440 kA/m; 3.4 T | 365, 440; 3.44 T | (1240×3 - 160t)/(3+t); Eq. 8 | yes |
| E-02 | 4.7 times | 4.69 | 200.3/42.7 | yes |
| B-05 | formula about 1.3 times larger | 1.32 | (3.3+10.25)/10.25 | yes |
| C-05 | within about 8 % | 7.4 % | (1290-1194)/1290 | yes |
| B-04 | 510 and 360 kA/m | 508, 362 | fit-line slopes × 3 nm | yes |
| D-01 | size of the preprint's Nernst effect "about 10^5" | 0.5-0.8 ×10^5 | 0.48 and 0.78 ×10^5 | corrected |

## 3. Quotations

All 36 claim texts were matched against the paper: 28 exact, 5 as words only (B-01, B-02, B-05, D-05, F-05), 3 not found (C-05, D-04, F-03). All 8 were checked by hand against the layout text and are the paper's wording, apart from marked elisions and extraction of symbols. The C-001 quotation is verbatim in the preprint.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; `build_claims.py` reports 0 problems. The synthesis appendix was updated for E-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | Pt references reverse sign; 1/B_eff fit is linear (Fig. 2b); the preprint's effect is smaller than the largest values here | partly | answered in I-1 with the sizes compared; rating kept | — |
| F-02 (Major) | Abstract and conclusion hedge "within the SHH" analysis | yes; it is why F-02 is not headline | kept: the Discussion states the asymmetry as its outstanding result | — |
| A-02 (Major, headline) | TEM is offered to rule out the naive layer model (p. 7), which it does | yes, as the narrower form | kept; headline rule requires Major | — |
| E-05 (was Major) | "Ms from SQUID" is the Fig. 6 saturation data, not the 50 mT curves of Fig. 3 | no | Contradicted → Partially Supported; Major → Minor; confidence Medium | Fig. 6 and caption (p. 6) against Fig. 3 caption (50 mT, p. 5): Co/Gd/Cr values match exactly; the unexplained Cr/Gd/Co 1 nm value (2.37, not the largest) changes no conclusion, since even with 630 kA/m it stays below the 5 nm value |
| E-08 (Major) | Peak matches Sala et al., found independently | yes: same method, so same possible artefact | none | — |
| E-09 (Major, headline) | Ms used is supported by the Fig. 4a loop; the margin over Pt stands | no: the review claimed Ms removed the margin | argument removed, blocked-by E-05 removed; rating kept on D-01 and unstated R_AHE and temperature | — |
| F-01 (Major, headline) | Dividing by R_AHE is what Eq. 5 requires; a flat product does not argue against a torque | yes: stated as correct if the signal is torque | kept | — |
| F-06 (Major, headline) | Fig. 3 and Fig. 7 show mixing that affects efficiencies | yes, as the narrower form | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 50 mT moments (Fig. 3) treated as Ms in conflict with Fig. 8 | E-05 rewritten; I-3 rewritten around A-02; summary, minor points, methods, checklist P-15 updated | group_E, 05, 06 | E-05, E-06, E-07 | E-05: Contradicted/Major → Partially Supported/Minor |
| 2 | E-09 said the margin over Pt vanishes with the Fig. 3d moment | removed | group_E, 06 | E-09 | no |
| 3 | Preprint's sign restoration omitted; size of its effect and its geometry unstated | stated | group_D, group_F, 06, citations | D-01, F-02 | no |
| 4 | "Fitted slope per electric field" | "per unit current and electric field" | group_F, 06 | F-01 | no |
| 5 | D-05 "at least 20 %" | at least 16 % | group_D | D-05 | no |
| 6 | C-007 "near compensation" not in the abstract | reworded | group_E, citations | E-09 | no |
| 7 | [19] and the erratum had no citation entry | C-010, C-011 added | citations, 06 | B-02 | no |
| 8 | F-01 literature check omitted that the same method underlies [16] | added | group_F | F-01 | no |

Final sweep: the two sources marked as errors are still cited, only in their corrected wording; a search of the phase files found no remaining use of the faulty statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (erratum to [27]): the literature Gd magnetization of 2080 kA/m quoted in B-02, taken from the preprint. C-010 (ref. [19]): none; triage listing only.
