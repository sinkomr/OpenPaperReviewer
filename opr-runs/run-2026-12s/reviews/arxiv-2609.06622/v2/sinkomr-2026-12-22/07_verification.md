# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Drenner et al., BaTa2S5 (2019) | metadata | could not open | none | C-06 stays Cannot Evaluate |
| C-007 | Benjamin et al., MgTa2S5 (2021) | metadata | could not open | none | C-06 stays Cannot Evaluate |
| C-008 | Wu and Li (2021), correction notice | metadata | could not open | none | only the notice on the record is stated; no claim depends on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records of all eight were looked up and agree. Four arXiv reference strings lacked a year, which the record lookup reported as a mismatch; the years were added. Quotations of C-002 to C-005 match the downloaded text mechanically; the C-001 quotation was checked by hand (accented letters differ in encoding). The C-001 statements used for B-03, F-04 and A-01 (3 to 4.2 nm moiré wavelengths, approximate 2D versus 1D left open, similar Sr:Ta, inconclusive sulfur, no superconductivity reported) and the C-002 statements used for F-02 (screening near 2.3 K, T* = 2.5 K, Meissner transition at 1.49 K) were found in the source text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, D-03 density | 5.29 g cm⁻³ | 5.29 | (3020/8) / (N_A × 118.56 Å³) | yes |
| F-02 ideal χg | -1.50×10⁻² | -1.505×10⁻² | -1/(4π × 5.29) | yes |
| F-02 batch 4 crystal | 4-7 % | 4.5-6.5 % | 0.67 and 0.98×10⁻³ / 1.505×10⁻² | yes |
| F-02 loose, tape | 2 %, 0.2 % | 1.8 %, 0.23 % | 0.265×10⁻³ and 0.34×10⁻⁴ / 1.505×10⁻² | yes |
| F-02 pellet | about 90 % | 92 % | 1.38×10⁻² / 1.505×10⁻² | yes (background not subtracted) |
| E-01 limit and ratio | 0.334; 19 | 0.3345; 19.1 | 3 × 8.314 × 40.5 / 3020; 6.4 / 0.3345 | yes |
| A-02 S/Sr against 3.6 and 3.76 | 3.14-3.31 | 3.14-3.32, mean 3.27 (-9 %, -13 %) | SI Fig. 1g table | yes |
| D-02 molar to mass | 0.96, 0.66×10⁻³ | 0.960, 0.662×10⁻³ | 2.9/3020, 2.0/3020 | yes |
| D-05 ratio | 12 | 11.8 | 7.1 / (1.505×10⁻² × 40) | yes |
| B-02 spacings | 1.47, 1.70 nm | 1.47, 1.70 nm | 1/0.68; 2/(√3 × 0.68) | yes |
| C-08 factor | 3.1 | 3.07 | 0.295 / 0.096 | yes |

Figures looked at again: Fig. 4, Fig. 5, Fig. 6, SI Fig. 1g, SI Fig. 7.

## 3. Quotations

All 41 claim texts were matched against the non-layout text: 40 exactly. D-06 is broken by a typeset symbol in the extraction and was checked by hand against p. 10: verbatim. Quotations inside the Major and Critical blocks were read against the text; no other quotation was systematically checked.

## 4. Consistency

The scrutiny blocks, the synthesis table and `claims.json` agreed on entry and agree after the changes below (`claims.json` was rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Critical) | The pellet shows near-full shielding in ZFC and FC (SI Fig. 7g); the 3 K heat-capacity anomaly matches the upper step; Fig. 4e shows a very large moment; signals still grow below 1.8 K | pellet and low temperature yes; the other two no | answered with evidence; Critical kept. The pellet is undescribed, turns down near 2.1 K and depends on the unit convention; Fig. 4e exceeds full shielding; the 3 K anomaly is not at 2.5 K. Superconductivity as such is judged separately (F-01), so the bulk part does not stand. A reader who counts the pellet as bulk evidence would rate this Major: confidence stays Medium | — |
| F-03 (Major) | The sentence claims one independent line, beside heat capacity and the pellet | yes | none | — |
| A-01 (Major) | Satellites, STEM alternation and EDX Ta/Sr of five crystals fit the family and exclude bulk SrTa2S5 in those pieces | largely | none: the measured pieces are not characterised; a headline claim holding in narrower form is Major | — |
| A-03 (Major) | Real-space registry drift (Fig. 2e) and satellites show a composite, mismatched structure; p. 4 and p. 9 already state that refinement is missing | yes | none: the abstract says "establishes" the structure; headline rule gives Major | — |
| B-03 (Major) | p. 7 says only "consistent with"; 1.4 nm could be a harmonic of the moiré | yes | none: abstract and conclusion state the cause without the hedge | — |
| E-02 (Major) | The anomaly sits at the upper resistive step (Fig. 6 caption, Fig. 4c) and is large for a minor phase | temperature match no | answered with evidence; Major kept: no field run, and nothing separate at 2.5 K | — |
| F-04 (Major) | "Emergent" means seen in this material; p. 12 leaves the mechanism open | partly | none: the abstract says "establishes" | — |
| E-01 (was Major) | A unit slip; no conclusion uses absolute values | no | severity lowered to Minor | p. 11 rests on a change in temperature dependence near 3 K and derives no γ or ΔC, so a unit correction leaves it standing; the evidential weakness is carried by E-02 |
| C-09 (was Major) | The 2D label is a passing reading; no headline rests on it | no | severity lowered to Minor | p. 11 sentence only; abstract and conclusion do not use it, and p. 12 lists anisotropy for further study |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 judged Contradicted although the claim allows about 10 % deviation and S/Sr is 8-13 % low | Partially Supported | registry source, group_A, claims.json, synthesis | A-02 | yes |
| 2 | D-02 judged Contradicted although Fig. 4d and SI Fig. 7a, b have the expected order; the conflict is between labels in two figures | Partially Supported | group_D, claims.json, synthesis | D-02 | yes |
| 3 | E-01 severity did not follow the severity test | Minor | group_E, claims.json, synthesis | E-01 | no |
| 4 | C-09 severity did not follow the severity test | Minor; I-5 moved to the minor list | group_C, claims.json, synthesis | C-09 | no |
| 5 | E-02 did not mention that the 3 K anomaly matches the upper step, and argued from Cp/T above 3 K, which does not follow | sentence removed, match stated and answered | group_E, claims.json, synthesis I-2 and summary | E-02 | no |
| 6 | F-02 did not answer the Fig. 4e or 3 K replies; summary wording | added | group_F, claims.json, synthesis I-1 | F-02 | no |
| 7 | arXiv references without year | years added | citations.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 and C-007 (successive transitions in BaTa2S5 and MgTa2S5; claim C-06, Cannot Evaluate); C-008 (content of the correction to ref. 29 not read). For C-001 and C-002 only preprints were read. The unit convention of SI Fig. 7 cannot be settled from the paper.
