# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Dressel and Grüner, Electrodynamics of Solids | metadata | could not open | — | kept as unverified; no verdict rests on it |

Valid: C-001 to C-016 (16 sources). All 17 records match the identifier lookup. Quotations for preprint-read sources were matched against the preprint text (C-008: shortened to the part that is not split by a page break); abstract-level quotations against the abstracts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | x = 0 total 0.812 | 0.812 | 0.305+0.236+0.271; 0.305+0.236+0.156 = 0.697 | yes |
| D-03 | area ratio 1.08 | 1.084 | 0.880/0.812 | yes |
| D-04 | ne − nh 0.270, 0.568, ×2.1 | 0.270, 0.568, 2.10 | 0.305+0.236−0.271; 0.308+0.416−0.156 | yes |
| D-06 | 1.8, 3.8 ×10²¹ cm⁻³ | 1.81, 3.81 | 2×0.270/1.858 = 0.291 per cell; /1.61×10⁻²² cm³ (a = 4.61, c = 7.55 Å) | yes |
| D-07 | four to five times below Hall | 4.3, 4.5 | 0.77/0.181; 1.70/0.381 | yes |
| C-02 | 1.7 combined errors | 1.66 | (8.1−4.0)/√(1.7²+1.8²) | yes |
| D-02 | pocket about 30 % larger | 1.30 | 0.61/0.47 (parabolic band) | yes |
| A-05 | Hall ratio 2.2 | 2.21 | 1.70/0.77 | yes |
| D-04 | plasma edge suggests 1.23 | 1.23 | (1.0/0.9)² | yes |

Figure readings rechecked: Fig. 1(b) departure from the guides (about 22 to 28 K); Fig. 3(a,b) plasmon curve near 897 eV higher at x = 0; Fig. 5 (x = 0.25 drawn inside the non-Fermi-liquid and linear-resistivity region).

## 3. Quotations

All claim texts were matched against the paper's text by build_claims.py. D-07 was not matched only because a column break and a figure caption split "resistivity"; checked by hand, verbatim.

## 4. Consistency

claims.json is built from the registry and blocks. The synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | The density does rise; the same paragraph gives ×2.1 | no | claim split (D-04 number, D-11 direction); severity lowered to Major | Sec. III C "an increase by a factor of about 2.1"; the conclusion that density increases survives |
| D-03 | A transcription slip | yes | none | — |
| D-06 | The paper compares compositions, not absolute values | no | severity lowered to Minor | Sec. III C "We therefore compare the change between the compositions rather than the absolute values"; App. A3; the ratio is unaffected by the factor of ten |
| D-07 | As D-06 | no | severity lowered to Minor | same passages |
| A-02 | Linear behaviour at low temperature is what matters | partly | severity lowered to Minor | Sec. I "up to about 20 K"; Fig. 1(b); correcting the range leaves the low-temperature conclusions |
| D-02 | Only the α band is claimed to shift; other shifts are stated as undetermined | partly | severity lowered to Minor | Sec. III C "their energy shifts could not be determined"; Sec. V restricts the rigid shift to the band around M |
| E-02 | Fig. 5 puts x = 0.25 inside the critical fan, so non-Fermi-liquid data agree; the QCP at x = 0 follows [45] | no | verdict Contradicted to Partially Supported; Critical to Major | Fig. 5; Sec. III B "evolution away from the quantum critical point"; the narrower statement that x = 0.25 is more itinerant survives |
| E-06 | The sentence says "suggests"; Sec. IV B states the weaker sensitivity to electronic structure | no | verdict Unsupported to Partially Supported; Critical to Major | Sec. IV B "superconductivity is more sensitive to changes in the electronic structure associated with Ni substitution"; an association survives, control does not |
| A-04, E-05 | T-linearity is the working definition of Planckian (Fig. 5) | yes | none | — |
| B-08, C-02, E-01 | Several probes move in one direction | yes | none | — |
| D-08 | The text only says "natural to expect" | yes | none | — |
| D-10 | kz error is common to both compositions | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Direction and size of the density rise judged as one claim | split | 00, 02, group_D, 06 | D-04, D-11 | D-11 new, Supported |
| 2 | Severities above what the rubric's tests give | lowered | group_A, group_D, 06 | A-02, D-02, D-04, D-06, D-07 | no |
| 3 | E-02 rated as contradicted although published work disagrees on the QCP and Fig. 5 allows non-Fermi-liquid behaviour | re-judged | group_E, ref_16, ref_17, 06 | E-02 | yes |
| 4 | E-06 had a supported weaker form | re-judged | group_E, 06 | E-06 | yes |
| 5 | Source table pending; leftover working notes in the limits | completed | 06 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017, named only as the benchmark for checklist item P-8 (optical fit constraints) and in methods Topic 1.
