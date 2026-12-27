# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List of sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [79] Hirschfeld and Goldenfeld | metadata | could not open | none | keep as unverified; no verdict rests on it alone |
| C-009 | [86] Shi et al. | metadata | could not open | none | keep as unverified; cosmetic point judged from title |
| C-010 | [57] Tamai et al. | metadata | could not open | none | keep as unverified |
| C-011 | Prozorov and Kogan 2011 | metadata | could not open | none | added to the table (was cited in P-22 without an entry) |
| C-012 | [84] Nelson and Kosterlitz | metadata | could not open | none | added to the table (was cited in the E-02 block without an entry) |

Valid: C-001 to C-007 (7 sources). Record lookup: 12 of 12 match. For C-001 to C-007 the recorded quotations and the statements attached to them were checked against the downloaded arXiv texts (two quotations are split by the two-column or page layout and were matched by eye). Journal versions were not read.

## 2. Numbers

The disc values were recomputed with the review's solver; its agreement with the paper's COMSOL values in Table II is the independent check on the solver.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | χ(0) = −0.90 / −0.95 at 0.522 µm | −0.900 / −0.952 | d = 10 / 25 nm, a = 2.55 mm | yes |
| B-02 | −0.648 at a = 1.95 mm | −0.648 | a = (12 mm²/π)^½ = 1.95 mm | yes |
| B-02 | total Δf 8.6–105 kHz, factor 12 | 8.6 to about 104–105 | Fig. 1 plateaux | yes |
| B-04 | −0.60; 1.47 µm | −0.597; 1.47 µm | 1.14 × (10/6)^½ | yes |
| C-02 | \|χ\| 0.036, 0.0093 at 10, 20 µm | 0.036, 0.0093 | disc solver | yes |
| E-02, E-03 | T_BKT⁰ 82 and 38.5 K | 81.8, 38.5 K | πħ²d/(8µ0e²k_Bλ²) | yes |
| E-02 | T_BKT/Tc 0.91, 0.82 | 0.913, 0.827 | self-consistent d-wave | yes |
| E-04 | 0.92 µm (0.84–0.99) | 0.92 (0.84–0.99) | 1.095 × (d/10 nm)^½ | yes |
| D-06, D-07 | t* 0.07, 0.215, 0.65, 1.9; Γ/Γc 0.08 at n = 1.6 | same | Eqs. (1), (2) | yes |
| B-07 | λ/d = 114 | 114 | 1.14 µm / 10 nm | yes |

## 3. Quotations

All 33 claim texts were compared mechanically with the paper's text: 26 exact, 6 as words only (B-02, C-01, C-02, D-01, D-09, E-04), 1 not found (B-03). All seven were checked by hand against the layout text and are verbatim (B-03 is split by the Fig. 2 caption). The quotation from Sec. VI in the C-01 block is verbatim.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after the changes below (`claims.json` rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | the deficit is real electrodynamics and χ(0) was scanned | yes | none | — |
| B-02 | λ(0) is disclosed as an input | yes | none | — |
| B-05 | interface is depleted; [30] is one spot in an inhomogeneous film | partly | answered with evidence (spread too small; Sec. V gives 0.90 µm) | — |
| C-01 | Sec. VI says inhomogeneity is not excluded | yes | none | — |
| C-02 | onsets and sharpness agree | yes | none; Sec. III caveat on Tc added | — |
| D-01 | two well-behaved films and [30] exclude a clean s-wave | yes | none | — |
| D-02 | wording is hedged ("possibly") | yes | none | — |
| D-05 | Table I is a lower bound and MnBi2Te4 fits near it | yes | none | — |
| D-10 | "most likely", by exclusion of large λ(0) | partly | answered; confidence High to Medium | — |
| E-01 | every estimate is of order 1 µm | yes: no measurement here yields it | none | — |
| E-02 | thickness, √d scaling, no observed BKT and use as a bound are stated | no | severity lowered, Major to Minor | Sec. V, "at d = 10 nm (the bound scales as √d, giving 0.9 µm at d = 6 nm)" and "The estimate is used only to bound λ(0)". The claim states its condition; over the paper's 6–10 nm the large fitted λ(0) stay excluded, so the conclusions stand with a caveat |
| F-01 | only "no systematic dependence" is claimed | yes | none | — |
| F-02 | as-grown bare FeTe does not superconduct | no | answered with evidence ([26], [30]); confinement still not shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated Major for a limitation the paper largely states | Minor; main problem I-5 removed, I-6 renumbered I-5, point moved to the minor list | group_E, 06 | E-02 | no (severity) |
| 2 | E-02 block gave only the thicker-layer alternative | added the thinner estimate of [26] | group_E, ref_26, citations | E-02 | no |
| 3 | D-10 confidence High for a judgement on a hedged claim | Medium | group_D, 06 | D-10 | no (confidence) |
| 4 | F-02 and synthesis omitted that as-grown bare FeTe does not superconduct | added | group_F, 06, ref_26, ref_30, citations | F-02 | no |
| 5 | C-02 said no exposure time is given, without noting the Sec. VII B sentence | reworded; Sec. III near-Tc caveat added | group_C, 05 | C-02 | no |
| 6 | Checklist P-23 and P-24 pointed to C-002 ([29]) for the λ(0) measurement | C-001 ([30]) | 01, citations | none | no |
| 7 | Two cited sources lacked table entries | C-011, C-012 added | citations, 06 | none | no |
| 8 | Defence replies missing for B-05, D-10, B-07; A-04 omitted that [26] calls two-coil a whole-sample probe | added | group_A, group_B, group_D | A-04, B-05, B-07, D-10 | no |
| 9 | Synthesis omitted the inverted thickness equivalence and the 0.90 µm below the stated lower bound | added | 06 | B-04, B-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (form of Eqs. 1–2, D-06 and D-07 context); C-009 (cosmetic point on [86]); C-010 (Table I mass support); C-011 (standard practice in checklist item P-22); C-012 (jump condition, E-02). No Critical finding, Major finding or Contradicted verdict rests on one of them alone.
