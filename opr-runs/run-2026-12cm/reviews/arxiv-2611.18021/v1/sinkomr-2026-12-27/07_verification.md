# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Gans et al. 2020 [29] | metadata | could not open | — | stays unverified; C-06 and C-07 rest on the paper and on C-001 |
| C-004 | LaMarche et al. 2021 [28] | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-005 | Pitois et al. 2000 [10] | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002 (2 sources). Their supporting quotations and the statements attached to them were compared with the downloaded arXiv texts. The record lookup matched all five records; the titles of C-004 and C-005 were completed. The searches for open copies logged in Phase 4 were not repeated for C-003 to C-005, since no Critical, Major or Contradicted item rests on them.

## 2. Numbers

Recomputed with new extraction scripts from the PDF's vector drawing, and a separate RK4 integration.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 slopes | 14.25, 1.85, 0.76, 0.10 N/m; 780 µN | 14.25, 1.85, 0.76, 0.099; 777 µN | marker coordinates against axis ticks | yes |
| A-02 Eq. (1) | 4.7, 2.0, 0.23, 0.095 N/m; ratio 50 | 4.74, 2.00, 0.226, 0.095; 49.8 | E w e³/4L³ with E = 64 GPa; (400/145)³(8/6)³ | yes |
| D-02 counts | 12/35, 10/29, 11/30 below v0 | same | filled markers with v_i < √mean(v_i² − v_f²) | yes |
| D-01 fit | v0 0.173, 0.347, 0.516 m/s | same; dashed curves start at these | as above | yes |
| D-02 lowest | 0.069, 0.28, 0.39 m/s; 40 % of v0 | 0.069, 0.277, 0.390; 0.40 | — | yes |
| D-02 attached above v0 | "some shots" | 0 at 34 nm, 3 at 65, 4 at 110 | open markers | synthesis narrowed to 65 and 110 nm |
| D-02, Fig. 6b | 7/16 wet, 3/21 PEHA | same | log-axis coordinates | yes |
| D-07 | 58 %, 39 %, 14 %, 12 %; s.e. 0.02, 0.04, 0.07 nJ | 59 %, 38 %, 13 %, 12 %; 0.022, 0.037, 0.068 | 2Δv/v0; s.e. of v_i² − v_f² | yes |
| D-06 | 46, 36, about 43 | 46, 36, 43 | 30 filled + 13 open at 110 nm | yes, now exact |
| F-04 | ×2.5, ×70; ×5.5, ×130 | 2.52, 67; 5.5, 131 | Fig. 6c coordinates | yes |
| E-01 F_c × b | about 10⁻¹² J | 9.2 × 10⁻¹³ J | 14.2 µN × 65 nm | yes |
| E-01 integral | 1.5 to 3.6 × 10⁻¹¹ J | 1.50, 2.46 (65 nm), 3.6 × 10⁻¹¹ J | 4πγR L_c ln[(25 µm + 2L_c)/(b + 2L_c)] | yes |
| E-01, E-02 rupture estimate | 10⁻¹⁰ J at 65 nm | 0.82, 1.13, 1.47 × 10⁻¹⁰ J at 34, 65, 110 nm | πγ√(2 V D), V = 4πR²b | yes |
| E-02 gap | "factor of several" | 1.9, 5.5, 9 (estimate); 10, 25, 38 (D.11) | E_detach / work | restated |
| E-02 static scaling | 1.8 against 9 | 1.80, 8.9 | √(110/34); 1.375/0.154 | yes |
| E-04 | Ẋ² ≤ V0² − 4 ln[(X+2)/(X0+2)] | same | 1 − X/(X+2) = 2/(X+2); Y ≥ 0 while Ẋ > 0 | yes |
| E-05 windows | 34 nm: 0.21, 0.30, 0.36; 110 nm: 0.34, 0.50, 0.61 m/s | 0.212, 0.300, 0.358; 0.339, 0.495, 0.607 | RK4, 1, 10, 50 ms | yes |
| E-05 15–20 ms against D.11d | about 10 % | within 11 % at seven thicknesses | same code | yes |
| E-05 rupture length | not stated | 0.14–0.25 (34 nm), 0.19–0.37 (110 nm) | escape at L = 10–200 µm | added |
| E-05 panels | V0 = 7 is 0.16 m/s; V0 = 5 turns near X = 5 | 0.162; 5.3 | τ = √(m L_c/2πγR) = 19 µs at 110 nm | yes |
| Others at random: A-04, C-05, D-04, F-02, B-03 | 0.14 µN/pixel; 0.70 and 0.35 at 34 nm; drag 2 against 100 nN; ×3, ×2.5, ×1.7; 0.005–0.5 mm/s | 0.14; 0.70, 0.34; 1.7 against 101 nN; 3, 2.5, 1.7; same | from the blocks' own inputs and the rendered figure | yes |
| §4, cosmetic "104 times smaller" | paper misprints 10⁴ | the PDF shows 10⁴ | page 4 rendered | **no**: text-extraction artefact, point removed |

## 3. Quotations

All 42 claim texts were matched by script against the raw text: 37 exact. C-04, D-01, D-07, E-01 and F-07 were checked by hand against the layout text and page images; all are verbatim and correctly located.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | §4.2 states wide dispersion, likely from coating heterogeneity, and says how v0 is fitted | partly | kept Major (headline, narrower form stands); §4.2 note added | — |
| D-02 | v0 is the threshold of a typical pair; heterogeneity spreads the others | yes, under Alternatives | kept: the text still calls it the minimum in §4.1–4.3 | — |
| A-02 | only the soft 8 cm beam is used for forces, and it follows Eq. (1); energies use no stiffness | partly | severity lowered to Minor | §3.2 ("used for most of the adhesion force measurements") and Fig. 1c inset: no reported result uses the discrepant curves; only labels or a table need correcting |
| E-01 | the sentence is an order-of-magnitude aside that "suggests" dissipation; a better estimate still lies below E_detach | no | severity lowered to Minor; verdict kept | §4.3 and Eq. (D.11): integrating the paper's own law keeps the work below E_detach, so the suggestion drawn survives |
| E-02 | even the review's corrected estimates leave most of the energy unexplained by static capillarity | no | verdict lowered from Unsupported to Partially Supported; severity to Minor | §4.3 ("This suggests") with Eq. (D.11); no abstract or §6 conclusion uses it |
| E-04 | at high V0 the turnaround is far beyond any real bridge; a rupture length is implied | partly | severity lowered to Minor; verdict kept | §4.3 claims only the order of magnitude, which survives with any rupture length tried |
| E-05 | only the order of magnitude is claimed | no | severity lowered to Minor; verdict kept | §4.3: all windows of 1–50 ms and rupture lengths of 10–200 µm give values within a factor of 3 of experiment |
| F-04 | Fig. 6c caption: all particles tested are included, so 5.5 and 130 are right | partly | kept Major (headline rule); synthesis issue reworded to lead with this reply | Fig. 6c caption answers the comparison-set objection; the 15 nm point stays unresolved |
| F-05 | the two quantities are defined as quasi-static and kinetic, and §4.3 says E includes dissipation | yes | kept Major: "fundamental" is not shown (headline rule) | — |
| F-06 | the abstract says "suggesting", and §6 leaves bulk roles to future work | partly | kept Major: "equally" has no support (headline rule) | — |

Severity changes: A-02, E-01, E-02, E-04, E-05 from Major to Minor, for the reasons above.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | five severities overstated on the rubric's tests | Major to Minor | group_A, group_E, synthesis | A-02, E-01, E-02, E-04, E-05 | no |
| 2 | E-02 judged Unsupported although corrected estimates point the same way | rewritten, with the computed gaps | group_E, synthesis | E-02 | yes |
| 3 | issue on ratios implied the conclusion's numbers were wrong | reworded: they are right with all points; one point is unresolved | synthesis | F-04 | no |
| 4 | false cosmetic point on "104" | removed | synthesis | none | no |
| 5 | integration limit of E-01 not justified | stated as a choice, with a sensitivity value | group_E | E-01 | no |
| 6 | "some shots above v0" not true at 34 nm | limited to 65 and 110 nm | synthesis | D-02 | no |
| 7 | open markers at 110 nm "counted by eye" | exact count from the vector drawing | group_D, synthesis | D-06 | no |
| 8 | Fig. 5b crop cut off the axis label | recropped from the PDF | figures/fig5b.png | none | no |
| 9 | two reference titles shortened | completed | citations.json | none | no |

Final sweep: no source was marked as an error, so there is no such use to remove.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [29] (C-003), [28] (C-004) and [10] (C-005). What the review says [29] reports (γ = 24 mN/m, B ≃ 230 nm, in C-06 and C-07) comes from C-001. No verdict of Contradicted and no Major severity rests on any of the three.
