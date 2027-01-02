# Group C: electrochemical performance

### C-01: 10 of 12 beyond the literature front

**Claim (verbatim).** "Across three rounds, 10 of 12 AI-selected P2 cathodes surpass the Pareto front constructed from the collected literature data." (Abstract)

**Internal evidence.** Recomputed from Table 1 against the front in Fig. 3F: R1-2 and R1-3 are dominated by the Ref. 40 point (180, 93.5); the other ten are not dominated, so the count follows from nominal values. Three of the ten pass by a few mAh/g or less (R1-4 182.3, R2-2 181.4, R2-4 180.1 against points at 180–182). No cell count or scatter is given.

**Literature.** The front mixes protocols. Ref. 39 reports 86.8 % retention over 80 cycles at 10 mA/g, not 100 cycles at 1 C [C-009]; Ref. 37 uses 1.5–4.4 V [C-007], and reports 210 mAh/g at 0.1 C for a P2 oxide with 34.9 % retention, above the capacity of the front's last point [C-007]. The paper says conditions differ (p. 10).

**Alternatives.** A wide voltage window (1.5–4.5 V for Fig. 4D) raises capacity relative to literature points taken in narrower windows.

**Standard practice.** Matched conditions, replicates (P-20, P-24) [C-001].

**Strongest reading.** On nominal single values, ten of the twelve are not dominated by the plotted literature points, which were measured under differing conditions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3F; paper: Table 1; C-009; C-007
- **Would settle it:** replicate cells with uncertainties, compared with literature compositions remade and cycled under the same protocol.
- **Summary:** The count follows from single values against a protocol-mixed front, some margins being very small.

### C-02: 70 % and 155 % above the best reported

**Claim (verbatim).** "R3-4 ... delivers a discharge capacity approximately 70% higher and 100-cycle retention approximately 155% higher than the best reported values in literature at the capacity-retention frontier." (p. 10)

**Internal evidence.** The arrows in Fig. 3F show what is meant. 203/120 = 1.69 compares R3-4 with the frontier point of the same retention (Ref. 38, about 99 %). 98.85/39 = 2.53 compares it with the frontier point of similar capacity (Ref. 8, about 206 mAh/g). Read so, the arithmetic agrees with the figure. Read as worded, it does not: R3-4 exceeds neither the best literature capacity in the figure (206) nor, measurably, the best retention (about 99 %). Each margin rests on one literature point.

**Literature.** Neither end point could be checked in full: the Ref. 38 abstract gives 94 % retention without rate or cycle number [C-008], and the Ref. 8 abstract gives 118 mAh/g for its headline material [C-006]. Refs. 39 and 37 quote 214 and 210 mAh/g initial capacity [C-009] [C-007].

**Alternatives.** The plotted end points may be other samples or windows in the full texts.

**Standard practice.** Compare each metric at matched values of the other and under matched protocols (P-17).

**Strongest reading.** In Fig. 3F, R3-4 has about 70 % more capacity than the plotted literature point of equal retention, and about 155 % more retention than the plotted point of similar capacity, under differing protocols.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3F; paper: p. 10; C-006; C-008; C-009; C-007
- **Would settle it:** the sentence reworded to matched values, with both end points confirmed and remade under one protocol.
- **Summary:** The margins hold only at matched values, against single unverified points measured under other protocols.

### C-03: beyond the predicted literature maxima

**Claim (verbatim).** In the registry. (p. 10)

**Internal evidence.** Measured R3-4 values are compared with LaSAN predictions for literature compositions. LaSAN's predictions are compressed toward the middle (A-07). Like for like, R3-4's own predicted retention is 89.29 ± 3.45 % (Table 1), below the predicted literature maximum of 91.76 %. Fig. S27 is not supplied.

**Alternatives.** The difference between a measurement and a model prediction includes model error: for R3-4 retention that error is 9.6 points.

**Standard practice.** Measured against measured under one protocol (P-8).

**Strongest reading.** R3-4's predicted capacity (200.2) exceeds the predicted literature maximum (186.8); its predicted retention does not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-07
- **Basis:** paper: Table 1; paper: p. 10
- **Would settle it:** remake the best literature compositions and cycle them with R3-4.
- **Summary:** Measurements are compared with shrunken predictions; like for like, retention is not exceeded.

### C-04: 203 mAh/g at 0.1 C

**Claim (verbatim).** "The best cathode delivers 203 mAh g-1 at 0.1 C" (Abstract)

**Internal evidence.** Fig. 4A and Table 1 give 203.04; Fig. 4D (1.5–4.5 V, 0.1 C) starts near that value. Derivation: M(R3-4) = 102.45 g/mol, so one electron is 26801/102.45 = 261.6 mAh/g and 203 mAh/g is 0.776 Na per formula unit. The as-made solid holds 0.66 Na, 172.7 mAh/g. The initial Coulombic efficiency read from Fig. 4A is about 104 ± 1 %, so the first charge was about 196 ± 2 mAh/g, 13 % more than the sodium in the formula. Fig. 4D suggests a first-cycle efficiency of about 98 % instead, which gives about 207 mAh/g, 20 % more; either way the excess remains. That excess cannot be sodium from the stated composition; electrolyte oxidation or a composition different from the nominal one would be needed. Discharge above charge is expected for a sodium-poor P2 oxide against Na metal, which supplies the extra Na.

**Literature.** Ref. 39 likewise reports charge beyond the transition-metal limit and attributes part to electrolyte reaction or oxygen [C-009].

**Alternatives.** Parasitic charge at high voltage; Na content above nominal (3 % excess Na2CO3 allows only about 0.68); capacity from electrolyte reduction near 1.5 V.

**Standard practice.** Voltage window, first-cycle curves, several cells with scatter, measured composition (P-20, P-24) [C-001]. The text gives no window for Fig. 4A.

**Strongest reading.** One Na half-cell value of 203 mAh/g, apparently in 1.5–4.5 V, using sodium from the metal counter electrode; it is not the capacity available in a full cell without added sodium.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Fig. 4A, D; C-009
- **Would settle it:** first charge and discharge curves with window, the ICP composition (table S16, cited but not supplied) and replicate cells.
- **Summary:** A single half-cell value whose first charge exceeds the sodium inventory.

### C-05: 98.9 % after 100 cycles at 1 C

**Claim (verbatim).** "98.9% retention after 100 cycles at 1 C" (Abstract)

**Internal evidence.** The only main-text evidence is one bar in Fig. 4B; curves are in figs. S31–S33. The voltage window and number of cells are not given. It is 9.6 points above the model's 89.29 ± 3.45 %. At 0.1 C in 1.5–4.5 V the same material keeps 89.7 % after 50 cycles (Fig. 4D). The capacity at 1 C is about 130 mAh/g (Fig. 4E), so this retention does not apply to the 203 mAh/g quoted beside it.

**Literature.** Loading and cell design affect retention; the loading here is about 2 mg/cm2 [C-001].

**Alternatives.** A narrower window at 1 C; slow activation that masks fade; cell-to-cell scatter.

**Standard practice.** Capacity-versus-cycle curve, window, replicates (P-20, P-24).

**Strongest reading.** One low-loading half cell kept 98.85 % over 100 cycles at 1 C under unstated voltage limits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, D, E; C-001
- **Would settle it:** the 1 C curves with stated window for at least three cells.
- **Summary:** One bar, no window or replicates, and it refers to the 1 C capacity of about 130 mAh/g.

### C-06: 0.009 % per cycle over 4000 cycles at 20 C

**Claim (verbatim).** "0.009% average capacity decay per cycle over 4000 cycles at 20 C." (Abstract)

**Internal evidence.** Evidence only in figs. S39–S40, not supplied. Calculation: 0.009 % x 4000 = 36 %, so about 64 % retention. The main text shows 70.2 % after 1200 cycles at 10 C, 0.025 % per cycle, so the 20 C decay per cycle would be 2.8 times smaller than at 10 C. That can happen when less capacity is cycled, so it is not a contradiction.

**Alternatives.** Very small initial capacity or a different window at 20 C.

**Standard practice.** Curve, initial capacity, window, loading, replicates (P-20).

**Strongest reading.** Not assessable.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12; paper: p. 25
- **Would settle it:** figs. S39–S40 and the underlying cycling data.
- **Summary:** The headline long-life result is only in material not supplied.

### C-07: Cu-free comparison

**Check.** Fig. 4D: 89.7 % against 79.8 % after 50 cycles; Cu-free starts at 206.8 mAh/g. One cell each; the Cu-free powder shows extra reflections (D-02), which affects attribution, not the observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The difference is visible in Fig. 4D for one cell of each.

### C-08: rate recovery

**Check.** Fig. 4E: about 145 mAh/g on return to 0.5 C against about 152 at first 0.5 C, about 95 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recovery read from Fig. 4E agrees.

### C-09: GITT and impedance

**Check.** Figs. S36–S38 are not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Summary:** Evidence is only in supplementary material.

### C-10: 1200 cycles at 10 C

**Check.** Fig. 4F prints 70.2 % and 61.1 %; end capacities are about 50 and 43 mAh/g. The percentages depend on which early cycle is the reference. One cell each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 4F for single cells.

### C-11: compares favorably with recent oxides

**Check.** Table S13 is not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Summary:** The comparison table is not available.

### C-12: 171.3 Wh/kg pouch cell

**Claim (verbatim).** In the registry. (p. 12)

**Internal evidence.** Table S14 is not supplied. Estimate: 1.45 Ah x about 3.1 V (assumed from Fig. 4G) / 171.3 Wh/kg = 26 g total mass. The cathode holds about 173 mAh/g of its own sodium (C-04) before hard-carbon losses, so a full cell without added sodium cannot use the half-cell 203 mAh/g. Presodiation, electrolyte mass and electrode loadings are not stated.

**Alternatives.** Presodiated anode or a sacrificial sodium source.

**Standard practice.** Full mass breakdown (P-24) [C-001].

**Strongest reading.** A 1.5 Ah pouch cell was built and cycled.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12; C-001
- **Would settle it:** table S14 with masses and any presodiation.
- **Summary:** The mass budget is in material not supplied.

### C-13: pouch cycling

**Check.** Fig. 4H: about 1.47 Ah falling to about 1.38 Ah over 300 cycles, 94 %. One cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 4H for one cell.

### C-14: unprecedented 4000 cycles

**Claim (verbatim).** In the registry. (p. 18)

**Internal evidence.** The 4000-cycle data are not supplied (C-06), and no main-text comparison of cycle numbers at high rate is given; table S13 is missing.

**Alternatives.** Comparable or longer lives may exist at similar rates; no source was opened that settles it either way, so none is asserted here.

**Standard practice.** A stated comparison with prior records (P-14).

**Strongest reading.** A long high-rate test is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: p. 18
- **Would settle it:** a documented comparison of cycle number, rate, window and retention with prior work.
- **Summary:** A priority claim with no comparison shown.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
