# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Zhang et al., MoP4, PRB 111, L140502 | abstract | error | other (quotation not verbatim) | quotation replaced in citations.json and ref_37; the statement it supports is unchanged |
| C-013 | Wu et al., CrP4, Appl. Phys. A 128, 196 | metadata | could not open | none | kept as unverified; no Major finding rests on it |
| C-014 | Zhang et al., Bi2Se3 family, Nat. Phys. 5, 438 | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012 (11 sources).

Record lookup (`verify_citations.py`): 14 of 14 records match. Reopened in this phase: C-001 and C-002 (OSTI abstracts), C-005, C-006, C-007 (abstracts via OpenAlex), C-004 (Table V, p. 107 of the preprint), C-008 (Fig. 1 of the preprint). The recorded quotations of C-003 and C-008 to C-012 were matched mechanically against the preprint copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 (Contradicted) | d(110) = 4.43 A, d(130) = 2.89 A | 4.428, 2.886 | 1/d^2 = h^2/(a sin beta)^2 + k^2/b^2 | yes |
| A-02 | labels 3% and 8% larger; ratios 1.53, 1.45 | 2.8%, 8.5%; 1.53, 1.45 | 4.55/4.428, 3.13/2.886 | yes |
| B-04 (Major) | R at low T about 1.3 times 300 K value, run 1, 34.6 GPa | 1.28 | 0.270/0.211, read at 300 dpi from Fig. 2(a) | yes |
| I-2, B-02, B-03 | maxima 34.6, about 46, about 40 GPa; run 2 metallic above about 110 K at 25.4 GPa | same | read from Figs. 2(b), 3(d) | yes |
| A-01, D-02 | V = 301.7 A3 | 301.66 | a b c sin beta | yes |
| D-02 | published fit puts 301.7 A3 at 2.7 GPa | 2.63 GPa | third-order Birch-Murnaghan with V0 = 307.6, B0 = 132.3, B0' = 2.9 | no: corrected to 2.6 |
| B-08 | WHH about 4.2 T | 4.22 T | 0.69 x 1.3 x 4.7 | yes |
| C-01 | R_H = -9.8e-3 cm3/C | -9.8e-3 | -4.9e-8 ohm m / 5 T | yes |
| C-04 | 2.5e22 per cm3 | 2.50e22 | 1/(2.5e-4 x 1.602e-19) | yes |
| A-03, F-02 | C = 0.024, 6% of sites; Pauli 8.6 T | 0.0242, 6.5%; 8.65 T | mu^2/8; C/0.375; 1.84 x 4.7 | yes |

The digitized refit in D-02 (Minor) was not repeated.

## 3. Quotations

All 35 claim texts were compared with `paper_raw.txt`: 32 matched exactly. E-01, F-01 and F-03 were not matched only because of hyphenated line breaks ("3d-orbital", "long-range"); checked by hand, verbatim. Mislocated: B-05, B-07 (p. 8, not 7), C-02, C-04 (p. 9, not 8), G-03 (p. 3, not 2); passage pages for refs [7], [37], [38], [39], [40], [54], [62] were also corrected. One source quotation was not verbatim (C-007).

## 4. Consistency

Verdict, severity, tier and confidence agree for all 35 claims between the scrutiny blocks, Appendix A and `claims.json`.

## 5. Defence pass

Each severity was re-rated on the rubric's tests. None changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | "Topological insulator" is the symmetry-indicator usage of the catalogue [40], which needs only a direct gap | yes, in E-02 and I-1 | none | — |
| B-04 | The 10 K resistance rises several-fold with pressure and R_H changes sign nearby; "semiconducting-like" is a hedged term | partly (the pressure rise was not addressed) | answered with evidence | — |
| C-03 | p. 11 reports Fermi-surface changes from ambient to 20 GPa coinciding with the anomaly (Figs. S12, S5) | partly | answered: those figures were not seen; verdict kept | — |
| E-03 | The ambient index matches the independent catalogue; the WCC plots are in the supplement | partly | answered: agreement now stated; 30 and 60 GPa unchecked | — |
| G-02 | p. 14 says "To our knowledge"; sputtered Cr films are not a Cr compound | no | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 quotation not verbatim | replaced; status corrected | citations.json, ref_37, 06 | none | no |
| 2 | 2.7 GPa | 2.6 GPa | group_D | D-02 | no |
| 3 | Five claim locations and seven reference passage pages wrong | corrected | 01, 02, group_C, group_G, 04_references | B-05, B-07, C-02, C-04, G-03 | no |
| 4 | Phosphorus Tc trend stated as a plain fall | "falls overall", bump near 140 GPa noted | group_G | G-01 | no |
| 5 | Replies from the paper not answered; p. 14 hedge on priority omitted | added | group_B, C, E, G, 06 | B-04, C-03, E-03, G-02 | no |
| 6 | C-004 use for E-03 and table check not recorded; C-005 "semimetal" is title wording | recorded | citations.json | E-02, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-007 is now corrected, and the earlier wording of its quotation appears only in this log and its note.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (ref. [54]: ambient metallicity and hole-type Hall as prior work, B-01; title calls CrP4 a topological semimetal, E-02 block and B-01) and C-014 (ref. [62]: the paper's analogy to Bi2Se3; no verdict rests on it).

## Addition after the separate verification

The verifier reported, by eye, a possible mismatch between Fig. 3(d) and Fig. 2(b) and did not add it. The reviewing agent (same context as Phases 0-6, not the separate verifier) then compared the two panels cropped from 600 dpi renders and added it to Topic 1 of the methods, the B-03 block and section 4 of the synthesis. This addition was therefore not checked in a separate context. No verdict, severity or confidence changed.
