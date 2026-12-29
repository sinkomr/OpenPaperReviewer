# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` reports 14 of 14 matching (first author, year; titles shortened in the references were compared by hand). Supporting text was re-read for C-001, C-003, C-005, C-006, C-007, C-008, C-009, C-011, C-012 and C-013. For C-002, C-004, C-010 and C-014 the recorded quotation and URL were relied on.

No source was found in error (nonexistent, misattributed or unsupported). C-010 stays unverified (abstract only; the search for an open copy is logged in its note). One statement about an unopened work (ref. [67], in the E-04 block) was rewritten so that it no longer describes the work. Two method statements that cited C-006 and C-001 for more than they say were trimmed.

Valid: C-001 to C-009, C-011 to C-014 (13 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, I-2 | 87 mT × c | 87 mT × c | 5 × 1e-7 × 9.27e-24 / 5.33e-29 T | yes |
| F-02, I-2 | 2.2-3.3 mT, c about 3% | 2.2-3.3 mT, 2.5-3.8% | (1.85 to 2.80)/0.852; divided by 87 | yes |
| E-03 | 1.6, 1.6, 2.7 | 1.63, 1.60, 2.71 | 1.43/0.88, 1.52/0.95, 2.33/0.86 | yes |
| E-05, I-5 | 1.2-1.5 standard errors | 1.2 (vs 15%), up to 1.45 (vs 10%) | 0.81/√(0.62²+0.26²); 0.90/0.62 | yes, but only the 25% value differs; wording fixed |
| E-04 | r values | 0.57→0.31, 0.66→0.50, 0.90→0.46 | ν/σ from Fig. 5 | yes |
| D-02, I-4 | factor 5.7 at 300 K | 5.7 | 0.80/0.14 | yes |
| E-05 | magnetic fraction 60%, 25-27% | 59%, 25%, 27% | 0.36/0.61, 0.115/0.46, 0.127/0.47 | yes |
| A-03, I-1 | levels 0.61 and 0.47; 6.6 and 7.3 nm | same | Fig. 2c,f; Table I | yes |
| I-1 | 0.49-0.71 lost at 5 K | 0.49-0.68 at about 5 K | 0.71 is the 8 K point at x = 0 | no; fixed |
| C-03, I-3 | half-level temperatures | consistent within reading error | Fig. 2 | yes |
| D-01 | 25% maximum 0.17 near 12.5 K | same | Fig. 3a | yes; a similar small rise at x = 15%, 10 K, was added |

## 3. Quotations

All 36 claim texts were matched against the text extraction: 29 exact, 2 as words only (B-04, G-01), 5 not found (E-06, G-02, G-06, G-07, H-04). The five were compared by hand with the layout text and are verbatim apart from line breaks and symbols; H-04 joins two passages with an ellipsis. None of the unmatched claims carries a Critical or Major finding.

## 4. Consistency

`build_claims.py` found no problem after the changes, and `claims.json` was rebuilt from the blocks. Synthesis Appendix A was updated for E-04, G-03, G-04 and G-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | TRIM.SP is standard and every series reaches its level | yes: equal caps give 0.61 and 0.47 | none | — |
| C-01 | All six panels of Fig. 2 reach the dashed line | yes: the line itself is not demonstrated | none | — |
| C-03 | "Few tens of kelvin" is an order of magnitude, and rate peaks sit at 15-40 K | yes: half-level temperatures, one frequency test | none | — |
| D-02 | A susceptibility term growing on cooling would move the peak down, not up | no | answered with evidence | — |
| D-03 | The claim says "when present" | yes | none | — |
| E-04 | r is defined as the static-versus-dynamic indicator, so a lower r is what the sentence says; Fig. 2 shows freezing | no | verdict and severity lowered | Results, p. 7 (definition of r) and Fig. 2: freezing and r < 1 hold; only an absolute growth of the static width is not shown |
| E-05 | Central values rise monotonically | yes: not resolved | none | — |
| F-01 | Magnetism at every doping, superconducting or not | yes: full volume does not exclude dilute disorder | none | — |
| F-02 | Dilute moments would not reach every muon site | yes: dipolar estimate and dilute-alloy µSR | none | — |
| F-04 | A 5 K point lies below Tc,0 in both superconducting samples | yes: one point cannot show an anomaly | none | — |
| F-05 | Coexistence on both sides of the dome | yes: coexistence accepted, decoupling not | none | — |
| G-03 | Both methods see magnetism well above Tc, and µSR carries the freezing conclusion | partly | severity Major to Minor | Fig. 2 and Discussion, p. 8 (wTF as the direct evidence): the freezing conclusion rests on the µSR data, so correcting the Kerr temperature leaves it standing |
| G-04 | Ref. [24] compares with non-superconducting bulk LaNiO2 (85 K) | no | verdict Contradicted to Unsupported; severity kept (the headline decoupling claim loses its stated cross-method support) | ref. [24] Table I; nothing in the paper |
| H-01 | NMR on powders shows the same direction | yes: kept in narrower form | none | — |
| H-02 | Offered as plausible, pending the band evolution | yes: "can therefore only be reconciled" is stronger than that | none | — |

Also checked, although not Major: G-05. The paper's sentence pairs under-doped samples with the upturn, not with a Hall sign change, so ref. [68] does not contradict it outright; verdict Contradicted to Partially Supported (Discussion, p. 8).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 judged Contradicted on the absolute static width, which the sentence does not assert | Partially Supported, Minor; issue removed from Major list | group_E, 06 | E-04 | yes |
| 2 | G-03 rated Major | Minor, Medium confidence (preprint only) | group_G, ref_24, 06 | G-03 | severity |
| 3 | G-04 ignored the polycrystal comparison in ref. [24] | Unsupported, Medium confidence | group_G, ref_24, 06 | G-04 | yes |
| 4 | G-05 overread the sentence | Partially Supported | group_G, ref_68, 06 | G-05 | yes |
| 5 | D-02 did not answer the direction-of-shift reply | Argument added | group_D, 06 | D-02 | no |
| 6 | Rate differences described as if all three values differed | Reworded | group_E, 06 | E-05 | no |
| 7 | "0.49-0.71 at 5 K" | 0.49-0.68 | 06 | C-01 | no |
| 8 | Missed: x = 15% small rise at 10 K; Fig. 2d points with no logged run; 10% and 20% steepest rise at 20-30 K | Added | group_C, D, F, 05, 06 | C-02, D-01, F-04 | no |
| 9 | Citations used beyond what was opened or what they say | Trimmed | group_E, 05 | E-04, B-04 | no |

Final sweep: after corrections, no source is marked as an error, and the old E-04, G-04 and G-05 wording was searched for and replaced.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. [64]), on which only G-02 (Cannot Evaluate, Minor) rests.
