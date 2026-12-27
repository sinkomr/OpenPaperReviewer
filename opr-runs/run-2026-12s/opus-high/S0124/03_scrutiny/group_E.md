# Group E: Loop shifts and oxide pinning

Passages re-read: Sec. 3.2.2 (pp. 7–8), Sec. 3.2.3 (pp. 9–10), Figs. 6a, 8, 11, 12, Table 1. Fig. 11 was read at 300 dpi (±2 Oe); Fig. 6a at 800 dpi (`05_methods.md`, M-4, M-5).

### E-01: +50 Oe shift of the 4 nm loop at 175 K

**Check.** Pixel reading of the 4 nm loop in Fig. 6a gives zero crossings at −1.08 and +1.18 kOe, a shift of ≈ +50 Oe with a reading uncertainty of about ±30 Oe; Fig. 11 and Table 1 give +48 Oe. The value is measured on one loop of one sample at one temperature, with no uncertainty and no stated field step (P-3, P-21). As a reported measurement it stands; whether it exceeds the instrumental offsets is judged under E-03 and E-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; Fig. 11; Table 1
- **Summary:** +48 Oe in Fig. 11 and Table 1; Fig. 6a re-read gives ≈+50 Oe.

### E-02: −55 Oe (2 nm), < 10 Oe (6, 10 nm); ≤ 20 Oe by 250 K

**Check.** Fig. 11 reads −55, +7 and −10 Oe at 175 K, and between +11 and −4 Oe at 250 K, matching Table 1 and the text ("less than 10 Oe" for −10 Oe is a rounding). Values at 380 K reach +18 Oe (2 nm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 11, Table 1 and text agree.

### E-03: Offsets ≤ 20 Oe attributed to the magnet's remanent field

**Check.** No calibration is shown (no paramagnetic or soft reference measured with the same field history, no Hall-probe reading) (P-5, P-26). The shifts at 250–380 K differ in sign and size between stacks (−4 to +18 Oe), which a single magnet offset under one protocol would not obviously produce; and for a symmetric loop a trapped-flux field tends to change the apparent coercivity rather than shift the loop. Neither point is decisive without the measurement history. The attribution is plausible but asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11; p. 9
- **Would settle it:** Loops of a paramagnetic or soft reference sample with the same field history.
- **Summary:** Offset attribution plausible but uncalibrated; offsets vary in sign between stacks.

### E-04: Loop shifts arise from top-Co/oxide exchange coupling

**Claim (verbatim).** "The loop shifts arise from exchange coupling between the metallic top Co and the antiferromagnetic surface oxide (Sec. 3.1.3)" (p. 9)

**Internal evidence.** The only antiferromagnet identified is the CoO-rich surface layer (B-05), and the 4 nm shift disappears between 175 and 250 K together with its coercivity enhancement, as exchange bias does near the blocking temperature. Against that: the shift is measured at one temperature, after zero-field cooling only, so its sign is set by an uncontrolled remanent state (as the paper notes); no field-cooled loops, training test or repeat are shown; the largest shift in the series, −55 Oe, is in the 2 nm stack, which the model says has only ≈ 0.15 nm of metallic top Co, and the paper leaves its origin open; and the shifts of 4 and 2 nm (+48, −55 Oe) are 2.5–3 times the ≤ 20 Oe offsets attributed to the magnet (E-03). A size estimate is plausible: if the top layer (2.2 nm, 1422 emu cm⁻³) carried the whole +48 Oe, the interfacial energy would be J = H·M·t ≈ 0.015 erg cm⁻², small compared with the ~2 erg cm⁻² Meiklejohn and Bean inferred for Co/CoO at 77 K [C-007], as expected nearer the blocking temperature.

**Literature.** Exchange anisotropy between Co and CoO, present only below the oxide's ordering temperature, is the classic case [C-007]; the review [59] was not reachable (C-009).

**Alternatives.** Instrumental field offset or history (only partly excluded); a minor-loop effect if 6 kOe did not saturate a hard fraction (the loops look saturated); exchange bias from another AFM or spin-glass-like phase at the Co/Ir or Si/Co interfaces (not excluded); in the 2 nm stack, CoO-embedded clusters (raised by the paper).

**Standard practice.** Exchange bias is normally demonstrated by loops after cooling in positive and negative fields, its reversal with the cooling-field sign, its temperature dependence to below the blocking temperature, and the training effect (P-26). The paper states that field-cooled loops are needed.

**Strongest reading.** At 175 K the 4 nm stack's loop is shifted by ≈ +48 Oe, and the shift is gone by 250 K, consistent with exchange bias from an antiferromagnet with a blocking temperature between 175 and 250 K; the native CoO is the plausible candidate. That the shifts in the series arise from the top-Co/oxide interface is not shown, and the largest shift (2 nm stack) is unexplained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a, 11; Table 1; pp. 9–10; C-007
- **Would settle it:** Loops after cooling in +6 kOe and −6 kOe through 291 K, at several temperatures below 175 K, for the 2 and 4 nm stacks and a capped 4 nm reference.
- **Summary:** One ZFC loop at one temperature shows a shift that vanishes by 250 K; attribution to the oxide is plausible, untested, and leaves the larger 2 nm shift unexplained.

### E-05: Oxide pins the metallic Co beneath it, giving HC > 1 kOe and ≈ 50 Oe shifts

**Claim (verbatim).** "Below about 250 K, the antiferromagnetic oxide pins the metallic Co beneath it strongly when 1–2 nm remain (4 nm stack), giving coercivity above 1 kOe and loop shifts of about 50 Oe." (Abstract)

**Internal evidence.** What is shown: at 175 K the 4 nm stack has HC = 1134 Oe, 2.5–5 times the other stacks, and a +48 Oe shift; at 250 K both are gone (Fig. 8, Fig. 11). The simultaneous loss of enhancement and shift is the signature the paper cites [59]. What does not fit the claim: the oxide touches only the top layer, which in the paper's model holds 2.2 of 5.5 nm, ≈ 40%, of the stack's magnetic Co. Yet in the 175 K loop (Fig. 6a) about 80% of the moment reverses at fields beyond 0.8 kOe, and only ≈ 20% at lower field (re-read at 600 dpi in Phase 7). So at least half of the bottom layer, 5 nm of Ir away from the oxide, also reverses at the enhanced field. Either the bottom layer has HC ≈ 1 kOe for a reason other than the oxide, or the two layers reverse together, which contradicts the separate-switching picture of D-10. In both cases the oxide's pinning of the top layer does not by itself account for the stack's HC > 1 kOe. Further: "below about 250 K" rests on a single temperature below 250 K; "1–2 nm remain" differs from Table 1 (2.2 nm) and the Conclusion ("only 2 nm"); the 2.2 nm itself depends on B-04 and B-06.

**Literature.** Coercivity enhancement and loop shift together are standard FM/AFM signatures (review [59], not reachable; C-007 for Co/CoO exchange anisotropy).

**Alternatives.** An independent hard phase in the bottom layer (Co–Si intermixing at the HF-etched interface, or an intermixed Co/Ir region); magnetostatic coupling strong enough to make the layers reverse together; sample-specific microstructure of the 4 nm stack, whose XRR thickness is 24% above nominal (A-05). None is excluded.

**Standard practice.** A capped 4 nm reference, field-cooled loops, and loops at several temperatures between 175 and 250 K would test the attribution and locate the blocking temperature (P-6, P-26, P-28).

**Strongest reading.** At 175 K the 4 nm stack shows HC ≈ 1.1 kOe and a +48 Oe shift, both gone by 250 K, consistent with coupling to an antiferromagnet blocked between 175 and 250 K, plausibly the native CoO. That the oxide pins only the thin metallic top layer, and that this gives the stack's HC above 1 kOe, is inconsistent with most of the moment reversing at the enhanced field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; Fig. 8; Fig. 11; Table 1; p. 8
- **Would settle it:** M–H loops at 175 K of a capped 4 nm stack and of single Si/Co(4 nm) and Ir/Co(4 nm)/oxide films, plus field-cooled loops of the trilayer.
- **Summary:** HC enhancement and shift at 175 K are shown; the loop shape shows most of the moment, not just the top layer, reversing at >1 kOe.

### E-06: Remanent Co magnetisation can set the bias direction after ZFC

**Check.** Cooling an FM/AFM pair through the AFM ordering temperature with the FM in a remanent state is in effect field cooling by the FM's own magnetisation; this is standard. The first cited source reports large exchange bias after zero-field cooling in bulk Ni–Mn–In alloys, by a different mechanism (interfaces formed during initial magnetisation) [C-005], so it supports the general possibility, not the Co/CoO case. The claim is hedged ("can").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Standard physics, hedged; the cited source is a different system and mechanism.

### E-07: Blocking temperature 175–250 K, below bulk TN, as expected for ≈ 2 nm CoO

**Check.** The shifts and HC enhancement present at 175 K and absent at 250 K bracket the blocking temperature in that interval (one point each side; no finer location is possible). Ambrose and Chien report that the Néel temperature of thin CoO layers in CoO/SiO₂ multilayers falls with thickness by finite-size scaling [C-003], which supports a reduced ordering temperature for a ≈ 2 nm oxide; the blocking temperature of exchange bias is in any case at or below TN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 11; C-003
- **Summary:** The 175–250 K bracket follows from the data; reduced TN of thin CoO is supported by the cited source's abstract.

### E-08: Pinning ∝ 1/t, therefore strongest at 4 nm

**Check.** The 1/t_FM scaling follows from treating the coupling as an interfacial energy, ΔHEB = J/(MS·t_FM); the two cited sources ([59], [76]) were reachable only as records (C-009, C-010). Qualitatively the data agree: the 4 nm stack has the largest positive shift and HC, the 6 and 10 nm stacks show none. Quantitatively they do not: with Table 1's thicknesses, 1/t predicts 25 Oe at 6 nm, and +7 Oe is observed (E-09), a difference comparable to the ≤ 20 Oe offsets. The 2.2 nm itself is model-dependent (C-09). And on 1/t alone the 2 nm stack, with the thinnest metallic top Co, should be pinned most; the paper explains its small moment fraction but leaves its −55 Oe open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 11; pp. 9–10; C-009; C-010
- **Would settle it:** Field-cooled shifts for a finer series of top-layer thicknesses.
- **Summary:** Qualitative ordering holds; the quantitative 1/t comparison does not (see E-09).

### E-09: 6 and 10 nm top layers 3.5 and 7 times thicker; expected shifts 14 and 7 Oe

**Claim (verbatim).** "The top layers of the 6 and 10 nm stacks are 3.5 and 7 times thicker than that of the 3 nm stack, so the same coupling would shift their loops by only about 14 and 7 Oe, within the field offset" (pp. 9–10)

**Internal evidence.** There is no 3 nm stack (Methods: tCo = 2, 4, 6, 10 nm). The ratios 3.5 and 7 are those of a 3 nm stack's top layer (3 − 1.85 = 1.15 nm): 4.2/1.15 = 3.65 and 8.2/1.15 = 7.1. The predicted 14 and 7 Oe are 48/3.5 and 48/7, scaling the 4 nm stack's shift by the wrong reference. With Table 1's own values the ratios are 4.2/2.2 = 1.9 and 8.2/2.2 = 3.7. They predict ≈ 25 Oe (6 nm) and ≈ 13 Oe (10 nm). The 25 Oe prediction is above the paper's own ≤ 20 Oe offset band, and the 6 nm stack shows +7 Oe (Fig. 11). The paper's numbers thus disagree with its own Table 1, and the corrected comparison no longer places the 6 nm prediction within the offset, so it does not show that 1/t dilution accounts for the near-absence of a shift in the 6 nm stack. The 4 nm shift used as the reference carries the same ≤ 20 Oe offset uncertainty, so the corrected 6 nm prediction is ≈ 15–35 Oe: the test is inconclusive rather than a clear failure, but it no longer supports the claim as written. Fig. 12's label for the 4 nm stack ("Oxide coupling as for 3nm") carries the same slip.

**Literature.** Not needed; the arithmetic uses only Table 1.

**Alternatives.** Different oxide or interface on the 6 nm stack (B-04), or a coupling not of 1/t form; either changes the explanation in F-03.

**Standard practice.** A quantitative scaling test with the measured thicknesses and their uncertainties (P-17, P-27).

**Strongest reading.** The 6 and 10 nm stacks show no measurable shift; 1/t scaling from the 4 nm stack predicts ≈ 25 and ≈ 13 Oe, so dilution alone is not shown to explain the 6 nm result.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 11; Sec. 2, p. 2; pp. 9–10; Fig. 12
- **Would settle it:** The comparison redone against the 4 nm stack's measured top-layer thickness, with uncertainties.
- **Summary:** Ratios use a nonexistent 3 nm stack; with Table 1 they are 1.9 and 3.7, predicting ≈25 Oe at 6 nm where +7 Oe is seen.

### E-10: 2 nm clusters carry only ≈ 10% of the moment

**Check.** 0.15/(0.15 + 1.25) = 11% reproduces the arithmetic, but the 0.15 nm top layer is itself not established (C-10): with tox between 0.8 and 1.3 nm the fraction runs from ≈ 26% to zero. The claim is hedged and the paper leaves the shift's origin open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-10
- **Basis:** paper: Table 1; p. 10
- **Would settle it:** XPS on the 2 nm stack.
- **Summary:** The 10% follows only from the unmeasured 0.15 nm top layer.

### E-11: Grain size plays at most a secondary role

**Check.** D changes by ≈ 30% across the series while HC at 175 K changes fivefold and non-monotonically, and the 6 nm stack's lateral grain size (4.7 nm) stays below L0 ≈ 5.8 nm; the inference that grain size is secondary is sound for the thickness trend. It does not establish what the primary cause is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A 30% change in D cannot drive a fivefold, non-monotonic HC.

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05, E-08, E-09
- Registry changes made in this phase: none
