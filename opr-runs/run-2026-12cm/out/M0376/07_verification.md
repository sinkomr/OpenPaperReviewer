# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 13 of 15 entries match. C-014 and C-015 (NIST database DOIs) have no record in the registry queried. Titles that the script could not find in the reference text (C-004, C-006, C-010, C-011) were compared by hand and agree (shortened or subscript differences).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Anders, corrigendum to Ref. [33] | metadata | could not open | - | kept as unverified; no claim rests on it |
| C-014 | NIST-JANAF tables | none (host refused by network settings) | could not open | - | kept as unverified; C-02 confidence lowered to Low |
| C-015 | NIST Atomic Spectra Database | none | could not open | - | kept as unverified; the value used is the paper's own |

Valid: C-001 to C-012 (12 sources). Reopened in this phase: the abstracts of C-004 to C-009 and C-012; the downloaded texts of C-001, C-002, C-003, C-010 and C-011 were searched for the statements used. Entries added: C-012 (Frey et al., named in the C-04 block without an entry), C-013, C-014, C-015.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3, E-01 | WS2 22 nm/h, 11 nm in 30 min | 22.0 nm/h, 11.0 nm | 4.0e16 / 1.82e22 cm^-3 = 2.2e-6 cm/h | yes |
| I-3, E-01 | film 4.9 nm, ratio about 0.3 | about 4.8-4.9 nm, 0.29 | dark band about 305 px against 318 px = 5 nm; 1.8e16 / 6.1e16 | yes |
| I-3, E-01 | Scherrer about 4.5 nm | 4.4 nm | 0.9 × 0.15406 / (0.0314 × cos 6.25°) | yes |
| E-01 | ratios 0.84, 0.66, 0.59, 0.68, 1.73 | same | Table S2 (ii)/(i) | yes |
| I-2, D-05, E-01 | ZnS 1.8e17 and 2.2e17 Zn cm^-2 h^-1 | 1.77e17, 2.23e17 | thickness × 2.53e22 / 5 h | yes |
| E-03 | Mo ratio 0.30 | 0.295 | 1.90e22 / 6.45e22 | yes |
| B-03, B-04 | a(WS2) 3.01-3.04 Å, -4 % | same | 110 at 61.0°: 3.04; 200 at 72.4°: 3.01 | yes |
| A-06 | 1-3 % | 1.0-2.3 %, 1.4-3.4 % | 0.068 and 0.100 mg/h over 3-7 mg/h | yes |
| C-02 | 2.74, 0.54, 5.5, 1.1, 5.9, 5.6 eV | same | arithmetic on recalled enthalpies | yes (inputs unverified) |
| D-02 | spacings below wurtzite by about 2 % and 1 % | 2.2 %, 1.0 % | 002 at 29.15° and 28.8° against 28.5° | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text by `build_claims.py`: 35 exact, 5 as words only (B-02, B-03, B-08, C-02, E-03; symbols and subscripts, read against the paper and unchanged), none missing. Source quotations of C-001, C-002, C-003, C-004 to C-009 and C-012 were found in the opened text.

## 4. Consistency

`claims.json` was built from the registry and blocks. After the corrections below, the synthesis Appendix A was updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The two supplies have separate settings and the ICP cell and cathode are separate | yes, in the block | none: the fluxes at the substrate are still unmeasured | — |
| B-03 | Table S1 and S1: c expansion and a contraction are known for sputtered TMD films; reflections match the 2H patterns | partly | answered with evidence (block, I-4): the contraction report is for MoS2 and no composition is measured | — |
| B-08 | Same conditions on an amorphous substrate, so self-orientation should carry over | yes | none: no structural data on polyimide | — |
| B-09 | The phrase only contrasts the feed with H2S | no | severity lowered Major to Minor | Abstract and Sec. 3 make no hydrogen-free claim, so dropping the phrase at the end of Sec. 2.1 leaves every conclusion as it is |
| C-01 | Ar metastables exceed the S ionization energy; the limit is stated (Experimental Section) | yes, I-1 | none: Sec. 3 states the effect without the limit | — |
| C-03 | Sec. 1: S8 reacts poorly and needs high temperature (Refs [4,5]) | yes, for Sn [C-002] | none: no control for these materials | — |
| C-04 | A corroborating remark; Sec. 3 rests on WS2 and MoS2 | no | severity lowered Major to Minor | Sec. 3, first characteristic, uses WS2 and MoS2 growth, not wurtzite ZnS; C-01's gap is already counted there |
| C-05 | The sentence is about oriented layered films; Refs [31,32] are called only crystalline | no | verdict Contradicted to Partially Supported; severity Major to Minor; confidence High to Medium | Sec. 2.1, p. 6 ("Crystalline TMD films have been obtained at 300 °C") and Sec. 1, p. 2 (800 °C; 400 °C with poor orientation). The abstracts of C-004 and C-005 do not show parallel orientation, and Abstract and Sec. 3 claim only growth at 300 °C |
| D-05 | Both changes raise S:Zn, as intended | no | answered in the block; confidence High to Medium; verdict and severity kept | — |
| E-01 | The rate films were 5 h runs, not the 30 min TEM film; the method is stated in Table 2 | yes | none | — |
| E-03 | Table 2 says apparatus and conditions differ | yes | none: Sec. 3 repeats "several times" without that caveat | — |
| E-04 | Source geometry and gas flow keep sulfur from the target (Sec. 2.3) | yes | none: no target diagnostic | — |
| F-03 | "Can serve" is a forward-looking statement | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 rated Contradicted on sources that do not show oriented films | Partially Supported, Minor, Medium; former I-6 moved to minor points, I-7 renumbered | group_C, synthesis, ref_31, ref_32, claims.json | C-05 | yes |
| 2 | B-09 and C-04 severity above the rubric's test | Minor; moved to minor points; I-1 and I-4 retitled | group_B, group_C, synthesis, claims.json | B-09, C-04 | no |
| 3 | The paper's own note of an a contraction with c expansion (S1) was not mentioned | added | group_B, synthesis | B-03, B-05 | no |
| 4 | C-02 confidence Medium on recalled inputs | Low | group_C, synthesis, claims.json | C-02 | no |
| 5 | D-05 confidence High on a judgement experts might weigh differently | Medium | group_D, synthesis, claims.json | D-05 | no |
| 6 | I-6 (old I-7) said one new film had a measured composition | two ZnS films | synthesis | F-03 | no |
| 7 | Four sources lacked table entries; "et al. et al." in Appendix B; unverified H2S ratios not flagged in the synthesis | added and fixed | citations.json, synthesis | C-02, C-04, E-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-013 (that Ref. [33] has a corrigendum, from its record only); C-014 and C-015 (enthalpy check in C-02). Within confirmed sources, the W ratio from Ref. [6] and the Sn ratio from Ref. [11] could not be checked (E-03), nor the 700 °C statement of Ref. [8] (C-07). The ZnO lattice comparison in D-02 and I-4 is from recall and is offered only as a hypothesis.
