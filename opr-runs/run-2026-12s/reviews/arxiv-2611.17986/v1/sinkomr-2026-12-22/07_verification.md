# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Jaloustre et al. 2021 (paper ref. [48]), arXiv preprint | full_text | error | unsupported | redo C-07: the source's GaN nanowires are on Si(111), not TiN/sapphire (only its AlN wires are on TiN) |
| C-005 | Li et al. 2020 (paper ref. [61]) | full_text | error | unsupported | patch E-05: the abstract reports high carbon at high V/III, but the authors attribute the carbon variation mainly to crystal quality; "opposite trend" was overstated |
| C-014 | Zúñiga-Pérez et al. 2016 (paper ref. [47]) | abstract | error | unsupported | narrow C-03 wording: the abstract covers polarity assessment methods, not etching |

Valid: C-001, C-002, C-003, C-004, C-006, C-008, C-009, C-010, C-011, C-012, C-013 (11 sources). The record lookup matched all 14 entries. C-010, on which a Major finding (D-02) partly rests, was re-opened (abstract) and supports the statement. The quotation for C-011 was extended to include the 3.7 eV value. C-006 supports only that the preprint uses CL; the absence of a CL–PL comparison rests on a text search of the preprint, repeated here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, undoped NBE maximum | 3.45 eV (359.5 nm) | 3.44 eV | pixel reading at 600 dpi, 3.525 px/nm: 360.1 nm; 1239.84/360.1 | yes within ±0.02; value updated to 3.44 |
| E-07, doped NBE maximum | 3.30 eV | 3.29–3.30 eV | 1239.84/376.3 | yes |
| D-02, resistances at ±1 V | 50–130 Ω | 48–125 Ω | 1 V / 21 mA; 1 V / 8 mA | rounded to 50–125 |
| D-02, number of platelet traces in Fig. 5 | five | six | colours counted at 300 dpi: red, orange, grey, olive, green, blue | no; corrected |
| D-02, expected resistance | 0.9 kΩ, area 6.5×10⁻⁷ cm² | 0.92 kΩ | (3√3/8)(10⁻³ cm)² = 6.5×10⁻⁷ cm²; 6×10⁻⁴/6.5×10⁻⁷ | yes |
| A-03, Fig. S1 fractions above 1 µm | 15–25 % (0.2), under 10 % (6 µm⁻²) | about 15–25 %; 3–10 % | relative bar lengths read at 400 dpi | yes |
| D-04 | 3×10⁴ A/cm² | 3.1×10⁴ | 0.020/6.5×10⁻⁷ | yes |
| E-06, NBE/deep ratio | about 4× lower | 4.3× | 10^(1.32 − 0.68) from pixel maxima | yes |
| C-06, size broadening | 0.45° | 0.445° | 0.9×0.15406/(2×30×sin 17.3°) rad; √(2.1² − 0.445²) = 2.05° | yes |
| D-01 | about 10 Ω | 9.6 Ω | 0.26 V / 27 mA | yes |
| A-04 | about 1 % | 1 % | 10⁻⁴ / 10⁻² | yes |

## 3. Quotations

All claim texts were matched against the non-layout text with `build_claims.py`. Five claim texts had been cut off in mid-sentence (C-02, C-04, C-05, D-07, and C-06, which began mid-sentence) and were completed. The ones the script could not match exactly (A-03, C-04, C-05, D-07, E-01; B-01 and B-02 matched as words only) were checked by hand: they are split by the column layout, figure text or mathematical symbols and agree with the paper. Claim locations for the pages cited were spot-checked against the extracted text.

Other error found: Phase 1 said that [49] and [62] (and [8]) print no DOI. They do; the column layout had separated them from their entries. Corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis appendix was brought to the same values (C-07, E-05, E-09). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The caption and p. 5 state that the highest-density count includes nanowires; "corresponding" means one object per seed | yes, in I-1. The abstract claims µ-platelets without that caveat, and the caveat does not cover sub-µm objects at 0.2 µm⁻² | none; Major stands (headline claim narrowed) | — |
| B-02 | Fig. 4 and p. 6 disclose the temperature; Fig. 4(b) shows the uniformity | partly | answered in the block; Major stands because the abstract attributes the effect to the gas | — |
| B-06 | "Growth conditions" covers temperature; the range of morphologies is shown | partly | answered in the block; Major stands because gas and ratio are named and not isolated | — |
| D-02 | Six traces, a TiN reference and prior TiN contact work show non-rectifying conduction | partly | answered in the block; Major stands (one sample type, path not isolated) | — |
| D-07 | "Potential platform" is hedged, and p. 8 discloses the missing band-edge emission | partly | answered in the block; Major stands because the conclusion ignores that caveat and no electrical data exist for the sample | — |

No severity was changed. E-07 (Contradicted, Minor) was also tested: "around 3.35 eV" could describe the centre of a broad band (half-height midpoint near 3.39 eV). The maximum is at 3.44 eV, so the verdict is kept at Medium confidence, with the reply recorded in the block.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [48] described as measuring GaN wires on TiN/sapphire; they are on Si(111) | block, reference file, synthesis, citation rewritten | group_C, ref_48, 06, citations, claims | C-07, C-03 summary | yes: C-07 Partially Supported → Unsupported (Minor unchanged) |
| 2 | [61] described as reporting the opposite carbon trend | restated as not supporting the carbon part | group_E, ref_61, 06, citations | E-05 | no; confidence High → Medium |
| 3 | [47] abstract cited for etching | narrowed to polarity methods | group_C, 06, citations | C-03 | no |
| 4 | E-07 joined a part that holds and a part that does not | split: E-07 (near-band-edge value) and new E-09 (defect band) | registry, group_E, 06, claims | E-07, E-09 | E-09 added, Supported |
| 5 | Five I–V traces (there are six); resistance range | corrected | group_D, 00 | D-02 | no |
| 6 | Claim texts truncated | completed | registry, group_C, group_D, claims | C-02, C-04, C-05, C-06, D-07 | no |
| 7 | DOIs said not to be printed | corrected | 01, ref_62 | none | no |
| 8 | E-08 gave a width of 60 nm for a band whose half height is not well defined | reworded | group_E | E-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. [48] and [56] were read as arXiv preprints, not the journal versions.
