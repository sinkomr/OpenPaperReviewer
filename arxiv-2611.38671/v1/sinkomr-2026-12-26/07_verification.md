# Verification log

Done in a fresh context: yes
Web access: yes (records looked up by identifier; source texts read from the copies saved during the review)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Li et al., J. Alloys Compd. 916, 165460 (2022) | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001, C-003, C-004 (3 sources). All four records match the lookup (for C-001 the reference gives a shortened title, compared by hand). The quotations for C-001, C-003 and C-004 were found in the saved texts. The Pb critical field and Tc are recalled values, labelled as such in the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, Fig. 5(c) | -18 % at 20 K, 9 T | -18 % | (0.0175 - 0.0213)/0.0213; image at 500 dpi | yes |
| E-05, Fig. 5(d) | -16 % at 15 K | -15 % | (0.124 - 0.1465)/0.1465 | yes, within reading error |
| E-05, synthesis I-1 | 8-10 K positive MR "modest" | +48 % (10 K), +19 % (8 K) | 0.0130/0.0088; 0.1125/0.0945 | no: values now given |
| E-05 | (not stated) MR at 20 K below 3 T | +18 % near 1.5 T | 0.0251/0.0213 | added |
| E-04 | -25 %, -31 % | -25 %, -32 % | 0.0235/0.0316; 0.158/0.231 | yes |
| B-04, Fig. S1(c,d) | 3.85, 3.57 µB/f.u. | 3.87, 3.57 | 55 % and 51 % of 7 µB | yes |
| E-11, Fig. S3 | 500 Oe: 0.033-0.047; 1000 Oe and above weak | 0.033-0.050; 1000 Oe 0.068-0.071; 2000-5000 Oe 0.074 | polar radius against the 0.08 ring, 300 dpi | partly: block corrected |
| C-01, Fig. 4(d) inset | step 0.7-1 µB/Eu | consistent | chi_ab(20.5 K, 0.05 T) about 8 emu/mol/Oe x 500 Oe = 0.7 µB | yes |
| C-01, C-04, Fig. 3(b) | (new) signal at 30 K, 100 Oe | 0.05 µB/Eu | 2.7 x 100 / 5585 | used in defence |
| C-02, D-07, Table I | Eu(1) on 3b between two Zn blocks | confirmed | Zn(1) planes at z = 0.460 and 0.540, As(1) at 0.471 and 0.529; nearest Cu planes 0.355 and 0.645 (9.6 Å); Eu(2) at 0.5 ± 0.108 (7.14 Å). 3b of R-3m has -3m symmetry; 6c has 3m | yes |
| E-10 | 0.67; 0.47; mobilities 30 and 9 | 0.674; 0.467; 30 and 9.3 | 227.5/337.3; 2.8/6.0; 1/(n e ρ) | yes (summary "0.68" made 0.67 where present) |
| A-01 | 7.21 g/cm3 | 7.213 | 6 x 494.10/(682.52 x 0.60221) | yes |
| A-03 | As 6.78; Cu 2.09 | 6.79; 2.09 | means of seven regions | yes |
| C-10 | 8.0 µB | 8.03 | sqrt(8 x (300 - 22.7)/34.5) | yes |

## 3. Quotations

All 48 claim texts were run through the claim check: 23 exact, 21 matching as words only, 4 not matched (C-02, C-05, C-11, E-09). Words-only matches come from subscripts, symbols and line breaks. C-02 was checked by hand: the sentence is verbatim and is split by Fig. 3 and a page break (Sec. III.B). C-05, C-11 and E-09 are not behind Major findings and were not all checked by hand. The D-07 claim text was shortened to the verbatim clause on inversion symmetry, so that it carries one verdict (the carrier half is E-10).

## 4. Consistency

After the changes, blocks, synthesis appendix and `claims.json` (rebuilt from registry and blocks) agree. Group summary counts for C and E were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Each compound has its own sharp transitions and no parent heat-capacity peak; SCXRD confirms the phases | no | severity lowered to Minor | Fig. 3(a,b) against Fig. 3(c): no peak at 19.0 or 33.8 K; conclusions stand once phase identity is documented |
| A-07 | The text says part may come from Cu/Zn mixing | yes | none; Sec. IV still states directional charge transfer | — |
| A-09 | These are offered as criteria drawn from general theory | yes | none; Sec. IV states the exclusion as established | — |
| B-02 | Structures are said to need neutron diffraction | yes | none; the abstract states AFM-to-AFM without the caveat | — |
| B-04 | A caption remark; no result uses the 1212 mass | no | severity lowered to Minor | Sec. III.B and IV conclusions use ordering temperatures (Figs. 3a, S2), not the 1212 moment |
| C-01 | The step cannot be the 34 K impurity: chi is small above 24 K | no | answered with evidence; the impurity alternative dropped; verdict and severity kept, because canting is not determined and the abstract asserts it | Fig. 3(b) |
| C-02 | The sites are still inequivalent with distinct environments | partly | severity lowered to Minor | Table I and Sec. III.B: Eu(1) and Eu(2) remain distinct, so the conclusion stands once the sentence is corrected |
| C-03 | Eu(2) lacks inversion and differs from Eu(1) | yes | impurity alternative removed; kept Major | — |
| C-04 | The paper's data show the 34 K phase is too weak to give the response | no | verdict raised to Partially Supported, severity lowered to Minor | Fig. 3(b): chi_ab about 2.7 at 30 K against 21 at 20.5 K |
| C-07 | The label is secondary and structures are said to need diffraction | no | severity lowered to Minor | Sec. III.B (last paragraph) and Sec. IV state the need; no headline claim uses the label |
| D-01 | TN and chi differ between the two compounds | yes | kept; similar saturation fields noted | — |
| D-02 | TN values lie between the parents | yes | none | — |
| D-05 | "Disorder-free" means no chemical substitution | yes | none; the abstract ignores the faults and mixing the paper reports | — |
| D-06 | TN and Hall density differ | yes | none | — |
| D-07 | Eu(2) does lack inversion | yes | none: 1212 Eu lacks it too, so the extra layer cannot be the cause of the contrast | — |
| E-02 | Carrier densities near 10^21 cm^-3 far exceed those of bulk EuZn2As2 | partly | none: this makes the assignment plausible, not shown; a headline claim that stands only in a narrower form is Major | — |
| E-05 | Positive MR dominates at the lowest temperatures, and at 20 K it is positive at low field | partly | answered with evidence; kept Major, as the 9 T value is negative at 15-20 K | — |
| E-10 | The paper claims dilution, not that it is the only cause | yes | none; headline rule | — |
| E-11 | The caption refers to the high-field curves; the main text draws nothing from Fig. S3 | no | verdict changed to Partially Supported, severity lowered to Minor | Sec. III.C rests on Fig. 5(c,d); Fig. S3 is not cited in the main text |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | EuCu4As2 offered as a likely source of the 3446 low-field step, against Fig. 3(b) | alternative removed, evidence stated | group_C, synthesis, citations.json | C-01, C-03, C-04 | C-04: Unsupported to Partially Supported |
| 2 | Superconducting Pb named as the likely cause of the Fig. S3 drop, although the values lie below the zero-field data of Fig. 5(d) | cause stated as unknown | group_E, 05_methods, synthesis | E-11 | Contradicted to Partially Supported |
| 3 | 10 K MR called modest; 20 K low-field positive MR omitted | values given | group_E, synthesis | E-05 | no |
| 4 | Severities that leave every conclusion standing were rated Major | lowered to Minor | groups A, B, C, E, synthesis | A-02, B-04, C-02, C-04, C-07, E-11 | no |
| 5 | D-07 claim text held two statements | shortened | registry, group_D | D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the original report on EuCu4As2). The paper's description of that compound, including TC = 34 K, was checked only through the secondary statement in C-003; no verdict rests on C-002.
