# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All outside sources cited in phases 1–6 have an entry in `citations.json`. Record lookup (`verify_citations.py`): 17 match; C-012 is flagged for its year only, because the arXiv record (2000) predates the journal article cited (2002). Noted, not an error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Zhang et al., Mater. Today Phys. 38, 101228 (2023) | metadata | could not open | none | kept unverified; no verdict rests on it alone; publisher not retried |
| C-018 | Bai et al., Adv. Funct. Mater. (2024) | metadata | could not open (text not sought) | none | author list re-read from the Crossref record; used only for the mismatch with ref. 6 |

Valid: C-001 to C-015 and C-017 (16 sources). Recorded quotations were matched mechanically in the downloaded text for C-001 to C-005, C-007 to C-009, C-012, C-013, C-015 and C-017. For the abstract-only sources C-006, C-010, C-011 and C-014 no local copy exists; the recorded quotation and URL from Phase 4 were relied on, and no Critical or Major finding rests on them alone. Sources behind the Critical and Major findings (C-001, C-007, C-008, C-009) were reopened. C-001, C-007 and C-009 support what is attributed to them. C-008 reports the helix as stated but shows no fit of a collinear period-4 model; the review now says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | intensity independent of φ | yes, for equal domains | F ∝ m0 + i(−1)^l m1; real moments, no cross term; three-domain average of (m·Q̂)² = m² sin²α/2 per layer; a helix gives the same without averaging | yes, with the equal-domain condition now stated everywhere |
| D-06, I-3 | J2 = 0.145, J3 = −0.128 meV | 0.145, −0.1275 | per Eu: FM = −J2 − J3, A-type = J2 − J3, ↑↑↓↓ = J3; J2 = (0.40 − 0.11)/2, J3 = −(0.40 + 0.11)/4 | yes |
| D-06 | quoted couplings give 0.003, 0.20 meV | 0.0026, 0.203 | J2 = 0.1, J3 = −0.0513 | yes |
| D-04 | θ ≈ 61°, 73°; 0.021 meV | 60.8°, 73.5°, 0.0206 | cos θ = J2/4\|J3\|; gain J2²/8\|J3\| | yes |
| D-05 | B2 above about 0.18 \|J3\| | 0.177 | 4b(2 − b) = (J2/\|J3\|)² = 1.29 | yes |
| D-03 | 0.94 meV, 4.6 T | 0.94, 4.6 T | 1.05 − 0.11; 2 × 0.94 / (7 × 0.05788) | yes |
| B-03 | µ0M ≈ 0.99 T | 0.99 T | n = 2/164.26 Å³, 7 µB | yes |
| B-04 | 8.8, 7.6 µB | read again from Figs. 2b and S3 | 8.8/7.0 = 1.26 | yes |
| B-05 | 1/χ axis off by about 5.5 | 5.5, 5.6 | (405.05/10.02 = 40.4) against about 222; (390.5/9.56 = 40.8) against about 230 | yes |
| D-07 | 6.09 K | 6.09 K | 15.75 × 0.1 / (3 × 0.086173) | yes |
| F-01 | J2/\|J3\| = −1.95 at 14 GPa | −1.95 | read from Fig. 4b | yes |

## 3. Quotations

All 37 claim texts were compared with the paper text (`build_claims.py --paper`). E-01, E-08 and F-04 were not matched because of hyphenation at line breaks; checked by hand, verbatim. B-05, C-01, D-06 and E-02 match as words only because of symbols; checked by hand. C-03 read "c axis" where the paper has "c-axis"; corrected. Locations of the Critical and Major claims agree with the paper.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the script reports no problem. The synthesis table was updated for the four severity changes. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Candidate magnetic space groups down to the lowest symmetry were tested and moments along a fit best, so the domains or data do discriminate | partly | answered with evidence: no compared model, domain populations or fit statistics are given (Sec. IV.E), and equal domains make the test impossible; verdict and Critical kept | — |
| D-01 | The .54 result and the all-electron column are disclosed (Sec. V, Table I), and all values stay below 1 meV | yes | none: abstract and Sec. III quote 0.11 and 0.40 and the ordering without that caveat; Major kept | — |
| D-05 | Fig. 4b has B2/\|J3\| ≈ 1.45, well above what is needed; the sign in the text is a typo | yes | none: the value has no computed basis | — |
| D-06 | Another convention or further states were used | yes | none: the ratio J2/\|J3\| does not depend on convention, and no further state is reported | — |
| F-01 | The abstract says "DFT predicting" | yes | none: competing states and the Pnma structure are still not treated | — |
| F-02 | Small energies and field alignment show tunability | yes | none | — |
| F-03 | The text says only "potentially" | yes | none: verdict and Major kept, since the route is offered in the conclusion without a mechanism | — |
| B-04 | The absolute scale is not used by any conclusion | partly | severity lowered, Major to Minor (verdict kept) | Sec. II p. 3 uses only the saturation field and anisotropy; moment direction and order come from neutrons, Sec. II p. 4 |
| C-04 | The conclusion says only "in-plane" | no | severity lowered, Major to Minor (verdict kept) | Sec. III states an in-plane ↑↑↓↓ arrangement and names no axis |
| C-08 | Four reflections evolve smoothly through 10 K | partly | severity lowered, Major to Minor (verdict kept; a caveat on the 10 K feature is missing) | Fig. 2e and Sec. II p. 4; Sec. III claims only q, in-plane order and onset |
| E-01 | The altermagnetism argument is non-relativistic, where the degeneracy holds | partly | severity lowered, Major to Minor (verdict kept) | Sec. II p. 6 and Fig. 4a treat splitting without SOC; Sec. I p. 2 and Sec. III stand |

Physics checked independently: the interference argument of C-02 (holds for equal domains); the absence of inversion combined with time reversal in ++−− order on the 2a sites (inversion centres lie only at z = 0 and c/2, and neither maps the pattern onto plus or minus itself; E-01 holds); and the energy algebra of D-04 to D-06 (holds).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said polarization analysis would settle the sequence; with equal domains it cannot (C-007) | Settling measurement is now one with unequal or single domains | group_C, 05_methods, 06_synthesis | C-02, C-04, C-08 | no |
| 2 | The equal-domain condition was missing from the summary statements; φ does not drop out in a single domain | Condition stated | group_C, 06_synthesis, claims.json | C-02 | no |
| 3 | C-008 presented without saying that no collinear period-4 fit is shown | Added | group_C, 06_synthesis, citations.json | C-02 | no |
| 4 | Severity above the rubric's test | B-04, C-04, C-08, E-01 Major to Minor; main problems renumbered | group_B, C, E, 06_synthesis, claims.json | B-04, C-04, C-08, E-01 | no |
| 5 | D-07 summary asserted that the in-plane coupling sets much of TN, which is not shown | Reworded | group_D, claims.json | D-07 | no |
| 6 | Claim text C-03 not verbatim | "c-axis" | 02_claims_registry, group_C, claims.json | C-03 | no |
| 7 | "x 10 (meV)" described as the label of one point; it is the axis label | Reworded | 06_synthesis | F-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (that Zhang et al. report a structural transition near 4 GPa rests on the account in C-009; F-01 does not rest on it alone); C-018 (author-list mismatch of ref. 6, from the record only).
