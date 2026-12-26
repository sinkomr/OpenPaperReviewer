# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them)
Web access: yes (some hosts, including CEA HAL and MDPI, blocked by network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Reeves and Harrison (1982) | metadata | could not open | — | stays unverified; P-27 benchmark already marked unverified judgement |
| C-020 | Mucha et al. (2020), ref [52] | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-022 | Wenger et al., ref [56] | metadata | could not open | — | added; unverified; no statement rests on its content |
| C-023 | Publisher correction to ref [17] | metadata | could not open | — | added; unverified; no claim depends on it |

Valid: C-001 to C-016, C-018 and C-021 (18 sources; there is no C-017).

Scope of the check. `verify_citations.py` gave 17 matches and 2 mismatches (C-005, C-011) on the draft table; both mismatches are first names printed in the record ("Karthik Ram", "Hyuk Park"), not errors. Records of C-021 to C-023 were read from OpenAlex. Source text was rechecked for C-001, C-002, C-006 and C-014 from the copies in the work folder, and C-013 was read in full (Europe PMC). C-021's abstract was read. For the other sources the recorded quotations were judged against the statements attached to them, without reopening.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-03 | ρ ≈ 2×10⁻⁵ Ω·cm | 2.2×10⁻⁵ | 11 Ω/sq × 2×10⁻⁶ cm | yes |
| I-1, E-03 | 60 to 2×10⁴ Ω·cm | 58 to 2.3×10⁴ | n = N_c·exp(−0.294/0.02568) = 2.7×10¹⁴–1.07×10¹⁶; ρ = 1/(qnμ) | yes |
| F-01 | ρ cold ≈ 2×10⁵ Ω·cm | 1.8×10⁵ | 9×10¹⁰ × 2×10⁻⁶ | yes |
| I-1, F-01 | 120 Ω, 0.1 V | 111–125 Ω, 0.11 V | ρ × 2.4×10⁻⁷ / 3.9×10⁻⁴; × 1 mA | yes |
| I-1 | ρ needed ≈ 3×10⁶ Ω·cm | 3.0×10⁶ | 1.86 V/1 mA × 3.9×10⁻⁴/2.4×10⁻⁷ | yes |
| F-01 | τ ≈ 0.1 µs | 0.08 µs | 1.8×10⁵ × 8.85×10⁻¹⁴ × 5 | yes |
| E-05 | 0.294 eV | 0.294 | (22.83 + 0.556) × 8.617×10⁻⁵ / 0.006849 | yes |
| I-2, F-02 | 0.72 nF; d = 0.478ε nm; 2.4–48 nm | 0.723; 0.478ε; 2.4, 4.8, 14, 48 | (1 + 0.94/1.86) × 0.48; ε₀εA/C | yes |
| F-02 | 0.35ε, 0.55ε, 1.4ε | 0.35, 0.55, 1.42 | C = 0.996, 0.630, 0.243 nF | yes |
| B-03, B-04 | midpoints +0.42, +0.57, +0.78, +1.03 V | 0.425, 0.575, 0.775, 1.025 | means of peak positions (Fig. 1b, rechecked on the crop) and of Fig. 2c values | yes |
| B-04 | "four to six times less than 0.9 V" | 3.6 to 6 | 0.9/0.25; 0.9/0.15 | no; corrected |
| C-03 | 45 % | 46 % | 0.8/1.75 | yes (rounded) |
| New in I-1, F-01 | ≈3×10³ at −100 °C | 2.99×10³ | (173/298)^0.5 × exp(3412 × 0.002425) | added |

Fig. 4 (ten-order rise, ≈11 and ≈9×10¹⁰ Ω/sq) was looked at again and agrees.

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 34 of 35 claim texts found exactly, 1 (E-05) as words only; it was compared by hand with the layout text and agrees ("109" is 10⁹). None missing. The short quotations added or used in I-1 ("likely", "support a scenario", "minor", "data not shown") were checked in the text.

## 4. Consistency

After the edits, verdict, severity and confidence agree between the scrutiny blocks, the synthesis table and `claims.json` (rebuilt from the registry and blocks). Counts: 35 claims; 8 Supported, 15 Partially Supported, 6 Unsupported, 2 Contradicted, 4 Cannot Evaluate; 2 Critical, 6 Major, 18 Minor, 1 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical) | Only oxidized TiN changes strongly; four films in Fig. 4; XPS shows oxidized Ti | partly | answered in I-1; Critical kept: a resistance rise is not freeze-out, and E-02 does not establish a sheet value | — |
| F-01 (Critical) | Pt control and reversed bias tie the effect to the TiN side; the body says "likely" and "support a scenario" | partly | answered in I-1; Critical kept: the control does not select a mechanism, reversed-bias data are not shown, the Abstract is unhedged | — |
| E-02 (Major) | TLM with stated geometry; mA to pA | yes | none | — |
| E-05 (Major) | Arithmetic is right and below the 0.7 eV bound | yes | none | — |
| D-01 (Major) | Oxidation of TiN next to hafnia is well established | yes | C-013 full text added (sub-nanometre TiO₂, another system) | — |
| F-02 (Major) | Offered only as order-of-magnitude consistency | yes | none: it is presented as a quantitative test of the mechanism | — |
| A-03 (Major) | Pt/HZO/Pt is shown to work to −175 °C | yes | none | — |
| G-02 (Major) | Mitigation is phrased as advice | yes | none | — |
| B-03 (was Major) | The comparison is relative, and nothing later depends on it | no | severity lowered to Minor; verdict kept | Sec. 3.2 and Fig. 2: the cryogenic case rests on how each loop changes on cooling; the Abstract and Sec. 4 draw nothing from room-temperature symmetry |
| B-04 (was Major) | A side explanation of the room-temperature offset | no | severity lowered to Minor | same: Sec. 3.2, Fig. 2a–c; Sec. 4 does not use the work-function attribution |
| C-03 (was Major) | The paper itself notes a minor shift, and the Pt loops stay two-sided | no | severity lowered to Minor | Sec. 3.2, p. 11 ("minor coercive voltage shift", stable loops); Fig. 2a, c: two-sided switching at every temperature, so C-02 and C-08 stand |
| G-03 (was Major) | A forward-looking remark | no | severity lowered to Minor; verdict kept Unsupported | Abstract states results "down to –175 °C"; Abstract and Sec. 4 draw no 4 K conclusion, so removing the Sec. 3.6 sentence changes none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Four findings rated Major although the conclusions stand | Lowered to Minor; synthesis problem on the Pt offset moved to the minor points, later problem renumbered I-3 | group_B, group_C, group_G, synthesis | B-03, B-04, C-03, G-03 | no (severity only) |
| 2 | "four to six times" | 3.6 to 6 times | group_B | B-04 | no |
| 3 | [C-014] described as reporting coercive bias growth; the authors infer it, and pristine apparent Ec falls on cooling | Reworded as an inference; noted in the table | group_C, group_F, citations | C-01, F-01 | no |
| 4 | [37] used without a table entry | Added as C-021; deep-dive file completed; [56] and the [17] correction added | ref_37, ref_56, citations, synthesis | C-06 | no |
| 5 | C-013 at abstract level although an open copy existed; title abbreviated | Read in full; title as recorded | citations, synthesis | D-01, D-04 | no |
| 6 | No open-copy search logged for C-012, C-016 | Searched; logged | citations | D-01, F-02 | no |
| 7 | [31] cited under A-04 without having been opened | Removed from that sentence | group_A | A-04 | no |
| 8 | Synthesis said all DOI records matched apart from names | Stated as in Phase 1, including [34] not found and entries not checked | synthesis | — | no |
| 9 | 1.86 V is read at −100 °C, not stated beside the resistance estimate | Added the ratio at −100 °C; added the authors' best case | group_F, synthesis | F-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (benchmark for checklist item P-27 and Topic 4), C-020 (ref [52], noted as unread under E-05), C-022 (ref [56], not judged), C-023 (existence of a correction to ref [17]). No Critical or Contradicted finding rests on any of them. The remark on bulk platinum resistivity (E-04) is recall and is marked as such.
