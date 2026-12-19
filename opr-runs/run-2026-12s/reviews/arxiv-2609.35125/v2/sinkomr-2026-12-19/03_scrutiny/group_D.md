# Group D: Capacitance extraction and network model

### D-01: Capacitance decrease of about 6 fF in the gap

**Claim (verbatim).** "a device capacitance decrease of ∆C ≈ 6 fF in the gapped region" (Sec. V, p. 5; Abstract; Conclusion)

**Internal evidence.** Fig. 4b, D = +8.5e8 V/m: the metallic plateau and the gap bottom differ by 6.2-6.6 fF (6.4 ± 0.3 fF, read from the 400-dpi crop; the two ways of fixing the axis scale are given in 00_extraction). The geometric expectation is CT0 - Cpen = 10.81 - 4.84 = 5.97 fF (recomputed: Cpen = (1/10.81 + 1/434 + 1/8.93)^-1 = 4.84 fF). The inversion Eqs. S12-S13 is exact for the lumped circuit: a round trip from S11 to (RΣ, CΣ) returns the input values (scratch calculation). ΔC is a difference, so the choice of Cp (D-05) does not enter. What is not stated: the calibration of S11 to the resonator plane (P-23), the tolerance of Cc, and any uncertainty. In my sensitivity calculation, a Cc 10% too small or too large changes the inferred ΔC by -17% or +19%; a 5° phase offset in S11 by about ±7%; a 10% gain error by ±11% (Phase 7 recomputation with L = 61 nH, Cc = 0.5 pF, CΣ = 392.5 and 386.5 fF, RΣ = 4.1 and 3.8 kΩ, which gives |S11| = 0.045 and 0.072 and phases of +33° and -28° at 685.7 MHz, close to the baselines of Fig. 3c-f; calculation, scratch script). The agreement of 6.4 ± 0.3 fF with 5.97 fF is therefore good to within these unquoted systematics of roughly 10-20%.

Cross-check with the sweeps. Fig. 2b,c gives δf0 = 1.0 ± 0.3 MHz at a set-point with negative D (|D| ≈ 6.2e8 V/m by the lever arms, drawn at -7e8 in Fig. 3a). Fig. 4a at that D shows ΔC ≈ 3.5 ± 0.5 fF (00_extraction). For the same circuit, 6 fF corresponds to 2.33 MHz, so 3.5 fF predicts 1.4 ± 0.2 MHz, within about 1.3σ of the measured 1.0 ± 0.3 MHz. The extraction is therefore consistent with the sweep once like set-points are compared (the paper compares 6 fF at +8.5e8 V/m with the sweep at negative D; see D-02, D-03).

**Literature.** The size of the effect agrees with the geometric prediction of the same network (C-001) and with the screening-to-penetration picture used in C-002.

**Alternatives.** An RC cutoff gives the same asymptote as a gap (Cpen, see B-09), so ΔC measures "gap or poorly connected", not the gap alone; this limits the interpretation (D-06, D-07) but not the number.

**Standard practice.** The S11 reference plane, the tolerance of Cc and an uncertainty on ΔC would normally accompany a quantitative capacitance (P-3, P-5, P-23).

**Strongest reading.** At D = +8.5e8 V/m the readout gives a capacitance decrease of about 6 fF (6.4 ± 0.3 fF statistical reading, with an unquoted systematic of order 10-20%), equal within that to the geometric value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, SM Eqs. S12-S13; C-001
- **Summary:** About 6 fF is what Fig. 4b shows and the sweep is consistent with it at like D; no systematic uncertainty is given.

### D-02: 2.3 MHz is almost twice the observed shift

**Check.** Eq. 2 with L = 61 nH, Cc = 0.5 pF and Cc + CΣ ≈ 0.89 pF gives δf0/f0 = ΔC/(2 (Cc + CΣ)) = 6/(2 × 890) = 0.34%, that is 2.3 MHz at 686 MHz (recomputed 2.33 MHz). The ratio to the observed 1.0 ± 0.3 MHz is 2.3 (1.8-3.3), "almost twice" is an understatement. The comparison is between ΔC at D = +8.5e8 V/m and a sweep at negative D, where Fig. 4a shows about 3.5 fF (D-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The sweeps at the same set-point as the map, or the 2.3 MHz estimate from ΔC at the Fig. 2 set-point.
- **Summary:** The arithmetic is right, but it compares unlike set-points, which is the likely source of the factor of two.

### D-03: Loss explains why Eq. 2 over-predicts the shift

**Claim (verbatim).** "We attribute this difference to the relatively lossy resonant circuit in our setup, which exhibits a resonance frequency sensitive to ohmic losses in the circuit hindering the applicability of Eq. 2" (Sec. V, p. 5)

**Internal evidence.** The paper's own simulation, SM Fig. S7, shows at the experimental RΣ ≈ 4 kΩ (white line) the |S11| minimum, the Im S11 = 0 line and Eq. 2 within the width of the lines of each other near 686 MHz; they separate only below about 2 kΩ. I recomputed with Eq. 1, L = 61 nH, Cc = 0.5 pF: the |S11| minimum moves by 2.33 MHz for ΔC = 6 fF at RΣ = 4.1 kΩ, and by 2.45 MHz if RΣ also goes from 4.1 to 3.8 kΩ as in Fig. S6b (calculation, scratch script; Phase 7 recomputation: the Im Z = 0 definition gives 2.31 MHz and 2.73 MHz, the steepest phase edge 2.34 and 2.44 MHz, so every definition is at or above 2.3 MHz). So at this loss the exact circuit and Eq. 2 agree, and the loss change in the gap increases the shift slightly (+0.1 MHz) instead of reducing it. The 1 MHz would correspond to ΔC ≈ 2.4 ± 0.7 fF in the same circuit.

**Literature.** C-007 uses the same circuit and the same low-loss formula; none of the cited work implies that Q ≈ 8-15 invalidates it.

**Alternatives.** The factor of two is explained by the different set-point (D-01): ΔC ≈ 3.5 fF at negative D in Fig. 4a gives 1.4 ± 0.2 MHz. This is available from the paper's own Fig. 4a.

**Standard practice.** An explanation of a discrepancy would be shown with the simulation at the experimental parameters.

**Strongest reading.** The discrepancy is real but is not due to loss at these parameters; the comparison across D is a sufficient explanation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S7 (white line), Eq. 1 with the stated parameters; Fig. 4a
- **Would settle it:** The sweep and the map at the same (n, D) point.
- **Summary:** The paper's own Fig. S7 and Eq. 1 show negligible loss effect at 4 kΩ; the factor of two comes from comparing different D.

### D-04: Extraction of RΣ and CΣ by the analytical inversion

**Check.** The method is correct for the lumped model (round trip exact). Its inputs are "known" L = 61 nH from a 4 K fit and the nominal Cc = 0.5 pF, with S11 taken at fRO. There is no description of how S11 was calibrated (cable delay, attenuation, cryogenic amplifier gain): Fig. 3c,d gives |S11| ≈ 0.05 on resonance, a near-matched point where small errors in S11 have large effects, and the phase baseline differs between figures (+30° in Fig. 3e,f; about -70° in Fig. 3h; -65° to -115° in Fig. 3j), which suggests the phase reference changed. The sensitivity numbers are those of D-01. ΔC is insensitive to L (±1 nH: no change) and Cp.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The S11 calibration procedure, the tolerance of Cc, and an uncertainty budget for ΔC.
- **Summary:** The inversion is exact for the model, but the calibration and the tolerances that set the absolute capacitance are not given.

### D-05: Agreement of the data with Eq. 4 after choosing Cp

**Check.** The SM states that Cp = 381.7 fF is chosen so that the in-gap value equals Cpen, so the level in the gap agrees by construction. What is independent is the difference: 6.4 ± 0.3 fF against 5.97 fF (D-01), and the metallic plateau, which is read about 0.5 ± 0.2 fF above CT0 = 10.81 fF (the maximum the model allows; in Eq. 4 Cscr < CT0). The transition between the plateaus in the data spans about 2e15 m^-2 while Eq. 4 steps at |n| ≈ 1.1e15 m^-2; the paper itself states that its calculation does not include the impurities that smooth the transition (Sec. V, p. 5), so this is a stated limitation. At negative D the data do not reach Cpen (about 7 fF at -6.5e8 V/m, Fig. 4a); Eq. 4 is shown only at +8.5e8 V/m, and the paper does not discuss the shallower lobe at negative D, where the gap may simply be smaller. The caption's "good agreement" holds for the +D plateau difference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Fixing Cp from an independent measurement or from the zero-gap state, and an explanation of the -D lobe.
- **Summary:** The in-gap level agrees by the choice of Cp; the plateau difference agrees to about 10%; the transition and the -D lobe do not.

### D-06: A comprehensive network model explains the origin

**Claim (verbatim).** "utilize a comprehensive capacitance network model to explain its origin" (Abstract; Sec. V; Conclusion)

**Internal evidence.** The model is the Young-Levitov network (SM S15-S35) with compressibility ν̂ from S22-S31. In the gap Cα = Cβ = 0 and the network reduces to Cpen; in the metallic limit Cα ≫ CT0 and it reduces to Cscr ≈ CT0 (Fig. 4d,e). Both plateaus depend only on the geometric capacitances CT0, CB0, CBLG0 = 434 fF, so the plateau difference 5.97 fF tests the screening-penetration picture and the lever arms, not the compressibility. The compressibility enters the transition, where Eq. 4 (a step) does not match the data (width ≈ 2e15 m^-2); the paper itself states that the impurity broadening is not in the calculation (p. 5), so this alone is a stated limitation. The parameters ν0 and Λ are not given (Q-14). The data at negative D reach only 7 fF (D-05), a lobe the paper does not discuss and does not compare with the model. The conclusion says the 6 fF agrees "with our theoretical calculations considering the electron compressibility", which is stronger than what the plateau comparison tests.

**Literature.** C-001 derives the network and notes that capacitance depends on νij and that disorder matters. C-002 uses the same screening/penetration picture for BLG with a gate-coupled cavity ("the penetration field capacitance between the top gate and bottom gate, where grounded BLG screens the electric field due to its finite DOS"), so the picture is established, and not new to this paper.

**Alternatives.** An RC-limited response gives the same Cpen asymptote (B-09); a geometric picture with different Aflake would give different values (A-04).

**Standard practice.** Test compressibility-dependent features such as the transition width and electron-hole asymmetry (P-26).

**Strongest reading.** A geometric screening/penetration capacitance network built from the quantum Hall gate capacitances reproduces the 6 fF gap-to-metal difference at +D to about 10%; the compressibility part of the model is not tested, and the same difference would follow if the metallic state were cut off by lateral resistance (B-09) rather than gapped. The authors' best reply is that "its origin" in the abstract means the origin of ΔC, which is screening against penetration (Fig. 1d,f, 4d,e); the review accepts that for the size of ΔC and withholds it for the attribution to a gap and for "comprehensive".

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4b, 4d,e, SM Figs. S9, Eqs. S22-S31; C-001; C-002
- **Would settle it:** The measured and calculated transition width with disorder included, and the electron-hole asymmetry, at several D of both signs.
- **Summary:** The plateau difference follows from geometry and holds to about 10%; the compressibility and the -D lobe are untested, and the transition width is a stated limitation.

### D-07: The field penetrates in the insulator and is screened in the metal

**Check.** The difference of 6.4 ± 0.3 fF between the two states equals CT0 - Cpen within about 10% (D-01), which supports penetration through the gapped BLG and screening by the metallic layers at +D. The in-gap absolute level cannot be used as evidence (Cp is chosen to match). An RC cutoff gives the same asymptote, so the data cannot separate a gap from a resistive state (B-09); "confirm" is strong for that reason.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plateau difference matches the screening-penetration picture; an RC cutoff would give the same limit.

### D-08: The gap capacitance is dominated by the interlayer geometric capacitance

**Check.** CBLG0 = ε0 A/0.3 nm = 8.854e-12 × 14.7e-12/0.3e-9 = 434 fF (recomputed). Cpen = 4.84 fF is then set by CT0 and CB0, as 1/434 = 0.0023 is 1% of the sum 0.2068 fF^-1; the interlayer term barely contributes. "Dominated" in the sense of "the interlayer path is a good conductor of the displacement current" is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** CBLG0 = 434 fF is much larger than the gate capacitances, so the field penetrates and Cpen ≈ 4.84 fF follows.

### D-09: RΣ ≈ 4 kΩ with a few-percent change

**Check.** SM p. 15 gives 4.1 kΩ (metallic) and 3.8 kΩ (insulating): a 7% change. Fig. S6b's colour scale runs 3.8-4.0 kΩ, so the stated 4.1 kΩ is slightly above the top of the scale. "A few percent" is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 4.1 to 3.8 kΩ is a change of about 7%.

### D-10: Gate-dependent RF loss mechanism

**Check.** A lower parallel resistance RΣ means more loss. The SM says "the extracted resonator loss is also reduced in the gap" while giving 4.1 kΩ in the metal and 3.8 kΩ in the insulator, so the loss rises by 1/3.8 - 1/4.1 = 19 µS (8%). With a series resistance R4P = 2.7 kΩ and CT0 = 10.81 fF, the device conductance at 686 MHz is (ωC)²R/(1 + (ωRC)²) ≈ 5.8 µS (calculation), so the metallic device can account for at most 5.8 µS, and its loss must fall when it becomes insulating. The observed change has the opposite sign and is three times larger. C-005 ([S5]) is an on-chip resonator study in which "the dip depth and linewidth track gate-dependent dissipation in RG", a channel loss, so it does not by itself explain this. The effect on the extracted ΔC is small (the loss change shifts the resonance by about 0.1 MHz, D-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** An analysis of the loss against a frequency-dependent device model, and a clarification of "reduced".
- **Summary:** The 8% change is shown, but it has the opposite sign to a simple device-resistance loss and the cited mechanism does not specify it.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-08 (D-06, D-07), D-03 (D-02)
- Registry changes made in this phase: none
