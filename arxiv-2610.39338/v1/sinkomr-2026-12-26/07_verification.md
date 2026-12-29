# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Gao et al. 2008 | metadata | could not open | — | stays unverified; statements in E-02 and E-09 reworded as the paper's description of it |
| C-010 | Florang et al. 2026 | none | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-007 and C-009 (8 sources; C-009 for the abstract only). Some had errors in how the review described them or in the quotation recorded (corrections 2 to 5); the sources themselves support the statements as now written.

Record check (`verify_citations.py`): 9 records match and 1 entry has no identifier (C-010), after adding the year to C-007. Quotations: C-001, C-003 to C-007 match the downloaded text; C-009 matches the abstract in the OpenAlex record; C-002 was confirmed by reading the passage, since its superscripts break a plain match. C-007 has no Phase 4 file; its two statements used by the review (a uniform density of states gives a linear specific heat; about 100 ppm, integrated up to 10 K) were found in the arXiv v1 text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1: Nb and Cu loss per encounter | 5.7e-3, 1.8e-2 | 5.7e-3, 1.7e-2 to 1.8e-2 | (7.39/968)×0.745; (22.8/968)×0.736 | yes |
| C-04: Nb with stated volume | 2.0e-3 | 2.0e-3 | 1.8e5/0.07 µm² = 2.57 mm²; (2.6/968)×0.745 | yes |
| B-02, F-03: estimator ratio | 0.45 vs 0.33, about 40% | 1.36 to 1.40 | 0.45/0.33; App. E states about 40% | yes |
| I-2, C-06: loss probability at 0.45 to 0.48 | 0.001 to 0.0015 | about 0.0011 to 0.0013 | read from Fig. 3 right, absorption near 0.1 | yes (the condition on absorption probability was added) |
| E-05 | 7.8 eV/ng/mK, 21 meV/µm³/mK | 7.9, 21.2 | 34e-6/26.98 J/g/K; ×2.70 g/cm³ | yes |
| E-06 | 12.8 keV; about 7 keV | 12.7 keV; 7.2 keV | 21 meV×11,900×51; 3.1e3×11,900×196.1 µeV | yes |
| E-10 | about 10 ppm | 10 ppm | 7.4e9 / (6.0e10 µm⁻³ × 11,900 µm³) | yes |
| G-04 | 8% at f_abs = 1 | 8.0% | η_prompt 0.615, η_ph 0.0244; (1/0.34 − 1)/(25.2 − 1) | yes; but the small-f_abs limit gives 3.1% (correction 8) |

Figure values behind Major findings were read again from renders of Figs. 2, 3, 6, 7, 11, 15, 20 and 21.

## 3. Quotations

All 36 claim texts were matched by `build_claims.py` against the paper's text: 35 exact. C-01 was not matched because a figure splits the sentence in the extraction; it was checked by eye on page 6 and is verbatim. The quotations attributed to the paper in the Major findings (App. E "about 40%", App. F "identical conclusions", App. F.5 "thermal") were found in the text.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the corrections below. `claims.json` was rebuilt from the registry and blocks afterwards. Group summary counts for B, F and G were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | 34% is defined as the frequency-shift response, and App. E openly gives the ΔT value | partly | answered with evidence: Sec. III.B and IV.B on proportionality added; Major kept, since the abstract and the 0.2% do not carry the difference | — |
| B-04 | The corners are at different distances, so the large gap compares unlike positions; each arm falls just past its own corner | no | verdict lowered (Contradicted to Partially Supported), severity Major to Minor | Fig. 2, corner markers at about 13.1 and 14.0 mm (top and bottom panels). Isotropy holds to about 11 mm and the far-field level behind the loss argument is unaffected |
| C-04, C-05 | Loss tied to features leaves residuals near them (App. C), and model F includes a weak Nb sink yet still needs face loss | partly | answered with evidence (scan over strengths still missing; F has no copper); Major kept | — |
| C-06 | "Approximately 0.2%" is an order-of-magnitude inference | yes, in C-06 | none; Major kept, as the value could be nearly halved | — |
| E-03 | The agreement is called qualitative, the excursion is excluded openly and modelled with a Schottky term | no | severity lowered (Major to Minor); verdict unchanged | Sec. IV.B "While the agreement with data is qualitative"; Sec. V.A exclusion below 150 mK; App. G. The broader statement, ΔT far steadier than Δf/f, survives |
| E-09 | Sec. V.A rules out a saturating quasiparticle temperature; the time constant is shorter than the quasiparticle lifetime (App. F) | no | answered with evidence in E-09 and I-3; Major kept, since Sec. VI presents the added heat capacity as a finding | — |
| F-01 | The low-temperature rise is sensor-limited, and the assumption is stated | yes, in F-01 | none; Major kept, since the abstract states the result without the assumption | — |
| F-03 | "Identical conclusions" concerns the qualitative result and ring-up, and App. E states the 40% | no | verdict lowered (Contradicted to Partially Supported); severity kept Major, tied to B-02 | App. F sentence and Fig. 15 insets: the isotropic, flat far field is shared; the ratio is not |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said each sink was simulated at one, nominal strength; model F uses Nb at 0.1 | "without an added face loss, only nominal strengths" | group_C, 05, 06 | C-04, C-05 | no |
| 2 | C-002 described as reporting "qualitative agreement" and as concerning the same device design; its over-predicting simulation is of a Mask B design | rewritten to what the source says | group_B, group_C, ref_9, 06 | B-02, C-04 | no |
| 3 | Temples 2024 said to fall short of the paper's "1% to 10%", which the paper cites to [8, 9]; recorded quotation concerned energy resolution; temperature range misstated | criticism removed; quotation and range replaced | ref_11, 06, citations.json | — | no |
| 4 | Spot size "at or below about 100 µm at 625 nm, bench and cryogenic" not what Ref. [15] tabulates | stated as tabulated; quotation extended | group_A, ref_15, citations.json | A-01 | no |
| 5 | "Escape probability" for Yelton et al.'s fitted parameter; C-007 without year; C-006 title cut; Gao's content stated without having opened it | fixed | ref_34, group_E, 06, citations.json | E-02, E-09 | no |
| 6 | B-04 ignored the unequal corner distances | block rewritten; moved from Main problems to Minor points; figure caption changed | group_B, 05, 06 | B-04 | yes: Contradicted/Major to Partially Supported/Minor |
| 7 | E-03 and F-03 rated more strongly than the paper's text allows (section 5) | re-rated | group_E, group_F, 06 | E-03, F-03 | E-03 Major to Minor; F-03 Contradicted to Partially Supported |
| 8 | G-04 judged Contradicted, but 3% follows from the equations for small f_abs, which the paper allows | re-judged | group_G, 06 | G-04 | yes: Contradicted to Partially Supported |
| 9 | Minor: off-KID peak ratio at 10 mK given as 0.5–0.6; constant-δn_qp energy given only for the factor Δ; E-09/I-3 range "above 110 mK" included the 340 mK outlier | about 0.5; both factors; 110 to 320 mK | group_B, group_E, 06 | B-02, E-06, F-01 | no |
| 10 | H6 and H8 listed as headline in Phase 0 but not in the registry | reason noted | 00 | E-03, E-05, E-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the thermal/quasiparticle equivalence as the paper describes it, E-02 and E-09); C-010 (the precedent for a constant off-KID component, App. F.4). No Critical or Contradicted finding rests on either.
