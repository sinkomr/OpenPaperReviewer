# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Baltz et al., Rev. Mod. Phys. 90, 015005 | full text of the preprint (1606.04284v2) | could not open (published version; the 1 % fraction is not in the preprint) | — | kept as unverified; D-09 does not rest on it |
| C-012 | Ishii et al., J. Phys. Soc. Jpn. 87, 013602 | abstract | error (year given as 2017; record says 2018) | misattributed | year corrected; status corrected |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011 (10 sources).

Record lookup: first run 10 matches and 2 mismatches (C-011 had no year, now added; C-012 above); second run 12 matches. Quotations were matched against the local preprint texts (C-005 and C-010 by eye, two-column layout) and against OpenAlex abstracts fetched again (C-002, C-004, C-006, C-007, C-012). C-002 was read as an abstract only; the A-02 verdict (Contradicted, Minor, Medium confidence) rests on it, and the sizes of the jumps were not compared.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, I-3 | 3.7 S/cm | 3.69 | 1000/34.7 - 1000/39.8 = 28.82 - 25.13 | yes |
| D-09 | 360 S/cm; 2.2 times; about 2 % | 360; 2.17; 2.2 % | 3.6/0.01; 360/166; 3.6/166 | yes |
| D-01, C-03 | 7 %, 15 % | 6.9 %, 14.7 % | 37.1/34.7; 39.8/34.7; values reread from Fig. 5(a) | yes |
| D-03, I-1 | TN 3.08, 3.26, 3.38 K; about 60 % | 3.05, 3.25, 3.36 K; 65 % | inset midpoints at 600 dpi; 0.20/0.31 | yes, within +/- 0.04 K |
| D-03 | 1/1200 | 1/1200 | 30 MPa / 25 kPa | yes |
| C-06 | mean cos^2 1/3 to 1 and to 2/3; M 0.035 muB at 2.1 K | same | (1 + 3/9)/4 = 1/3; (2/sqrt6)^2 = 2/3; Fig. 5(b) reread | yes |
| B-05, I-4 | about 2.4 K | 2.37 K | 0.0222 chi_s = 1; chi_s 52.2 at 2 K and 34.5 at 3.2 K from the crystal-field script, 1/chi interpolated | yes |
| B-04 | C44 42.68 GPa at 3.5 K | 42.68 | crystal-field script rerun | yes |
| B-07 | 15.6 J/K mol | 15.6 | eight-level entropy, levels 0 and 71 K, at 50 K | yes |
| A-05 | 0.14 muB | 0.144 | 10.9^2 x 0.06717 / (3 x 18.5) | yes |
| B-10 (added here) | 19.5 degrees | 19.5 | asin(1/3), (11-1) against the (111) plane | yes |
| A-01 | resistivity about 20 times smaller | about 20 above TN, about 50 below | preprint Fig. 1: 0.3 and 0.7 against 6 and 35 mOhm cm | wording corrected |

## 3. Quotations

All 36 claim texts were compared with the paper's text: 35 match exactly. D-01 is split by Table I and a page break; it was checked by hand and is verbatim (Sec. II D).

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | Zero-field resistivity is larger after a field is applied, and the bulk is unchanged at zero field (Sec. II D) | no | answered with evidence: data not supplied; field changes lattice and magnetic structure (C-001) | — |
| E-02 | Topology follows from AFTI symmetry plus conducting walls | yes (D-04, E-01) | none | — |
| A-03 | A fivefold jump implies a gap | yes | none | — |
| B-06 | Strong Gamma-5 softening and hardening at TN | yes | none | — |
| B-09 | The sentence only says "suggesting", and the axis is not used in the conclusions | no | severity lowered, Major to Minor | Abstract and Sec. IV state no axis; Sec. II B takes m//<111> from magnetization (Fig. 3(c)), so the conclusions stand without the inference |
| B-10 | Earlier data show only that m is not perpendicular to (111) (Sec. II B) | no | answered: a <111> moment is 19.5 degrees off that plane and no comparison with intensities is shown | — |
| C-02 | Crystal as grown; earlier study found balanced domains | yes (C-01, C-02) | none | — |
| C-03 | Sec. II D and Table I give the expected domains under [1-10] | in part | block reworded to say this is symmetry argument, not measurement | — |
| C-06 | Stated as expected, consistent with Fig. 4(a) | yes | none | — |
| D-02 | Higher TN should mean a larger bulk change under [111] | yes | none | — |
| D-03 | Residual 25 kPa keeps TN raised; the order is very sensitive | yes | none | — |
| D-05 | The supplement holds the data | yes; main-text statement was missing | block and I-5 now report it | — |
| D-06 | Offered only as a suggestion | yes | none | — |
| D-07 | "Crudely estimate", "under this assumption" (Sec. II D) | yes; Sec. IV drops the assumption | none | — |
| D-08 | Order-of-magnitude comparison | yes | none | — |
| D-09 | Smaller wall fraction only strengthens it | yes (wall origin assumed) | none | — |
| E-03 | The abstract calls the material a candidate | no | severity lowered, Major to Minor | Abstract and Sec. IV say "candidate"; every conclusion stands once the Sec. III B sentence is conditional |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The paper's field-history argument against a bulk origin was not addressed | added and answered | group_D, 06 | D-04, D-05 | no |
| 2 | B-09 rated above what it does to the conclusions | Major to Minor; moved to minor points | group_B, 06, claims.json | B-09 | severity only |
| 3 | E-03 likewise | Major to Minor; moved to minor points | group_E, 06, claims.json | E-03 | severity only |
| 4 | B-10 did not answer the authors' argument and overstated what the preprint's main text lacks | reworded, geometry added, summary updated | group_B, claims.json | B-10 | no |
| 5 | C-03 omitted the paper's stated expectation for [1-10] | added | group_C | C-03 | no |
| 6 | Resistivity ratio to [43] given only as "20 times" | both regimes stated | group_A, ref_43 | A-01 | no |
| 7 | Year of ref. [36] | 2018 | citations.json, ref_36, 01, 06 | B-05 | no |

The 02 registry needed no change. Final sweep: no source was removed or marked unsupported, so no use of one remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the 1 % wall volume fraction attributed by the paper to ref. [60]; D-09). Also not confirmed, although their sources are: the 0.77 S/cm value for Nd2Ir2O7 (D-08), not found in the C-007 abstract or the C-008 preprint. Neither carries a Contradicted verdict or a Critical severity.
