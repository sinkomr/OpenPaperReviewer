# Phase 3: Group D, Scaling analysis

### D-01: Linear dependence on σ²

**Check.** Fig. 3e,f show near-straight lines against the plotted σxx² at all six fields. What the variable is, and whether the lines pass near the origin, are judged in D-02 and D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f
- **Summary:** All six field series are close to straight lines in the plotted variable.

### D-02: Scaling variable and field conversion

**Claim (verbatim).** "We then convert jixx to the second-order electric field through the linear conductivity" (III A)

**Internal evidence.** The conductivity is σxx = ρxx/(ρxx² + ρxy²) ≤ 1/(2|ρxy|). At 2.25 T, ρxy ≈ h/(2.83e²) = 9.1 kΩ (Fig. 1b), so σxx ≤ 55 µS. Figs. 3c and S12 show 570 µS; at 1.11 T 1.27 mS against a bound of about 110 µS. The plotted quantity matches I/Vx (Fig. 3a with Fig. 1e), so it behaves as 1/ρxx-like, which at ω_cτ = µB ≈ 155 is not the conductivity. E = j/σxx also drops the Hall components of ρ.

**Literature.** The scaling law of ref. [62] is written with the zero-field residual and finite-temperature longitudinal resistivity under time-reversal symmetry [C-002], not for quantizing fields.

**Alternatives.** σxx may be defined as I/Vx; then it is not σ, and at finite B it moves opposite to the true conductivity.

**Standard practice.** Full tensor inversion (the paper's own Eq. S43) (P-17). (P-10, P-17)

**Strongest reading.** The second-harmonic coefficient correlates with I/Vx as temperature changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 3c, S12; C-002
- **Would settle it:** Redo Fig. 3 with the inverted conductivity tensor and state the definition used.
- **Summary:** At finite B the plotted σxx exceeds the largest value the Hall resistivity allows.

### D-03: Negligible b and c

**Claim (verbatim).** "As bixx and cixx in Eq. (2) are nearly zero, Figs. 3(g–h) essentially display the magnetic-field dependence of aixx" (III B)

**Internal evidence.** From end points of Fig. 3e (σ² in mS², y in 1e4 µm/V): intercepts -2.0, +4.3, -4.2, +2.9, -1.6, +1.3 for 1.11 to 2.75 T, against largest plotted magnitudes 2.0, 3.0, 4.0, 4.5, 3.1, 5.5. Zero crossings are at σ² ≈ 0.81, 0.58, 0.43, 0.25, 0.11, 0.06. Fig. 3f gives the same crossings. An intercept as large as the data means c (or b) is not nearly zero.

**Literature.** In the scaling law of [C-002] the constant term collects intrinsic and side-jump parts, so a large constant would point away from pure skew scattering.

**Alternatives.** The offset is what one expects if the variable tracks thermal damping of SdH oscillations, both sides going to their high-temperature values together.

**Standard practice.** Report fitted a, b, c with uncertainties (P-17). (P-12, P-17)

**Strongest reading.** The coefficient varies linearly with σxx² about a non-zero high-temperature reference.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f
- **Would settle it:** A three-parameter fit with uncertainties.
- **Summary:** Every line extrapolates to zero signal at finite σ², so the constant term is large.

### D-04: Mechanism from scaling

**Claim (verbatim).** "Scaling analysis identifies long-range small-angle scattering from remote charged disorder as the dominant finite-field mechanism." (Abstract; III A; IV)

**Internal evidence.** D-02 and D-03 remove the scaling argument. Temperature at fixed B damps the SdH oscillations, so both axes of Fig. 3e change for that reason, not only through a scattering time. A-02 and A-03 concern momentum relaxation, not the origin of the 2ω signal.

**Literature.** Iwakiri et al. (ref. [46]) attribute quadratic voltages in a gated 2DEG to capacitive modulation of density by the channel potential, vanishing on plateaus and absent without a gate [C-001]. Gate-voltage oscillation can produce large 2ω signals [C-007].

**Alternatives.** Self-gating under the top gate. C ≈ 1.1 mF/m² (50 nm Al2O3, 34 nm Si0.2Ge0.8, cap) gives d ln p/dV ≈ 4.3 per volt. At 2.25 T, 70 nA, a channel potential of about 0.36 mV (bar end grounded, assumed) gives δp/p ≈ 1.5e-3: longitudinal V2ω ≈ 0.9 µV for d lnρxx/d ln p ≈ 10, transverse ≈ 0.5 µV per unit of d lnρxy/d ln p on a Hall voltage of 0.64 mV. At B = 0, 1 µA (no series resistance): about 0.3 µV against about 2.2 µV observed. These are order-of-magnitude values: comparable with the longitudinal finite-field signals (1.5-4 µV in Fig. 1e), several times below the zero-field signal, and more than ten times below the Fig. 1f transverse signals (9 µV at 2.25 T) unless the logarithmic slope of ρxy is large; on the Fig. 1c,d scale the gap is smaller (B-05). This mechanism also gives I² scaling, frequency independence, the lock-in Y channel, sign reversal with rewiring and a quarter-period shift, and allows an even longitudinal and odd transverse signal.

**The paper's best reply.** Fig. S6b shows the same longitudinal signal on the two sides of the bar, whereas the model of [C-001] predicts that the sides differ by about (C/ep)(d ln ρxy/d ln p)·Vxx·V_H, roughly 0.2-0.3 µV per unit slope at 2.25 T and 70 nA (before the lock-in convention). This limits a Hall-potential gating term but does not test gating by the mean channel potential; the drive for S6 is not stated.

**Standard practice.** Balanced drive or a moved ground, gate at measured ac ground, ungated or different-capacitance device (P-15). (P-6, P-8, P-15, P-17)

**Strongest reading.** Longitudinal momentum relaxation is small-angle dominated (if τq is right); the origin of the second-order signal is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1, 3, S2, S4, S14; C-001; C-002
- **Would settle it:** Repeat with balanced (±V/2) drive and compare the ground-position dependence with C·dρ/dn·I².
- **Summary:** The scaling uses a wrong variable and ignores large intercepts, and capacitive self-gating is not excluded.

### D-05: Linear growth with B from Zeeman splitting

**Claim (verbatim).** "therefore grows linearly with the Zeeman splitting energy, which explains the observed linear increase of the nonlinear response with B." (III B; IV; Fig. 3g,h)

**Internal evidence.** Linear fits to read points give |slope| ∝ (B - 0.80 T) in Fig. 3g and (B - 0.95 T) in 3h; a Zeeman term proportional to B predicts a line through the origin unless a threshold is derived. The slopes are against the variable of D-02, at six fields chosen at oscillation extrema.

**Literature.** Not checked further.

**Alternatives.** Growth of the SdH amplitude and of dρ/dn with B.

**Standard practice.** A calculated B dependence (P-19). (P-8)

**Strongest reading.** The extracted slope magnitudes increase roughly linearly from 1.1 to 2.75 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g,h
- **Would settle it:** Model |a(B)| with stated g_z, compared with more fields.
- **Summary:** The slopes extrapolate to zero near 0.8-0.95 T, not at zero field, and no calculation derives the law.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
