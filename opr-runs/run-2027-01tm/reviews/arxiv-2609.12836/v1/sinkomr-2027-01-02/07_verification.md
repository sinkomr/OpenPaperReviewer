# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Johnson et al. 1985, ZrTe2 thermodynamics | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-016 | Okamoto and Massalski 1984, Au–Te system (Ref. 20) | metadata | could not open | — | added to the table; no verdict rests on it |
| C-024 | Martin, Electronic Structure (Ref. 38) | metadata | could not open | — | only its DOI is used |

Valid: C-001 to C-008, C-010 to C-015, C-017, C-021 to C-023, C-026, C-027 (22 sources).

C-016 and C-026 were cited in the review's files but had no entry in the citations table; both were added. The record lookup matched 22 entries; C-002 is a Zenodo DOI with no Crossref record and was confirmed from the Zenodo record metadata. Quotations were matched again against Europe PMC, OpenAlex or the opened text.

## 2. Numbers

Structural values were recomputed with a new script from the deposited POSCAR/CONTCAR files (minimum-image distances).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | 2.975 ± 0.024 and 2.982 ± 0.048 Å; range 0.102 Å | same | 112 Zr–Te below 3.5 Å | yes |
| C-03, I-1 | starting structure 2.957 (56), 2.979 (28), 3.002 (28) Å | same bins; same lines in rdf_monolayer_freestanding.txt | histogram | yes |
| C-02, I-1 | short Te–Te 42, 32, 23; 10 of 42 longer than 3.0 Å without gold | same | pairs below 3.0 Å | yes |
| C-08, I-1 | rms departure from periodicity 0.00, 0.11, 0.46 Å; maximum 1.2 Å | same | shift by (A2 − A1)/7 | yes |
| C-01, I-2 | 14 lost (9 zigzag, 5 dimer), 5 formed | same | site classes from starting structure | yes |
| C-01 block | "10" of the zigzag contacts lost on gold already lost without gold | 9 (10 are lost without gold; one re-forms on gold) | set intersection | no, corrected |
| C-01, C-07, I-2 | 23 Te, 33 bonds, mean 2.89 Å; dimer 14/23, apical 6/7, zigzag 3/3 | same | Au within 3.2 Å | yes |
| B-08 | contact Te 2.65 Å above mean top Au, range 2.1–3.05; minimum gap 1.92 Å | 2.652, 2.08–3.07; 1.922 | 24 Te against 52 top Au atoms | yes |
| C-06, C-09 | 81 of 337 pairs; near 0.041 Å and 22, far 0.023 Å and 30 | same | — | yes |
| E-01 | ZrTe5 43; MoTe2 46, WTe2 47, ZrTe3 55, PtTe2 63, IrTe2 68, MoS2 40 meV/Å² | same | Ref. 11 preprint, Table S1 | yes |
| D-05 | 44 meV/Å², 2.2 | 44.1, 2.21 | 2.43 and 1.10 eV over 55.1 Å² | yes |
| D-02 | 6.6 × 10¹³ cm⁻² | 6.64 × 10¹³ | 2.56 e / 7 / 55.1 Å² | yes |
| D-04 | under 5 % | 4.5 % | 0.3 / 6.6 | yes |
| Table S1 sum | −0.046 e per cell | −0.046 | 2(−1.535) + 4(0.374) + 4(0.128) + 2(0.508) | yes |
| C-02 block | cell strain about 1.1 % | 1.11 % | 4.0037 / 4.0486 | yes |

## 3. Quotations

All 38 claim texts were matched against the main and SI text: 33 exact, 3 as words only (A-05, D-08, E-04; numbers checked by hand and correct), 2 not found (B-01, B-05). B-01 is interrupted in the extraction by the title-page footnote and page number; B-05 by a line-break hyphen. Both are verbatim at the stated location. Short quotations used in the Major findings ("overwhelming majority", "likely scrambles", "each preclude", "invariably permit atomic resolution") are in the paper.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks (38 claims, no problems). D-06 and E-01 changed in this phase and were updated in block, synthesis table and `claims.json` together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 / C-02 | The gold-free supercell is the like-for-like control; against it gold still doubles the Zr–Te spread and fills two empty windows | yes, in 3.2 I-1 | none (Major kept: the abstract's "discrete" to "continuous" must be narrowed) | — |
| I-1 / C-03 | A periodic relaxed monolayer is a fair "freestanding" reference | yes, but then the supercell's distortion and the quoted statistics are unexplained | answered with evidence (authors' data file for the curve) | — |
| I-2 / C-01 | Zigzag links do break, and more often (9 of 18) than dimers (5 of 14); the abstract does not say only zigzag | yes, narrower statement given | none (Major kept: most gold-bonded Te are dimer or apical, which bears on the weak cross-link argument) | — |
| I-3 / B-01 | Tens of samples, with a rough fraction for the exception | yes | none | — |
| I-3 / B-02 | SI S3 and Sec. 2 cite earlier work for few-layer flakes | yes: that work covers flakes several nm thick, not 2–4 layers | none | — |
| I-4 / E-02 | TMD and multilayer controls exclude handling; tellurides on gold stay ordered; DFT distorts only the contact layer | yes | none | — |
| I-5 / E-01 | "Ultrastrong" is meant against ZrTe5's own cohesion (2.2 ×), and the Conclusions call the bond generic to tellurides | yes | none to verdict; confidence High to Medium, as experts might weigh the wording differently | — |
| I-6 / E-03 | Metal hybridisation and doping make the supported layer a poor platform; Sec. 2 says "not a likely platform" | yes: the abstract's "each preclude" is stronger | none | — |

No Major finding was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 was judged against a range of 1.2–1.5 as if Ref. 11's 1.51 lay outside it; 1.51 is 1.5 to two figures | Supported, no severity; minor point removed | group_D.md, ref_11.md, ref_10.md, 06_synthesis.md, claims.json | D-06 | yes: Partially Supported (Minor) to Supported |
| 2 | C-01 block: 10 should be 9 | corrected | group_C.md | C-01 | no |
| 3 | E-01 confidence High for a judgement about wording | Medium | group_E.md, 06_synthesis.md, claims.json | E-01 | no |
| 4 | Two cited sources missing from the citations table | C-016 and C-026 added | citations.json, 06_synthesis.md | — | no |
| 5 | Evidence available but not used | C-03: the authors' freestanding RDF file holds the starting-structure lines; B-08: centre-to-centre Te–Au distances are only 0.08–0.10 nm short of 3.72 Å | group_B.md, group_C.md, 06_synthesis.md | B-08, C-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the ZrTe2 enthalpy, mentioned in D-08, whose verdict does not depend on it); C-016 (that Ref. 20 supports a mineralogy statement is not confirmed); C-024 (the corrected DOI of Ref. 38 only). No Major finding or Contradicted verdict rests on any of them.
