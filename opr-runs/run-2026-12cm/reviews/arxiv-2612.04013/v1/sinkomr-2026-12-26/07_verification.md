# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. One source on the reading list could not be opened, and the others marked unverified were not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | [58] de Almeida et al. 2005 | metadata | could not open | none | keep as unverified; F-04 is arithmetic only |
| C-012 to C-019 | [32], [34], [39], [41], [44], [45], [52], [56] | metadata | not opened | none | entries added; no verdict or severity rests on them |

Valid: C-001 to C-010 (10 sources). All 19 records match in the record lookup. The quotation recorded for each of C-001 to C-010 was matched in the downloaded arXiv text. C-008's DOI was added from a Crossref lookup. One web search for an earlier (111) 222 rocking curve (B-07) found none besides the paper itself and the θ-2θ widths of [21].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05 | model M: ⟨111⟩ along [1-100], none along [0001] | rows at 90° and about 22° from [0001], ⟨001⟩ about 33° on the other side | 45 Ta positions located by template matching on Fig. 8a (600 dpi); cell 39.36 × 8.31 Å; structure factor strongest at (15,0); neighbour vectors 2.75-2.80 Å at 9-25° and 90°, 3.0 Å at 148° | yes |
| E-05 figure | second ⟨111⟩ drawn below the horizontal, ⟨001⟩ above | the reverse | same measurement | no: panel redrawn |
| E-02, E-03 | slopes N/2A = 0.40 and 0.21 Å⁻² | 0.401 and 0.206 | 16/(2 × 19.95); 135/(2 × 327.1). Fig. 10 rises 3.32 and 1.71 eV/Å², ratio 1.94 | yes; "matching Fig. 10 exactly" reworded |
| D-02 | ρ = 16.4 g/cm³ at a = 3.32 Å | 16.42 | 2 × 180.95 / (6.022e23 × (3.32e-8)³) | yes |
| D-02 | 27% below bulk | 27% | (16.6 − 12.1)/16.6 | yes |
| D-02 | tabulated stack 8-9 times below data at 1.0° | 6.5 (110) and 8.5 (111) | own Parratt recursion with Névot-Croce roughness, estimated δ and β; data 0.54-0.73 of plateau | partly: changed to 6-9 |
| D-02 | bulk density follows data and fringes | yes | R(1.0°) = 0.36-0.42 at 16.4 g/cm³; (111) minima 1.385, 1.49, 1.61, 1.73, 1.85, 1.99, 2.13, 2.28° against 1.38, 1.48, 1.60, 1.72, 1.85, 1.98, 2.11, 2.25° | yes |
| B-01 | a triad weaker by "less than" a factor of two could be hidden | weaker by more than two | floor 50 CPS, spots at most about 100 CPS | no: corrected |
| C-02 | Ta spots a few hundred CPS above a 100 CPS floor | about 200-600 CPS | pixel colours against the colour bar, Fig. 4a | yes |
| B-04 | centre at α ≈ 80° | 80° | rings labelled 5 (rim), 20, 35, 50, 65; one more step of 15° | yes |
| B-05 | in-plane strain +0.05 ± 0.3% relative to bulk | about 0 (−0.1 to 0), ± 0.4% | (ε321 − 0.86 ε⊥)/0.14; 0.05/0.14 | no: corrected in B-05 and F-05 |
| A-03 | 1.62e16 cm⁻² s⁻¹; 4.4e-5 | 1.624e16; 4.45e-5 | as in block | yes |
| C-07 | D = 47 nm | 46.8 nm | λ/(Δ2θ cos θ) | yes |
| F-04 | √(Dt) = 70 and 90 μm | 70 and 90 μm | D = 8.96e-10 cm²/s | yes |
| E-09 | 0.8% and 1.8% | 0.8% and 1.8% | 25.77 vs 25.98 Å; 8.10 vs 8.24 Å | yes |

The rocking-curve refits behind C-03 and C-05 were not repeated.

## 3. Quotations

All 39 claim texts were compared with the paper by script: 37 exact. B-02 (matches when symbols are ignored) and E-04 (the PDF drops the hyphen of "Al-vacancy" at a line break) were checked by hand and are correct. One phrase quoted in E-03 and the synthesis as "weaker dependence on Ta chemical potential" was not verbatim and was replaced by the paper's words.

## 4. Consistency

Verdicts, severities, tiers and confidences in the synthesis appendix match claims.json, which is built from the blocks. The headline-claim ids listed in 00_extraction.md did not match the registry for three claims and were corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (Critical) | Axis labels or drawing are wrong, not the structure; and no experimental result depends on model M | cell lengths fix the axes; the second point was not stated | severity kept: the claim that model M has the measured registry holds in no narrower form, and the (110) half of the headline DFT and "structurally specified" statements rests on it. Synthesis now says the X-ray and (111) results do not depend on it. Critical versus Major turns on treating that sentence as headline | — |
| B-01 (Major) | The text already says "within the detection limit of the measurement" | partly | kept: the abstract, Sec. V and Sec. IV A ("quantified sensitivity") state single-variant films without any limit | — |
| C-02 (Major) | No intensity at the predicted positions; MBE precedent [16] | yes | kept; one wrong sentence about missing {200} spots removed | — |
| D-01 (Major) | Thicknesses match fringes and Laue oscillations; layers are called only "intermediate density" | yes | kept | — |
| D-02 (Major) | Sputtered films can be porous (the reason [21] suggests); the grey fit overlays the data | no | answered with evidence: the critical region and fringe minima follow bulk density | — |
| E-02 (Major) | Eq. (2) is a surface formation energy and Ta-poor is a bound | yes | kept: the slope is set by the arbitrary number of Ta atoms in the cell | — |
| E-03 (Major) | The sentence only reports what Fig. 11 shows | yes | kept | — |
| F-01 (Major) | The two films do show one visible variant each | yes | kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Orientation figure for model M was mirrored top to bottom in its right panel | redrawn from the re-measured directions | figures/model_m_orientation.png, group_E | E-05 | no |
| 2 | Synthesis cited "bonding statements" for (110); the paper analyses bonding only for (111) | replaced by the relaxation statement; scope of the finding stated | 06_synthesis | E-05 | no |
| 3 | B-01 direction of the hidden-twin factor was inverted | "more than" | group_B | B-01 | no |
| 4 | C-02 said only two of four expected spots are shown; both inclined {200} poles are within range | sentence removed | group_C | C-02 | no |
| 5 | B-05 in-plane strain referenced to the wrong lattice parameter | recomputed; F-05 reasoning reworded | group_B, group_F | B-05, F-05 | no |
| 6 | D-02 ratio overstated at the upper end; porosity explanation in [21] not addressed | 6-9 times; alternative added | group_D, 06_synthesis, ref_21 | D-02 | no |
| 7 | Non-verbatim phrase; "matching Fig. 10 exactly" | paper's words; ratio of slopes | group_E, 06_synthesis | E-03 | no |
| 8 | Sources mentioned without a citation entry | C-012 to C-019 added, section 6 and Appendix B updated | 06_synthesis, groups C, E, F, citations.json | E-02, E-04, C-01, C-05, C-06, F-02, F-05 | no |
| 9 | Wrong headline ids in the extraction | corrected | 00_extraction | E-02, E-06, E-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the diffusion constants taken as given in F-04); C-012 to C-019 (background remarks in E-02, C-05, E-04, C-01, F-02, C-06 and F-05 that the paper cites them; no verdict or severity depends on them).
