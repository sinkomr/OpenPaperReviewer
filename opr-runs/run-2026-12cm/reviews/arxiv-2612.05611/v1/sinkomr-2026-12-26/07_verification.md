# Verification log

Done in a fresh context: yes
Web access: yes (some publisher hosts unreachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Compton and Matthias (1959) | metadata | could not open | none | kept as unverified; A-06 stays Cannot Evaluate |
| C-008 | Mitric et al. (2009) | metadata | could not open | none | kept as unverified; D-06 stays Cannot Evaluate |
| C-009 | Kim et al. (2010) | abstract | could not open (expression not in abstract) | none | unverified; no finding rests on it |
| C-011 | Mondal et al. (2026) | metadata | could not open | none | unverified; no finding rests on it |
| C-013 | Checkelsky et al. (2024) | metadata | could not open | none | E-07 reworded so that it does not rest on the source's content |
| C-014 | IEC 60404-1 | none | could not open | none | marked unverified in B-08 and in the limits |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-010, C-012 (8 sources). No source was found misattributed, unsupported or nonexistent.

C-001 to C-005 and C-009 abstracts were fetched again from OpenAlex; C-006 Fig. 5 was viewed again. The record lookup (`verify_citations.py`) on the final table gave 12 matches and 2 with no DOI (C-006, C-014). C-010 to C-014 were added because they were cited in phases 1 to 3 without a table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-2 | 0.76, 0.52 vs 0.33 muB; factors 2.3, 1.6 | same | Tables S2, S3; 0.76/0.33, 0.52/0.33 | yes |
| E-04, I-3 | SmIr2 spin 5.00 to 3.64, orbital -2.52 to -3.12 | same | Table S2, U = 6.5 | yes |
| E-04 | SmRh2 behaves alike | spin yes; orbital not monotonic | Table S3 | no, corrected |
| C-02, I-4 | free ion 0.845; SmIr2 about 30 % low | 0.845; 28-34 % | (2/7)sqrt(35/4); 1-0.607/0.845, 1-0.56/0.845 | yes |
| C-04 | 3.28 and 3.78 muB | same | g = 52/63; times sqrt(63/4); times sqrt(8/6) | yes |
| C-04 | excited term 4 %, 8 % at 300 K | 4.4 %, 7.6 % | 7.2e-5/1.65e-3; 5.8e-5/7.6e-4 | yes |
| C-03 | 0.769, 0.795, 0.566, 0.014 | same | sqrt(8C); 4 dC/mu | yes |
| B-03 | SmRh2 FC M at 20-23 K 0.201, 0.169, 0.128, 0.082; shift 1.2 K | 0.188, 0.152, 0.107, 0.073; shift 0.8-1.1 K | vector markers of Fig. 2(a), axes from tick positions; chi x 10^4 Oe / 5585; isotherms of Fig. 4 re-read and agree | no, corrected |
| B-03 | SmIr2 agrees to 1 % | 2-7 %, 0.25 K or less | same, Fig. 2(d) | no, corrected |
| D-05 | nuclear term 0.002 J/mol K at 2 K | 0.0021 | R x 1.0e-3 / 4 | yes (constants recalled) |
| D-07 | 4.3, 6.0 mJ/mol K2 | 4.32, 5.96 | 2.359 x N(EF)/2 | yes |
| D-08 | 1.79 R is 7-17 % above the curves | 7-21 % | 1.79/1.68 to 1.79/1.48 | no, corrected |

## 3. Quotations

All 39 claim texts were matched against the reading-order text: 38 exact, 1 (C-05) not found by the script. C-05 was checked by hand: it is verbatim in abstract sentence 4; the extraction drops the line-break hyphen of "spin-orbit". Quoted phrases inside the blocks were not all matched one by one.

## 4. Consistency

Verdict, severity and confidence agree between blocks, the synthesis table and `claims.json` (rebuilt from the blocks; validator run afterwards). `00_extraction.md` listed seven headline claims while the registry has six; the list was brought to six.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | p. 3 and Fig. 1 already say the pyrochlore net is formed by the transition metals, so "magnetic network" is loose wording and no conclusion repeats it | partly | none; severity kept at Major because it is a headline abstract claim that stands only in a narrower form (rubric rule). Borderline: a reader who does not count it as headline would rate it Minor | — |
| C-02 | p. 5 names crystal fields and J mixing; Sm intermetallics often show reduced moments (C-002) | yes, in part | answered in the block: possible, not calculated for SmIr2 | — |
| E-01 | p. 9 says the moments exceed experiment, the comparison is qualitative, XPS is at room temperature, SmRh2 agrees worse; SmIr2 may not be saturated at 5 T | yes, after additions | answered with evidence; the abstract and conclusions ignore these caveats, so Major stands | — |
| E-04 | SmRh2 spin moment rises from about 0 to 4.9 muB between J = 0.5 and 0.75 eV | no | answered: metastable quenched solution, and the net moment rises there | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | SmRh2 and SmIr2 1 T FC values digitized about 0.015 muB too high for SmRh2; shift and agreement overstated | recomputed values; shift about 1 K; SmIr2 within 0.25 K | group_B, 05, 06 | B-03 | no |
| 2 | SmRh2 orbital moment said to behave like SmIr2's; quenched exception not stated | wording and summary | group_E, 06 | E-04 | no |
| 3 | The paper's own caveats on the DFT-XPS comparison missing from the finding | added | group_E, 06 | E-01 | no |
| 4 | Entropy shortfall range; SmIr2 Cp at 2 K | 7-21 %; about 0.3 J/mol K | group_D | D-08, D-05 | no |
| 5 | Five cited sources missing from the citations table; IEC threshold given from recall | added C-010 to C-014 | citations.json, 06, group_A, group_B, group_E | A-06, B-08, E-07 | no |
| 6 | Elliott report without year or number | CONF-405-32 (1964) | citations.json | A-06 | no |
| 7 | Bozorth et al. [19], which may bear on SmIr2 prior work, not considered under A-06 | noted | group_A, 06 | A-06 | no |
| 8 | Headline count in extraction; gamma comparison stated without its assumption; small wording | corrected | 00, 06, group_C | C-02, C-04, D-07 | no |

No severity was changed. Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (whether a bulk SmIr2 lattice constant exists, A-06), C-008 (Sm2O3 ordering, D-06), C-009 (source of Eq. 2; nothing rests on it), C-011 (Debye comparison; nothing), C-013 (flat-band citation, E-07; the verdict rests on the paper's figures), C-014 (soft-magnet threshold, B-08). No Contradicted verdict or Critical severity rests on an unverified source.
