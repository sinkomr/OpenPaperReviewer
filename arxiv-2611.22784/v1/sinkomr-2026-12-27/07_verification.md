# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Chakraborty and Nath 2026 | abstract | error | unsupported | E-03 reworded: the abstract reports no magnetic moment |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (14 sources). C-015 was record-only before this phase; its abstract was opened here.

Record lookup: 13 matches, 1 mismatch (C-010, the reference text lacked authors; added), 1 without identifier (C-009). The title warning on C-006 comes from markup in the record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1 | I200/I220 = 0.38 (Table IV), 1.05 (B2) | 0.379, 1.05 | scattering lengths, multiplicity 6/12, Lorentz factor; no thermal factor | yes; about 0.42 read off Fig. 15 |
| B-07 | 8 at 2.51 Å, 6 at 2.90 Å | 2.508, 2.896 | a√3/4, a/2 | yes |
| B-07 | Mn edge 12.6 = 0.9 × 14 | 12.6 | 4.1 + 5.4 + 3.1 | yes |
| B-06 | 60 % B2, 40 % A2 | f(A2) = 0.4 | 0.25f + 0.5(1 − f) = 0.4 | yes |
| A-04 | 0.65 states/eV f.u., above ordered | about 0.65 against about 0.1 | Fig. 3b, 3c | yes |
| C-13 | peaks at 40-42.5 K | same | Fig. 10 and inset (b) | yes |
| C-15 | τ0 about 1-3 × 10⁻¹³ s | 1.7-1.9 × 10⁻¹³ s | log τ0 = log τ + 11.8 x at both end points | yes |
| C-16 | ratio about 6 | 5.9 | 83 × ln 10 / 32.5 | yes |
| C-14 | 0.025 | 0.0249 | (42.5 − 40)/40 / log10(9997/31) | yes |
| D-05 | zT 6 × 10⁻⁴ | 5.97 × 10⁻⁴ | (4.8e-6)² × 300 / (1.17e-6 × 9.9) | yes |
| C-12 | 0.019 µB/f.u. | 0.0188 | 1.5 × 70 / 5585 | yes |

## 3. Quotations

The claim check matched 41 of 45 claim texts exactly. A-06, B-02, C-13 and E-07 were checked by hand: each differs only by line-break hyphenation in the extracted text ("disorderdriven", "ascast", "wellrounded", "spingapless"). The quoted p. 14 sentence on long-range ferrimagnetic ordering (E-02) is as printed.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json`, which was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Diffraction alone establishes strong disorder, and Table IV describes both XRD and neutron data | partly: disorder yes; the XRD fit is not shown and the split is not unique | answered with evidence (Al/Cr alternative); Major kept | — |
| B-07 | The claim says only "possible presence"; fixed N may carry an amplitude factor; large σ² shows disorder | yes on σ²; the fixed counts equal 0.9 × ordered-structure counts, which strengthens the finding | evidence added; Unsupported, Major kept, since the abstract and conclusions present EXAFS as revealing the disorder | — |
| E-02 | Sec. III I hedges ("can introduce magnetic frustration and may ultimately lead to"), and intermixing is said to favour glassiness | yes, in I-2; the conclusions drop the hedge | none; Major kept | — |

Contradicted verdicts (all Minor or Cosmetic):

- A-04: 0.65 is the smallest value among the disorder types and a dip remains below E_F. It is still not vanishing at E_F. Kept; reply added to the block.
- B-06: "80 %" could mean the fraction of each element on its majority sublattice pair. That is not "20 % A2" disorder. Kept.
- C-13: the maximum is broad and "∼37 K" approximate. The paper's own five freezing temperatures are all 40 K or higher. Kept.
- C-15: "∼10⁻¹² s" could be meant loosely. The plot gives 10⁻¹²·⁷. Kept.
- C-16: a different definition of E_a would be needed, against Eq. 6. Kept.
- E-08: 4c and 4d swap under a change of origin, but Table I fixes the convention. Kept, Cosmetic.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-005 cited for a low moment it does not report | reworded; status corrected | group_E, citations | E-03 | no |
| 2 | A statement about the protocol of Ref. [45] rested on recollection | attribution removed; general reasoning kept | group_C, synthesis limits | C-07 | no |
| 3 | EXAFS counts not identified as the ordered-structure counts | added | group_B, 05_methods, synthesis | B-07, B-04 | no |
| 4 | Al/Cr ambiguity asserted without a figure | computed (0.37 against 0.38) and x-ray caveat added | group_B, 05_methods, synthesis | B-04 | no |
| 5 | Half-metallic calculation in Ref. [40] not mentioned | added | group_A, ref_40, synthesis | A-01 | no |
| 6 | C-015 unverified; C-010 reference lacked authors | abstract opened; authors added | citations, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it does not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts only (C-003, C-004, C-005, C-007, C-011 to C-015). Remarks marked as recollection (C-03, A-02) cite no source and carry no verdict alone.
