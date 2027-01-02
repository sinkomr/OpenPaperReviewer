# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest. Phase 7 added C-016 to C-023, sources the review mentioned without a table entry.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Yoshida et al. 2016 | full_text (preprint) | error | unsupported | patched: compiled pseudogap is about 10 meV at x = 0.2, fit reaches zero near 0.23 (not "near 0.2"); E-02 narrowed to the near-optimal value |
| C-003 | Kondo et al. 2009 | full_text (preprint) | error | unsupported | patched in D-08 and E-05: "filled in" not found in it; filling-in now cited to C-005 |
| C-011 | Chang et al. 2013 | abstract | error | unsupported | patched in G-01: the abstract reports anisotropic scattering, not the absence of a pseudogap; that point now rests on C-012 |
| C-019 | Hepting et al., publisher correction | metadata | could not open | | kept as a record fact, marked unverified |
| C-020 | Parzyck et al., publisher correction | metadata | could not open | | kept as a record fact, marked unverified |
| C-021 | Varma et al. 1989 | metadata | could not open | | B-04 already says it was not opened; the form of the model rests on C-013 |
| C-023 | Saykin et al. preprint | metadata | could not open | | used only to note that a preprint exists |

Valid: C-001, C-004 to C-010, C-012 to C-018, C-022 (16 sources). Records of all 23 entries matched in the lookup (titles with markup compared by eye). The recorded quotations of C-001 to C-010 and C-012 to C-014 were matched mechanically against the downloaded text; C-011 was reopened at Europe PMC.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-5, F-01 | La0.8Ca0.2NiO2 antinode/node 0.88 (matched at −100 meV), 0.94 (−75 meV) | 0.878, 0.941 | digitised Fig. 5b fits integrated over [−50, +10] meV, each divided by its value at the matching energy | yes |
| F-03 | 0.83 (LaNiO2), 0.88 | 0.832, 0.878 | same, Fig. 5a,b, matched at −100 meV | yes |
| I-1, G-02 | filling p ≈ 0.28 and 0.09 | 0.28, 0.09 | 1.28 − 1; 1.09 − 1 (C-001) | yes |
| G-02, E-02 | pseudogap "extrapolating to zero near 0.2" | 0.23 | line through (0.03, 70 meV) and (0.2, 11 meV): 0.2 + 11/347 | no, corrected |
| D-08 | "about 45 meV or more" at p ≈ 0.09 | about 40–50 meV | LSCO points 43 and 29 meV give 40; the fitted line gives 49 | no, corrected |
| E-04 | implied resolution about 10 meV | 10 meV | 2 meV × 5 | yes |
| I-4, B-04 | ImΣ at E_F 40–83 meV | about 40–83 meV | read from Fig. 2e | yes |
| B-02 | ranges about 0.05–0.14 eV | 0.05–0.14 eV | fit-line ends read from Fig. 2e | yes |
| D-08 | edge midpoints about −1 to +3 meV | same | circles in Fig. 4c | yes |

The −2.2 to +2.2 meV digitisation of Fig. 2d (synthesis, section 2) was not repeated.

## 3. Quotations

All 48 claim texts were compared mechanically: 40 exact, 4 matching as words only (A-07, C-04, D-01, D-03) and 4 not found (B-02, B-03, G-01, G-04). The four not found were checked by hand against the text: the differences are line-break hyphens (and an ellipsis in G-04); all are verbatim. The symbols of the four word-only matches agree with the text on reading.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py --write`; no problems. The synthesis table was updated for the two changes (B-02 verdict, G-02 confidence).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The claim says "-like", and p. 7 claims only consistency of linear widths | no | answered with evidence: p. 6 and Fig. 5e drop the hedge; Major kept | — |
| D-05 | MDC dispersion is continuous and Fig. 4c edges sit at E_F | yes | none | — |
| D-08 | A cuprate-like gap would move the leading edge; Fig. 4c shows none | yes, I-2 (background step, soft gap) | none | — |
| E-05 | Cuprate leading-edge gaps of tens of meV would be far above 2 meV | yes, holds for a hard gap | none | — |
| E-06 | No turn-back is visible in the intensity maps | yes, I-3 (test not shown) | none | — |
| E-07 | The sentence is limited to the doping range examined | yes; the limit does not remove the D-08 problem | none | — |
| F-01 | Fig. 5a shows the order clearly and Fig. 5c,d agrees | yes, I-5 (normalization; weak in Ca film) | none | — |
| G-01 | An existence statement needs only one film | yes, I-1; blocked by B-04 | none | — |
| G-02 | The nickelate dome sits at higher filling, so optimal should be compared with optimal | no | answered with evidence; confidence High to Medium; Major kept | — |
| G-03 | LaNiO2 alone, at p ≈ 0.09, shows no edge gap | yes, I-2 | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 was Contradicted, though linearity to about 0.14 eV is shown | Partially Supported (the narrower range is established) | group_B, synthesis, claims.json | B-02 | yes |
| 2 | Filling argument did not address the higher-filling nickelate dome, which C-001 notes | reply added; confidence High to Medium | group_G, synthesis, claims.json | G-02 | no (confidence) |
| 3 | Zero of the compiled pseudogap given as near 0.2 | about 0.23 | group_G, ref_31, synthesis, citations | G-02, E-02 | no |
| 4 | E-02 implied both quoted LSCO ranges were too low | only the near-optimal range differs | group_E, ref_31, synthesis, claims.json | E-02 | no |
| 5 | Cuprate gap at p ≈ 0.09 overstated | about 40–50 meV | group_D | D-08 | no |
| 6 | "Filled in" attributed to C-003 | cited to C-005 | group_D, group_E, citations | D-08, E-05 | no |
| 7 | "Without a pseudogap" attributed to C-011 | reworded; C-012 added | group_G, citations | G-01 | no |
| 8 | B-04 block and I-4 did not answer the "-like" hedge | reply added | group_B, synthesis | B-04 | no |
| 9 | Sources mentioned without a table entry; reference summary omitted refs. 18 (part) and 26 | entries C-016 to C-023; summary fixed | citations, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 and C-020 (that refs. 13 and 36 carry publisher corrections, from their records; content not seen), C-021 (ref. 28, not opened; nothing rests on it), C-023 (that a preprint of ref. 46 exists). No verdict or severity rests on them.
