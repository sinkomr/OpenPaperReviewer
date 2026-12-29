# Phase 3: Group A, Theory and model

### A-01: Non-periodic frequency and gain modulation predicted

**Claim (verbatim).** "We develop an analytical theory describing these systems, predicting a quasi-non-periodic amplifier frequency and gain modulation with applied flux" (Abstract; Sec. II A, Fig. 2)

**Internal evidence.** Eqs. 1b and 3 give each SNAIL its own flux Rk φext, so for R not equal to 1 the minimised potential cannot be Φ0-periodic. Fig. 2 shows this. The prediction is independent of the pump ansatz of Eq. 8 as far as positions of features go.

**Literature.** Standard circuit quantisation; SNAIL potential as in Ref. [30] [C-002].

**Alternatives.** None needed for a model statement.

**Standard practice.** The one-variable reduction and single-mode approximation are stated (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II A, Fig. 2; App. B
- **Summary:** Incommensurate flux areas give a non-Φ0-periodic potential.

### A-02: Theory predicts broadened gain bandwidth

**Claim (verbatim).** "and the broadening of gain bandwidths." (Abstract; Sec. II B, Fig. 3)

**Internal evidence.** Fig. 3 broadens the gain by coupling the amplifier to a series LC mode (inset). LM = 15 nH, CM = 58 fF, Cp = 8.9 pF and Zopt = 506.6 Ω are stated but not derived from β, Ic, L or the layout. The text assigns the inductance to the middle SNAIL but names no element that is the series capacitor CM; Fig. 1c shows the SNAILs joined galvanically, and the one series capacitor the paper describes is the interdigitated input capacitor (Sec. III, Fig. 1b). The inset puts the series LC between the two amplifying SNAILs, while Ref. [36], whose self-energies Eqs. 9 use, puts it between the 50 Ω source and a capacitively shunted amplifier. With numerator 1 in Eq. 9c the reviewer reproduces the no-LC width (34 MHz) and the double-peaked shape (LM near 18.7 nH: 22.3 dB peaks at ±48 MHz; at the stated 15 nH a flat 20 dB top, 123 MHz wide at 17 dB; calculation at zero pump detuning).

**Literature.** The construction (frequency-dependent self-energy from a series LC, flat at Zopt, double-peaked at 1.2 Zopt) is that of Ref. [36] [C-001], where the LC element is a separately designed transformer.

**Alternatives.** Not applicable to a calculation; the question is whether its circuit is the device (see D-01).

**Standard practice.** A demonstration would derive the auxiliary mode from the device circuit (P-18).

**Strongest reading.** A parametric amplifier coupled to a series LC mode of suitable impedance has a broader gain profile; the paper assumes that an unequal SNAIL array realises such a mode.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II B, Fig. 3; C-001
- **Would settle it:** A linear circuit (or EM) model of the actual chain, with node and series capacitances from the layout, showing an auxiliary mode near 5.4 GHz with the assumed impedance.
- **Summary:** Broadening follows from an assumed auxiliary LC mode, not from the array model.

### A-03: Effective pump amplitude ansatz

**Claim (verbatim).** "where αp,eff is the effective intracavity pump amplitude that takes into account the inhomogeneous rf pumping across the array" (Sec. II B, Eq. 8)

**Internal evidence.** Eq. 8 sets αp,eff = αp Larray/LJ. No derivation is given. The text motivates it by unequal pumping of unequal elements, but Larray/LJ differs from 1 also for identical arrays, and it is one scalar for the whole array, so it does not describe element-to-element differences. Fig. A1b shows Larray/LJ spanning about 5 to 27, so |Larray/LJ|² varies by roughly 30 over flux and strongly shapes the theory curves of Figs. 2b and 5b,d.

**Literature.** Ref. [30] writes the effective coupling as 2 g3 αp, with the array entering through g3 [C-002].

**Alternatives.** The participation of each element already enters c3/c2 through the minimised potential (Eq. A13), so the extra factor may count it twice.

**Standard practice.** A derivation from the multi-element Hamiltonian would normally be given (P-2).

**Strongest reading.** Eq. 8 is a heuristic weighting whose flux dependence roughly tracks where gain is observed.

**Defence.** The non-periodicity follows from Eqs. 1b and 3, the resonance fit (Fig. 4) does not use Eq. 8, and Figs. 5a,c mark the gain regions against 0.5/R, so the conclusions on flux dependence do not rest on the ansatz. It affects the heights of the theory curves, which are in arbitrary units.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 8, p. 5
- **Would settle it:** Derive the three-wave coefficient of the reduced one-mode potential with the pump drive, and compare Figs. 5b,d with and without the Larray/LJ factor.
- **Summary:** The factor Larray/LJ is stated without derivation and also changes identical arrays.

### A-04: Self-energy expressions of Eqs. 9b and 9c

**Claim (verbatim).** "The self-energies Σs,i have the following explicit frequency dependencies [36]" (Sec. II B, Eqs. 9a–9c)

**Internal evidence.** For a series LC with resistance R0, Y = 1/(R0 + 2iωLM), so Re Y = R0/(4ω²LM² + R0²) and κ = Re Y/Cp has numerator R0, not 4R0. Eq. 9b is consistent with this. With Eq. 9c as printed the no-LC curve has κ/2π = 4/(2π × 50 Ω × 8.9 pF) = 1.43 GHz and is 137 MHz wide at 17 dB; with numerator 1, κ/2π = 358 MHz and the width is 34 MHz, matching the green curve (text: about 32 MHz).

**Literature.** Ref. [36], Eq. 9b, gives κ = R/(α²Cp) × 1/(ω² + R²/α²) with α = 2LM, which is R/(Cp(4ω²LM² + R²)) [C-001].

**Alternatives.** A different definition of R0 or Cp could absorb the factor, but the text gives R0 = 50 Ω and Cp = 8.9 pF.

**Standard practice.** Recomputation (P-4, P-18).

**Strongest reading.** The figures appear to have been computed with the correct expression; the printed Eq. 9c is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 9c and Fig. 3a; C-001
- **Would settle it:** Correct Eq. 9c, or publish the code for Fig. 3.
- **Summary:** Eq. 9c carries an extra factor 4 relative to Ref. [36] and to the plotted curves.

### A-05: Predicted flat-top bandwidth

**Claim (verbatim).** "a flat-top gain profile (orange curve in Fig. 3(a)) having a bandwidth between 145 and 160 MHz, i.e., about 5 times larger at 17 dB gain than that of a JPA with no LC resonator" (Sec. II B, p. 6)

**Internal evidence.** Read from a 600 dpi rendering of Fig. 3a: at 17 dB orange about 140 ± 5 MHz, blue about 170 MHz, green about 37 MHz. The plotted ratio of orange to green is about 4, not 5; the range 145–160 MHz lies between the orange and blue curves. The reviewer's recalculation at zero pump detuning gives 123 and 34 MHz.

**Literature.** No outside source needed.

**Alternatives.** Reading error of a few MHz; a 17.0 dB versus 3 dB threshold.

**Standard practice.** P-4.

**Strongest reading.** The model's flat-top profile is about 4 times wider than its no-LC profile.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** State the computed widths of each curve.
- **Summary:** The flat-top curve reads about 140 MHz at 17 dB, below the quoted range, about 4 times the no-LC width.

### A-06: Screening parameter negligible

**Claim (verbatim).** "the JJE’s screening (or hysteresis) parameter βS = 2πLS αIc /Φ0 ≪ 1" (Sec. II, p. 2)

**Internal evidence.** With β = 2πLIc/Φ0, βS = αβ LS/L. L is not reported. For device (3,1,1), αβ = 0.84, and βS < 0.3 (the appendix's own limit) needs L > 190 pH. This is likely for a λ/2 microstrip but not shown.

**Literature.** No outside source needed.

**Alternatives.** None.

**Standard practice.** P-14.

**Strongest reading.** Plausible for a nH-scale resonator inductance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6
- **Would settle it:** Report L, CJPA and Ic for both devices.
- **Summary:** L and Ic are not reported, so βS cannot be computed.

### A-07: Periodicity of the two designs

**Check.** Recomputed: the least common multiples of the denominators are 25 and 100. The paper states the assumption of exact values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B
- **Summary:** 1.32 = 33/25, 1.40 = 7/5, 1.43 = 143/100, 1.60 = 8/5.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
