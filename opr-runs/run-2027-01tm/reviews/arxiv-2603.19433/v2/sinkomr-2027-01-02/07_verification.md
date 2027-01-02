# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` matched all 18 identifiers. Content: quotations for C-001, C-002, C-008, C-009 and C-014 were checked against the texts saved in Phase 4; C-001 Fig. 7 was also viewed; abstracts for C-003 to C-007, C-010 to C-013 and C-015 were fetched again.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Vazquez-Olmos et al. (2005) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-017 | Bhardwaj et al. (2025) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-018 | Chen et al. (2020) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-015 (15 sources). The review's own wording about two of them went further than the source (C-001, C-005); see section 6. The citations themselves needed no change.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Topic 4, direct 300 K | 1.8 µB/Mn | 1.80 | (72.9×0.69 + 10.2×0.85 + 15.4×0.06)/72.9 = 0.822; ×350/160 | yes |
| D-02, Topic 4, seed 300 K | 2.3 µB/Mn | 2.26 | (80.9×1.01 + 11.0×0.16)/80.9 = 1.032; ×350/160 | yes |
| Topic 4, direct 110 K | 3.7 µB/Mn | 3.65 | 121.6/72.9 = 1.668; ×350/160 | yes |
| D-02 excess over magnetometry | 25–35 % | 22 % and 34 % | 2.26/1.85; 1.80/1.34 | no, corrected to 20–35 % |
| I-2, E-01 interface share | about 15 % | 14.7 % | 8.67/(50.3 + 8.67) | yes |
| C-04 overburden | about 30 nm (20 without surface) | 31.6 (20.1) nm | 11.5 + 4.7 + 15.4 | yes |
| C-04, C-05 attenuation | 1 % or less; 2 % | 1.8 % at 20 nm, 0.2 % at 31.6 nm (decay 5 nm) | exp(−d/5) | yes; C-04 reworded to "at most a few per cent" |
| SI Figs. 2, 3 saturation | 110 K: 3.15 and 2.85–3.0; 2 K: 3.25 and 3.2 | same within 0.1 | figure viewed | yes |
| A-03 thickness differences | about 6 nm | −6.0, +6.4 nm | 72.9 − 78.89; 80.9 − 74.55 | yes |
| D-01 crossing field (also 00_extraction) | near ±50 Oe | a few tens of Oe | Fig. 5a enlarged | no, corrected |

The PNR χ² values (2.01, 2.27, 2.04, 1.69, 2.12, 2.53, 2.66) match the SI. As the SI describes them, Model 4 is Model 3 with the interface ρM freed over a range including 0, and Model 10 is Model 9 with the Te ρM freed likewise, so both pairs are nested. Model 8 to 9 is nearly nested (Te thickness 0–3 nm). The fit files are not available.

## 3. Quotations

The claim check matched 42 of 43 claim texts exactly. E-04 was checked by hand: the only difference is the line-break hyphenation "man-/ganese" on p. 9. Source quotations: see section 1.

## 4. Consistency

Verdicts, severities and confidences agree between blocks, the synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01, D-04, E-06 | On the MPMS at 110 K the bare LSMO loop is ordinary while the thin heterostructure is inverted | partly | answered with evidence; verdict and severity kept (300 K loops are from the PPMS; bare film's true coercivity and thickness unknown) | — |
| B-02, B-03 | Table I interface ρM is many standard errors from zero | no | answered in B-02 and I-3; kept | — |
| B-06 | Zero-moment models 1–3 do fit worse than the final model | no | verdict lowered from Contradicted to Unsupported; severity kept | p. 4 (text χ² 1.93) and SI p. 5 (Model 6, 1.69) against Model 3 (2.01): the sentence holds against the final fit, not like for like |
| D-13 | A narrower field range does reduce remanence; the source is an MPMS, the 300 K loops a PPMS | partly | verdict lowered from Contradicted to Unsupported; severity kept | p. 3 (±0.5 T, PPMS for thick samples): the outside source bears on it only by analogy |
| C-04, C-05 | The interface is the topmost Mn layer, so any escaping signal is weighted to it | no | answered with evidence; kept | — |
| C-07 | PNR gives almost no BT moment at 300 K, where the loops cross | no | verdict lowered to Partially Supported; severity Major to Minor | Table I (BT ρM 0.06 ± 0.04 and 0.16 ± 0.18 at 300 K); p. 9 words the claim as a suggestion, which stands with that support and a caveat |
| D-03, E-05 | PNR gives a higher seed LSMO ρM at 110 K too | no | answered in D-03; kept (total moment at 110 K is not higher) | — |
| B-01, B-03, B-05, B-08, D-05, D-06, D-11, D-12, E-01, E-02, E-03 | Replies as in each block's strongest reading | yes | none | — |

E-07 (Minor, not part of this pass) was also changed: see section 6.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 "Contradicted": the sentence is literally true against the final fits | Unsupported, reasoning and summary rewritten | group_B, 06 | B-06 | yes |
| 2 | D-13 wording ("inverted loops after sweeps of a few kOe") went beyond C-001; MPMS source applied to PPMS without saying so | Source statement restated from its Fig. 7a; analogy declared; Unsupported | group_D, group_E, 06 | D-01, D-13, E-06 | D-13 |
| 3 | D-01 crossing field wrong; competing-anisotropy source listed as antiferromagnetic coupling; artifact stated as certain; bare-film reply missing | Fixed | group_D, 06 | D-01 | no |
| 4 | E-07 said the literature does not describe an exchange spring; the C-005 abstract describes an exchange-spring system with inverted loops | Supported, no severity; synthesis minor point removed | group_E, 06 | E-07 | yes |
| 5 | C-07 omitted the 300 K BT moments | Partially Supported, Minor; I-9 removed, minor point added | group_C, 06 | C-07 | yes |
| 6 | B-02 and B-05 said roughness alone could give an interface ρM above LSMO's | Reworded as parameter trade-off | group_B | B-02, B-05 | no |
| 7 | TEY argument omitted that the interface is the topmost Mn layer | Added | group_C, 06 | C-04, C-05 | no |
| 8 | PNR-to-magnetometry excess 25–35 % | 20–35 % | group_D, 06 | D-02 | no |
| 9 | Nested pair cited loosely | Model 9 → 10 added | 05 | B-02 | no |
| 10 | Broken sentences in four reference notes | Fixed | ref_45, 47, 48, 50 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified: C-016, C-017, C-018. Only the reference notes and the sources table rely on them (refs. 48, 45, 50); no verdict does.
