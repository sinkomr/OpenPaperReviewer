# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Schuster et al., Nature 385, 417 (1997) | metadata | could not open (not read) | — | entry added as unverified; no verdict rests on it |
| C-010 | de Gennes and Friedel, J. Phys. Chem. Solids 4, 71 (1958) | metadata | could not open (not read) | — | entry added as unverified; no verdict rests on it |

Valid: C-001 to C-008 (8 sources). `verify_citations.py`: the records of C-001 to C-007 match. C-008 is not in the lookup registries; the Zenodo record was read directly and carries the paper's title, CC-BY-4.0 and the two files. The quotations of C-001 to C-007 were matched mechanically against the copies read; that of C-008 is in the notebook.

## 2. Numbers

The pipeline scripts were re-run and their sweep order checked against the notebook and database. The Fig. 3 drift fit takes the first 15 points after sorting VDR (low side), as the notebook does. Run 10 was swept downwards, so the notebook's Fig. 4 fit on the last points is on the low side.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 table | totals and ±10 mV values | same | re-run of the pipeline, both sides | yes |
| C-01 | changes up to 1.6π; 0.7π; 1.1π | 1.57π; 0.73π; 1.12π | 2.15−0.58; 0.011×66; 0.017×66 | yes |
| C-04, I-4 | +0.80π jump; 0.15π other branch | 0.80π; 0.15π | 2.15−2 | yes |
| A-06, I-2 | ratios and ±2% ranges | same | inversion of G/Gmax | yes |
| Topic 3 | expected fringe amplitudes; 0.47, 0.39 | same | 4r/(1+r)² × \|1−r\|/(1+r); 0.90/1.91, 0.75/1.91 | yes |
| D-05 | TK about 3 mK at Γ = 50 µeV | 3.1 mK | sqrt(UΓ)/2 × exp(−πU/4Γ)/kB | yes |
| A-02 | 142 µeV | 142 µeV | hvF/2L | yes |
| A-07 | U/Γ 0.9–1.1; occupation 0.31–0.69 | same | 350/380, 350/320; Eq. S3 | yes |
| D-06 | T/TK 0.05 | 0.055 | 50/900 | yes |
| C-07, Sec. 4 | differ by up to 0.35π | 0.25π (end medians) | 2.15−1.90 | no, corrected |
| B-07 | −0.13 to −0.04π for ratio < 1 | −0.15 to −0.04π | Eqs. S3, S6 over ±34 mV | no, corrected |

New check for the defence pass (model, not a measurement): Eqs. S3 and S6 with U = 350 µeV, Γ = 300 and 350 µeV, ΓL fixed and ln ΓR rising by 0 to 0.04 per mV. The dot-phase slopes in the two fit windows differ by at most 0.005 π/mV. The measured high-minus-low slope differences are −0.011, +0.001, +0.017, +0.021, +0.022 and +0.024 π/mV.

## 3. Quotations

Claim texts are compared with the paper's text by `build_claims.py`: 29 of 30 match exactly. D-07 was not matched because of a line-break hyphen ("phase-/coherent"); it was checked by hand on p. 5 and is verbatim. Figures 2 to 4 pages were looked at for the values the Major findings rest on.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. Verdicts, severities and confidences match the synthesis table (`validate_review.py`).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The low side has the right barrier most closed; ΓR varies across the map; the high-side fit gives curves Eq. 1 cannot produce | partly | answered with evidence (model slopes, section 2); reply stated in the block and I-1 | — |
| C-02 | Curve a is flat with the paper's fit and the model forbids a large shift at 0.15 | partly | kept: the background would then be chosen by the expected answer | — |
| C-03, D-01 | The feature grows within ±10 mV under both fits; 0.3 is clearly intermediate | yes | none | — |
| C-04 | The jump sits at a charge resonance, where Eq. 1 predicts a rise | no | answered with evidence (amplitude falls to 0.06); reply stated; "equally possible" removed. Major kept: the 2π total at ratio 3 depends on the branch | — |
| C-06 | A window wider than ±10 mV is required to include both resonances; limits are independent of U/Γ | no | window criticism removed; Major kept on drift and branch | — |
| D-04 | The second edge is sampled and about 55 µeV wide | partly | answered in block and I-4; Major kept: one edge only, at low fringe amplitude | — |
| A-07 | Zero-bias ridge with TK far above 50 mK; limits independent of U/Γ | partly | reply stated; Major kept: U/Γ ≈ 1 narrows the Kondo-regime description | — |
| D-06 | The paper only says the simple description is incomplete | yes (I-3) | none | — |
| A-06 | The ratios at 0.15, 0.28, 0.66 and 2.96 are stable, and those at 0.3 and 0.7 carry the departure from a step | no | severity lowered, Major to Minor | p. 3 and Fig. 1f (inversion, branch fixed by VDR): the departure from a step stands on points away from symmetry; what is missing is error bars |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 rated Major | Minor | group_A, synthesis, claims.json | A-06 | severity only |
| 2 | The marked ±10 mV valley used against the ±34 mV totals | removed | group_C, synthesis | C-06 | no |
| 3 | "Equally possible −1.2π branch" overstated | restated, amplitude evidence added | group_C, synthesis | C-04 | no |
| 4 | "Differ by up to 0.35π" | 0.25π | group_C, synthesis | C-07 | no |
| 5 | B-02 gave an unsourced account of how the earlier disagreement is "usually attributed" | replaced by what C-002 says | group_B | B-02 | no |
| 6 | Model-tail argument assumed fixed ΓR/ΓL | checked with varying ΓR | group_C, synthesis | C-01 | no |
| 7 | B-07 range | −0.15 to −0.04π | group_B | B-07 | no |
| 8 | Second phase edge not quantified | added | group_D, synthesis | D-04 | no |
| 9 | [8] and [21] mentioned without citation entries | C-009, C-010 added as unverified | citations.json, synthesis | B-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. [8], one of the three sources cited in B-02; the B-02 verdict rests on C-002 and C-003, not on it) and C-010 (ref. [21]; no statement rests on it).
