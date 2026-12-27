# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Urushibara et al. 1995 (ref. 52), bulk moment | abstract | could not open (full text) | none | status set to unverified; F-03 and synthesis §6 marked |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources).

Records: `verify_citations.py` matched all 8 DOIs (first author and year agree; the three titles it could not match carry markup or formulae and agree by eye). Quotations of C-001, C-003, C-005 and C-006 were matched mechanically against the full-text copies read in Phase 4. Abstracts for C-002, C-004, C-007 and C-008 were fetched again from OpenAlex and contain the statements used. Refs. 53 and 54 were mentioned in C-03 as giving models without having been opened; the sentence now only says where the paper cites them. The correction notice on ref. 2 was confirmed from its Crossref record; the notice was not opened and no claim uses it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-1: PPC components | (26.7, 1.0); (26.4, 8.0) | (26.68, 1.02); (26.44, 7.96) | γ(1+cos θ) = 2(√(γd·21.8) + √(γp·51.0)), γd + γp = total; 27.7, 98.0° and 34.4, 77.7°. The second root at 77.7° (0.3, 34.1) conflicts with the unchanged hexadecane angle | yes |
| I-1 table, dry and wet adhesion | five rows | up to 0.2 mJ/m² different | Wa = 2(√(d1·d2) + √(p1·p2)); Wwet = γ1w + γ2w − γ12, checked against the expanded form | table replaced |
| C-03: fall of wet adhesion | 25-30 % | 28-30 % | ratios of the recomputed rows | corrected |
| I-1: sign condition | any oxide polar part below water's | holds clearly below 51; near 51 the small dispersive term decides | ΔW = 2[Δ√d1(√d2 − √21.8) + Δ√p1(√p2 − √51.0)] | wording narrowed |
| E-05: XRR thickness | about 13.3 nm | 13.35 nm | fit θ² = θc² + (mλ/2t)², seven minima, m from 1, λ = 1.5406 Å | yes |
| E-05: STEM thickness | 10-11 nm; 25-27 planes | 10-11 nm; about 27 planes (10.5 nm) | Fig. 3G: bar 74 px = 5 nm, film about 161 px; plane period 6.35 px; Fig. 3F about 17 px, about 9-10 nm | yes; bar and lattice differ by about 10 %, now noted |
| E-01: membrane side | about 7.5 mm | 7.46 mm | side 167 px, 5 mm bar 112 px (2x crop of Fig. 3B) | yes |
| E-01: micrograph area | 0.45 × 0.6 mm, under 1 % | 0.47 × 0.64 mm, 0.5 % | 200 µm bar; area over 7.5² mm² | yes |
| B-08: OH per repeat unit | 0.28, 0.36, 1.4 % | 0.28, 0.36, 1.36 % | 2 × 102 / Mn | yes |
| F-03: µ0Ms | 0.68 T | 0.678 T | µ0 × 3.4 µB / (3.88 Å)³ | yes |
| A-01: pseudo-cubic cell | 3.896, 4.289 Å | 3.896, 4.289 Å | √(a² + b²)/4; c/6 | yes |

## 3. Quotations

All 33 claim texts were matched with `build_claims.py`: 28 exact, 3 as words only (C-01, D-01, F-03; symbols), 2 not found (F-01, G-01). F-01 and G-01 were checked by hand: they differ from the extraction only at line-break hyphens ("millimeter-scale", "single-crystalline"). The page given for "The same approach offer" in synthesis §4 was wrong (p. 4, is p. 5).

## 4. Consistency

No verdict or severity differed between blocks, synthesis and `claims.json`. `claims.json` was built from the blocks. The E-02 confidence change below was applied to block, synthesis appendix and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Suppression sets in at 57 kDa where surface energy rises and modulus barely changes; claim is limited to the studied range; stiffness is ruled out | partly | answered with evidence: correlation over one image per Mn with co-varying properties; the stiffness half is C-02. Verdict and severity kept: interfacial energy is neither measured nor computed, and no narrower causal form is shown | — |
| C-03 (Major) | Hydroxyl ends bond to the oxide in ways Owens-Wendt misses; fewer blisters show stronger adhesion | no | answered: no bonding or adhesion data; the second is circular | — |
| C-01 (Major) | Images are representative and the contrast at 57 and 15 kDa is plain | yes (narrower statement kept) | none | — |
| D-01 (Major) | Fitted Aq/Γq and orientation analysis quantify residue; replicate spectra; lower Td | partly | answered; block now records that replicate spectra are mentioned (p. 17); "same height" wording corrected | — |
| E-02 (Major) | 200 min emulates a several-hour etch; purified low-Mn films blister less (Fig. 2E) | partly | answered; confidence High to Medium. Severity kept: the transfer control changes several variables | — |
| G-01 (Major) | The demonstration stands whatever the mechanism | yes (narrower form stands) | none | — |
| G-02 (Major) | Two unlike oxides transferred intact | yes | none: no control or process description for LSMO | — |

No verdict or severity was lowered. Headline rules: C-04 is the one headline claim with no surviving narrower form (Critical); C-01, D-01 and G-01 stand in narrower form (Major).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | STO surface-energy values were said to be in table S1; the Methods describe only a water angle on STO | states that no STO components are reported and why | group_C, 05_methods, 06_synthesis | C-03, C-04 | no |
| 2 | Adhesion table off by up to 0.2; range and sign condition loose | recomputed | 06_synthesis, group_C | C-03 | no |
| 3 | SFG 2930 cm⁻¹ band "same height"; replicate spectra not mentioned | "does not fall"; replicates noted | group_D, 05_methods, 06_synthesis | D-01 | no |
| 4 | Authors' replies missing for C-03, C-04, D-01, E-02 | added | group_C, group_D, group_E, 06_synthesis | those | no |
| 5 | E-02 confidence | High to Medium | group_E, 06_synthesis, claims.json | E-02 | no (confidence) |
| 6 | Scale bar and lattice spacing mismatch not noted | added | group_E, 06_synthesis | E-05 | no |
| 7 | C-007 marked confirmed although the bulk moment was not seen | unverified; statement marked | citations.json, group_F, 06_synthesis | F-03, F-04 | no |
| 8 | Refs. 53, 54 described unopened | reworded | group_C | C-03 | no |
| 9 | Ref. 2 correction described as a work on a two-dimensional system | named correctly | 01_checklist_and_references | none | no |
| 10 | Page of a quoted phrase | p. 5 | 06_synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 52), for the bulk moment of 3.5-3.6 µB/Mn that the paper compares with in F-03. No Critical or Contradicted finding rests on it.
