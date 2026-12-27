# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or newly unreachable.

Records: `verify_citations.py` matched 14 entries to Crossref or arXiv; C-012 and C-014 have no identifier. Quotations: found in the fetched text for C-001, C-005 to C-009; for C-003 found in pieces, the one gap being a two-column line break checked by hand; found in the OpenAlex abstract for C-002, C-004, C-015 and C-016. C-004's abstract also gives the ν2 slope of 120 cm⁻¹/e used in B-04.

Valid: C-001 to C-009, C-015, C-016 (11 sources). Unverified, as before: C-010 to C-014.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | a' = 37.07 Å, β' = 90.8° | 37.07 Å, 90.8° (89.2° for the other sense of c) | a'² = a² + c² + 2ac cos β, Table I Br-B | yes |
| A-02, A-07 | a + c setting is body-centred, h + k + l even | same | C-centring (a+b)/2 rewritten with a' = a + c | yes |
| A-01 | P21/c is a subgroup of Pmcn; Pmcn keeps the 2₁ along b and c-glide normal to b | same | Pnma (No. 62) in the Pmcn setting: m ⊥ a, c ⊥ b, n ⊥ c | yes; n-glide test added |
| A-03, A-05 | V, a sin β, bc | V 3621.7, 3621.1, 3514.3, 3509.8; a sin β 36.996, 37.071, 36.034, 35.940 | from Table I | yes |
| B-04 | Δx 0.023, Δρ 0.011, 2.1σ | 0.0229, 0.0114, 2.06 | 2 × 1.6/140; 1.6/(0.55√2) | yes |
| B-04 | expected ν2 shift ≈ 1.4 cm⁻¹ | 1.37 | 0.0114 × 120 | yes |
| B-04 | Δρ a quarter of ±0.045 e | 0.25 | 0.0114/0.045 | yes |
| B-09 | ρ ≈ 0.60, x = 2.80 | 0.60, 2.80 | (1538 − 1454)/140 | yes |
| B-10 | 0.1–0.4 | 0.15, 0.33, 0.12, 0.41 | Table II | yes |
| C-01 | 0.539, 0.551, 0.564, 0.568 | same | (1538 − ν27)/140 | yes |

Fig. 1a was rendered again at 600 dpi beside Fig. 1b. In the view along b the ET layers lean in alternating senses along a in (a) and all in one sense in (b). The reading stands. Ref. [14]'s supplement was re-read: Pmcn, 37.152, 8.705, 11.257 Å, zig-zag layers, I2/c chloride, superconductivity also in orthorhombic crystals.

## 3. Quotations

`build_claims.py` matched 28 of 31 claim texts exactly and one (C-02) with symbols ignored. B-06 and B-07 failed only because the extraction splits the x_Raman^eff symbol across lines; both were checked by hand against p. 5. No other quotation from the paper in the phase files failed to match apart from these.

## 4. Consistency

No verdict, severity or confidence differs between blocks, synthesis table and `claims.json` (rebuilt with `build_claims.py`). Counts: 12 Supported, 12 Partially Supported, 3 Unsupported, 4 Cannot Evaluate; 8 Major, 11 Minor, 0 Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Absences were checked and reflections violate C-centring, so the lower symmetry is real (Sec. 3.1) | yes: a primitive orthorhombic Pmcn cell gives the same observations | none | — |
| A-02 | "Suggestive" is hedged, and a twin refinement is said to be required (Sec. 3.3) | yes: the caveat does not mention the orthorhombic form | none | — |
| A-04 | "ET packing" means the κ motif within the layers | yes: granted as the narrower form; stacking differs in Fig. 1a | none | — |
| B-04 | The 2σ size is stated, the values are called provisional, elemental analysis agrees | partly | answered in the block; ν2 argument weakened to absence of support | — |
| C-03 | Sec. 3.3 labels Scenario I a hypothesis | yes: the sensitivity is stated as fact and the cited works vary pressure | [C-006], [C-008] passages added | — |
| C-04 | "May contribute"; called a hypothesis (Sec. 3.3) | partly | answered in the block; blocked-by B-04, C-03 added. A headline claim judged Partially Supported is Major under the rubric | — |
| C-05 | "Could" is conditional, and twin refinement is called for | yes: no twinning is shown and another cause fits | blocked-by A-02 added | — |
| C-07 | "May both contribute" | yes: the bromide's stacking difference is missing from the causes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Flack-type" statistics named for a centrosymmetric twin question | removed | group_A | A-02 | no |
| 2 | Pmcn reading omitted its own extra absence condition | n-glide test stated | group_A | A-01 | no |
| 3 | Unmoved ν2 presented without saying it is a weak test | reworded | group_B, synthesis | B-04 | no |
| 4 | Survey's ν3 entries near the assigned band not mentioned | added | group_B | B-01 | no |
| 5 | C-04, C-05 lacked blocked-by | added | group_C, claims.json | C-04, C-05 | no |
| 6 | Twinning references attached also to higher-symmetry testing | citation scope narrowed | 05_methods | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 [2] and C-011 [6] (D-03 susceptibility and x = 2.78); C-012 [1] (D-01 and B-08, which also rest on C-002 and C-001); C-013 [10] (A-06 space group, which rests on Table I); C-014 [8] (C-02, D-04, elemental values in Table II). No Critical or Major finding rests on an unverified source.
