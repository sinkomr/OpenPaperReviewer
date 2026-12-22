# Group D: Rate interpretation and measured feedback

### D-01: Agent rate and dead-time model

**Claim (verbatim).** "Given the two fits as numbers, the agent applied a rule it had stated in advance, a thickness r(t − t0) with a dead time t0 of 6.07 s per deposit and rates of 0.04718 nm/s for Ru and 0.05516 nm/s for C." (Sec. 7.3; Table S4)

**Internal evidence.** Arithmetic reproduces the dwells: 1.473/0.04718+6.07 = 37.29 s; 5.378/0.05516+6.07 = 103.57 s. The two fits used (runs 2-3) hold one bilayer dwell per material (31.26 and 133.43 s): two equations, three unknowns (rRu, rC, t0). The adhesion layer (418.17 s, refitted at 13.1 nm) was a second Ru dwell, which Sec. 8.1 and Table S4 say the agent did not use; the rule predicts 19.4 nm for it. t0 follows from setting rRu near the recorded 0.04711: 31.26 - 1.19/0.04718 = 6.0 s. Later data contradict the Ru part: predicted 1.47 nm at 37.29 s, measured 0.192 x 6.695 = 1.29 nm (13% short); predicted 19.7 nm for the 423.65 s film, measured 12.82 nm (35% short). Carbon agrees: predicted 5.38 and 5.35 nm, measured 5.41 and 5.38; but a plain proportional rate of 0.0525 nm/s with no dead time also fits each C layer to within 0.9%, so the C data do not show a dead time either.

**Literature.** No source is cited for a shutter dead time, and none is measured.

**Alternatives.** Ru effective rates are 0.038 (31 s), 0.0345 (37 s), 0.033 (43 s), 0.030 nm/s (424 s), also in run order. Source drift with time, thickness-dependent growth or interface mixing, and Gamma-density correlation in the fit could each produce this; none is tested.

**Reply from the paper.** The rule is presented as the agent's own, not as a measured dead time (Sec. 8.2); accuracy is claimed for carbon only (Sec. 8.1), and Sec. 7.3 reports the deficit in Ru. Sec. 9's statement that the agent corrected its rates stands as a description.

**Standard practice.** At least two dwell times per material before fitting a rate and an offset (P-16).

**Strongest reading.** The agent's correction brought the C dwell to the right value and moved the period within the threshold. It did not establish a Ru rate or a dead time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 7.3; paper: Table 3
- **Would settle it:** Single-material films at three or more dwell times, in one session.
- **Summary:** The rule was applied as described, but its dead time is not determined by the data and its Ru part fails on runs 4 to 6.

### D-02: Carbon accurate, deficit in Ru

**Claim (verbatim).** "The carbon rate came within 0.6% of the agent's value, and the remaining deficit of 2.3% was in Ru." (Sec. 7.3)

**Internal evidence.** Run 4: C = 5.41 nm against 5.377 predicted (0.6%). Ru = 1.285 nm against 1.473 nm: -0.19 nm, partly offset by +0.03 nm C, giving the -0.155 nm (2.3%) period deficit.

**Literature.** Not applicable.

**Alternatives.** Gamma fit error would move thickness between layers.

**Standard practice.** State layer thicknesses, not only d and Gamma (P-15).

**Strongest reading.** The period deficit is mainly in Ru, and the Ru layer was 13% below the agent's prediction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 7.3
- **Would settle it:** A table of fitted layer thicknesses with uncertainties.
- **Summary:** Carbon agrees; the 2.3% is a net period deficit, while the Ru layer itself was about 13% short.

### D-03: Difference fell through two iterations

**Claim (verbatim).** "Across four scored depositions, the relative period difference fell from 20% on the calibration as given to 2.26% after one measured-feedback iteration and 0.79% after a second." (Abstract; Sec. 9)

**Internal evidence.** Table 3, Fig. 5b and text agree; values recomputed under C-01, C-04, C-05.

**Literature.** Not applicable.

**Alternatives.** The last step could be scatter or drift; that is judged in D-04, since this sentence reports what was observed.

**Standard practice.** Replicates of corrected recipes (P-12).

**Strongest reading.** As written, as a report of four specimens.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. 9
- **Summary:** The reported sequence matches the four measured periods.

### D-04: Second correction reduced the residual

**Claim (verbatim).** "one fit and one corrected recipe brought the period inside the threshold, and a second correction reduced the residual further." (Sec. 8.4)

**Internal evidence.** Run 5 minus run 4 = 0.101 nm = 1.5% of 6.85 nm. Comparison scatters in the paper: 0.8% (one replicate pair, runs 2-3), 1.7% (three reference runs; 0.3% over two refined fits), and 1.6-1.9% drift within each stack, with opposite signs in runs 4 and 5. Run 5 also departs from the rule of D-01 (43.3 s Ru rather than 37.29 s).

**Literature.** Not applicable.

**Alternatives.** Run-to-run scatter or a drifting Ru source (D-01) could give the difference. The paper has no replicate at either corrected recipe.

**Reply from the paper.** The Ru dwell was raised from 37.29 to 43.3 s, Γ rose from 0.192 to 0.208 and the period landed in a band set in advance (6.78-6.92 nm). This supports the direction. It does not fix the size: at run 4's effective rates the change predicts +0.18 nm (+0.25 nm under the agent's model), against +0.10 nm observed, so something else moved by a comparable amount.

**Standard practice.** Repeat specimens before attributing a sub-2% change to a correction (P-12).

**Strongest reading.** The second corrected specimen was closer to target than the first. Whether the correction caused it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 8.4
- **Would settle it:** Two or three repeats each of the run 4 and run 5 recipes.
- **Summary:** One specimen per corrected recipe; the 0.10 nm step is comparable to the process scatter and within-stack drift.

### D-05: Ru source rate had fallen a third

**Claim (verbatim).** "a Ru source whose delivered rate had fallen a third below its record." (Sec. 8.4)

**Internal evidence.** Long depositions: about 0.030-0.031 nm/s (36% below). Ru layers in multilayers: 0.038, 0.038, 0.0345, 0.033 nm/s (19-31% below). The paper's Sec. 8.3 attributes the buffer error to applying a rate from 1.5 nm layers to a 19.7 nm layer, which is a different explanation from a fallen source.

**Literature.** Fitted Ru/C layer values depend on the interface model; not checked against a source in this run.

**Alternatives.** Thickness-dependent effective rate, or drift during the campaign; no single-film calibration from the reference period is shown.

**Standard practice.** Repeat of the calibration film type behind the record (P-5).

**Strongest reading.** The delivered Ru rate for long depositions was about a third below the recorded multilayer-derived constant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 8.4
- **Would settle it:** Films at short and long dwell on the same day, compared with a historical film.
- **Summary:** True of long Ru depositions; multilayer Ru layers were 19 to 31% short, and a fall of the source is not isolated.

### D-06: Gamma shortfall from Ru

**Check.** 0.192 and 0.208 are below 0.215 (by 11% and 3%); runs 4-5 are Ru-lean. The size differs from the adhesion-layer shortfall (36%), so 'same' is read as same source. Gamma has no quoted uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 7.3
- **Summary:** Gamma below target means less Ru fraction than intended.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
