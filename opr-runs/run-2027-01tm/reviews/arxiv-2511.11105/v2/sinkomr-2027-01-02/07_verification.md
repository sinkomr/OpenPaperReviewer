# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. The two entries below could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Liimatta and Ibers 1989 (ref. [15]) | metadata | could not open | none | keep as unverified; A-04 rests on C-001 and C-003 |
| C-014 | Shao et al. 2020 (ref. [21]) | metadata | could not open | none | keep as unverified; E-03 says it was not opened |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-015, C-016 (14 sources).

Checks: records of C-001 to C-015 matched by DOI lookup (titles with markup compared by hand); C-016 is not in that registry and was confirmed from the Zenodo record. Quotations of sources with local copies matched their text; those of C-004, C-007, C-008 and C-015 were compared with the abstracts fetched again from OpenAlex. Statements behind Major findings and Contradicted verdicts were re-read in C-001 (including Fig. 2), C-003 and C-004, and those attached to C-009, C-011, C-012 and C-013 in the source text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, Topic 3 | c, 250 K: 48 against 199 µΩ cm | 48.3 against 198.7 | 60 × 44 × 8.066 / 21000² Ω cm | yes |
| C-05, Topic 3 | ratios c 1.7, 2.6, 3.8, 4.1, 4.2, 4.1; a 0.87 to 2.3, 1.2 | same | dc from deposit / Eq. (2) | yes |
| C-05 | 49 meV gives 54 µΩ cm | 53.8 | as above | yes |
| C-05 | σ1 37 400 against 12 200 (60 cm⁻¹, 100 K); 19 100 against 5 000 (80 cm⁻¹, 250 K) | 37 355 / 12 156; 19 067 / 5 032; both inside the measured range | deposit | yes |
| C-05 | 1−R deficit 2.6-4 times (c, 100 and 250 K) | 2.6-4.3 | Hagen-Rubens from ρdc at 200, 300 cm⁻¹ and 130 cm⁻¹ | upper end corrected |
| D-03 | 66 listed, 42 expected; 7Ag+5B1g+2B2g+7B3g+2Au+7B1u+7B2u+5B3u | same | site-symmetry counting for 3×4c + 2×8f (positions assumed); density 8.03 g/cm³ for 4 units per conventional cell | yes |
| B-02, E-02 | 0.080, 0.176; anisotropy 6 to 12 | 0.080, 0.176; 5.7 to 12.5 | deposit | yes |
| C-04 | 38 600 and 14 400 Ω⁻¹cm⁻¹ at 200 cm⁻¹ | 38 637, 14 410 | Drude formula | yes |
| C-03 | σ1 ∝ ω/(1−R)² | same | 1−R = (2ω/πσ)^½ | yes |
| A-03 | σ1 minima −120, −745, −169 | −118 to −120, −745, −169 | deposit | yes |
| D-01 | c-axis feature 400-405 cm⁻¹ | 399 | deposit, 10 K | corrected |
| E-04 | c axis 2300-2500 (600-1800 cm⁻¹) | 2125-2578 | deposit, 10 K | corrected |
| C-02 | 0.579 at 100-250 K | 0.579 at 50-250 K | deposit | range corrected |

## 3. Quotations

All 36 registry claim texts were compared with the paper text: 25 exact, 8 as words only (numbers and symbols checked by eye: B-02, B-05, B-06, C-02, C-03, D-01, E-02, E-03), 3 not matched because of column and page breaks (B-04, D-04, E-04), checked on the page images. All are verbatim and correctly located. The quotations from the paper inside the blocks of Major findings were checked.

## 4. Consistency

Before the corrections no claim differed between block, synthesis table and `claims.json`. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | "Consistent" is qualitative, and the paper says 1/τ is uncertain | only the error bars | answered with evidence; Contradicted, Major kept: one of the c-axis datasets is off by about four, so the c-axis scattering rates or ρa/ρc need support | — |
| E-02 | The claim is limited to σ1 along a and c and to "apparent" traces; by the paper's criterion (sharp peaks or onsets) there are none | no: the narrower form given was in substance the claim | verdict raised to Supported, severity Major to none | Sec. III, p. 4, "in σ1(ω) in a and c directions" and the sharp-peak criterion; Abstract, "along the a and c crystallographic axes". The observation survives; the dimensionality conclusion stays under F-03 to F-05 |
| F-03 | The calculation has open orbits along b and 3D pockets, and it matches the optics | partly | answered with evidence; Major kept | — |
| F-04 | "Clear" is a qualifier, and the sheets are strongly warped | yes | none: the paper's own p. 5 description of 2D sheets tied to the chains is a signature in the calculation | — |
| F-05 | Metallic along a and c, 3D pockets reported in ref. [8] | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 was marked down for what the claim does not say | Supported; I-2, headline table, appendix and section 2 updated | group_E.md, 06_synthesis.md, ref_18.md, claims.json | E-02 | yes: Partially Supported, Major to Supported |
| 2 | C-05 did not answer the qualitative reading or the stated caveat | reply added | group_C.md | C-05 | no |
| 3 | F-03 and I-2 did not mention the calculated open orbits along b | added | group_F.md, 06_synthesis.md | F-03 | no |
| 4 | Three figures slightly off (see section 2) and one temperature range | corrected | group_C.md, group_D.md, group_E.md | C-02, C-05, D-01, E-04 | no |
| 5 | B-05 listed C-001 in its basis without using it; `used_for` of C-001 and C-011 incomplete | corrected | group_B.md, citations.json, claims.json | B-05 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the original structure report; the A-04 finding rests on two later papers, C-001 and C-003, not on it); C-014 (ref. [21], one of three materials in E-03). No Critical or Major finding and no Contradicted verdict rests on either.
