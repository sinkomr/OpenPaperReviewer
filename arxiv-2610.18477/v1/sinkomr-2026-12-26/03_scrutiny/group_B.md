# Group B: Idle point, ZZ and exchange

Plot values were read from Fig. 2 rendered at 900 dpi. Flux readings are good to about ±0.002 Φ/Φ0 in the insets and ±0.005 in the main panels.

### B-01: Near-zero residual ZZ

**Claim (verbatim).** "Conditional Ramsey and swap measurements identify an idle region with near-zero residual ZZ interaction strength" (Abstract)

**Internal evidence.** The Fig. 2(f) inset shows ζ/2π crossing zero at Φ/Φ0 = 0.464 ± 0.001. Sec. III B names this zero crossing, "near" 0.46, as the point used for idling. Below it, from 0.455 to 0.462, the data sit at about -0.8 ± 0.2 MHz, and above it ζ rises by about 1 MHz or more per 0.001 Φ0. The residual ζ at the bias set for the gates, and its uncertainty, are not given.

**Literature.** A sign change of ZZ with coupler tuning is established behaviour of tunable couplers [C-007].

**Alternatives.** A phase offset unrelated to ZZ in the I/Xπ comparison would move the zero; no control for it is shown (B-05). Simultaneous and individual X-gate results agree (C-02), which gives no sign of a large residual ZZ.

**Standard practice.** Report ζ at the chosen idle bias with an uncertainty (P-19).

**Strongest reading.** As written: the Ramsey data locate a ZZ zero and the paper idles there. The value actually reached at the operating bias is a missing number (noted, not a lower verdict).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A ZZ zero crossing is measured; the residual reached at the operating bias is not reported.

### B-02: Suppressed transverse exchange at the same bias

**Claim (verbatim).** "identify an idle region with near-zero residual ZZ interaction strength and suppressed transverse exchange" (Abstract; this block judges the exchange part)

**Internal evidence.** Fig. 2(i) puts the exchange zero at Φ/Φ0 ≈ 0.43, where Fig. 2(h) also shows the swap period diverging. In the inset |g_eff|/2π is about 9.5 ± 1.5 MHz at 0.460 and 16 MHz at 0.4626, the last data point; the model curve reaches about 19 MHz at the ZZ zero, 0.464. Sec. III B idles at that zero crossing, "near" 0.46; Sec. IV B says of 0.46 that "exchange is suppressed and ζZZ ≃ 0". Both exceed the value at Φ = 0 (3.8 MHz). At the low end of what rounds to 0.46 (0.455), g_eff is about 4.6 MHz, still above the Φ = 0 value, and ζ is about -0.8 MHz. At the exchange zero, 0.43, ζ/2π is about +1.3 MHz. No bias in the figures has both near zero.

**Literature.** That the exchange-off and ZZ-off conditions differ in general is stated in the paper (Sec. II) and follows from Eq. (4) of [C-004].

**Alternatives.** A flux offset of about 0.03 Φ0 between the swap and Ramsey calibrations would reconcile the two. It is unlikely: both panels place the coupler-qubit resonance near 0.47 (g_eff peak in 2(i), steep ZZ rise in 2(f)). The authors could say that 9-19 MHz is small beside the 96 MHz qubit detuning and below the gate region, and that single-qubit RB is unaffected (C-02). The qubits' weak mixing then comes from their detuning; the coupler has not suppressed the exchange.

**Standard practice.** Quote g_eff at the operating bias (P-19, P-12).

**Strongest reading.** Exchange can be switched nearly off, at a different bias (about 0.43) from the ZZ zero (about 0.464).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f,h,i), Secs. III B, IV B
- **Would settle it:** g_eff and ζ measured at the idle flux used for Fig. 3, in the same cooldown and flux calibration.
- **Summary:** Fig. 2(i) shows 9 MHz or more exchange near the quoted idle bias; the zero is near 0.43.

### B-03: ZZ changes sign

**Check.** Fig. 2(f) data and inset show positive values (up to about 10 MHz) and negative values (about -1 MHz), with crossings near 0.45 and 0.464.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted data cross zero.

### B-04: Tuning range from -5.2 MHz

**Claim (verbatim).** "The broad scan shows that ζZZ /2π can be varied from approximately −5.2 MHz to 10.5 MHz" (Sec. III B; Sec. VI)

**Internal evidence.** The upper end agrees with Fig. 2(f) (about 10 MHz at 0.47). The most negative data point in the panel and inset is about -1 MHz; the red model curve reaches only about -0.5 MHz. No plotted value approaches -5.2 MHz on an axis that runs to -10 MHz. Data between about 0.47 and 0.48, if any, are not shown.

**Alternatives.** The value may come from a scan beyond the plotted range or from an earlier data set.

**Standard practice.** P-12.

**Strongest reading.** The shown range is about -1 to +10 MHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(f)
- **Would settle it:** The data containing the -5.2 MHz point, or a corrected range.
- **Summary:** The figure shows a minimum of about -1 MHz, not -5.2 MHz.

### B-05: Conditional Ramsey extraction

**Claim (verbatim).** "Fitting each fringe to a sinusoidal response gives the conditional phase difference" (Sec. III B)

**Internal evidence.** The maps in Fig. 2(e) show the expected shift between I and Xπ (about a quarter period at low flux in this review's fit). Two gaps: the axis is labelled φ/2π but the fringes repeat every 2.0 ± 0.1 units, where a phase in cycles must repeat every 1; and τ_eff in Eq. (6), which converts phase to ζ, is not given. A quarter cycle and ζ = 6.5 MHz would mean τ_eff ≈ 40 ns.

**Alternatives.** An offset from the spectator pulse (drive crosstalk, Stark shift) would add to Δφ; no zero-interaction reference is shown.

**Standard practice.** State τ_eff, the unwrapping and the reference (P-2, P-14).

**Strongest reading.** The method is standard; ζ cannot be recomputed from what is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(e), Eq. (6)
- **Would settle it:** τ_eff, a corrected axis label and one raw fringe pair with fits.
- **Summary:** τ_eff is missing and the fringe-phase axis is mislabelled by a factor of two.

### B-06: Cancellation mechanism

**Claim (verbatim).** "This point is used as the low-crosstalk idle region, where the direct and coupler-mediated contributions to the conditional frequency shift cancel." (Sec. III B)

**Internal evidence.** The decomposition in Fig. 2(f) plots ζ^(2) ≈ 13 MHz (flat), ζ^(3) ≈ -8.5 and ζ^(4) ≈ +1.4 MHz at Φ = 0. Eq. (C18) with Table I (g12 = 7.5 MHz; d1 = 352 MHz, d2 = 158 MHz) gives ζ^(2) = 2 × 7.5² × (1/352 + 1/158) MHz = 1.03 MHz; 13 MHz would need g12 ≈ 27 MHz or d2 ≈ 9 MHz. Numerical diagonalisation of the three-mode model with Table I values gives ζ(Φ=0) of 0.1-0.7 MHz (according to how g_ic scales with flux and whether counter-rotating terms are kept), against about 6.5 MHz measured. Eqs. (C19) and (C20) likewise give about a tenth of the plotted third and fourth orders. The plotted model curve matches the data but cannot follow from the stated parameters.

**Literature.** The second-order term is the standard one [C-004].

**Alternatives.** The qubits may have been at other frequencies, near the |11⟩-|02⟩ or |11⟩-|20⟩ resonance, during this scan (f1 near 5.18 GHz raises the model ζ to several MHz). The paper states no such setting. Near the zero crossing the coupler is close to the qubits (the model's |101⟩ overlap falls to about 0.5), so the perturbative series is not valid there. App. C 3 says that numerical diagonalisation is needed near resonance; that does not account for the mismatch at Φ = 0, far from resonance.

**Standard practice.** P-13, P-19.

**Strongest reading.** ζ changes sign as the coupler is tuned. The split into contributions shown does not establish why.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (C18), Table I, Fig. 2(f); C-004
- **Would settle it:** The parameters (above all the qubit frequencies) used for the Fig. 2(f) curves and data.
- **Summary:** Plotted second-order ZZ is about 13 times the value the stated parameters give.

### B-07: Anharmonicity reconciles the two conditions

**Claim (verbatim).** "The C-shunt anharmonicity provides an additional parameter for reconciling these conditions while retaining a gate bias with stronger interactions." (Sec. III B)

**Internal evidence.** At the device's idle bias the two conditions are not reconciled (B-02), and the modelled anharmonicity there is negative (A-03). Fig. 1(d,f) do not vary the anharmonicity. App. C 3 argues that positive α_c changes the double-excitation balance through d_c, so that both conditions can be optimised together; this is the general algebra, not evaluated with this device's α_c at its idle bias.

**Literature.** The idea follows a proposal that needs positive anharmonicity at idle, obtained with the coupler below the qubits [C-005].

**Alternatives.** ZZ cancellation here can arise as in transmon couplers, with negative anharmonicity [C-007].

**Standard practice.** P-18: compare against the same circuit with a different anharmonicity.

**Strongest reading.** In principle the anharmonicity is a design parameter; that it does so in this device is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-03, B-02
- **Basis:** paper: Fig. 2(f,i), Eq. (D1); C-005
- **Would settle it:** Measured or computed ζ and g_eff against flux for this device, showing that positive α_c makes the two zeros approach.
- **Summary:** Neither the reconciliation nor a positive anharmonicity at idle is shown.

### B-08: Design maps

**Claim (verbatim).** "At the higher coupler frequency ωc /2π = 6.5 GHz, a region of small |ζZZ | appears near exchange cancellation, with a numerical minimum of |ζZZ |/2π ≃ 56 kHz" (Sec. III B)

**Internal evidence.** Fig. 1(d) shows the minimum-ζ trajectory, labelled "~10^-1 MHz", close to the dark exchange-cancellation band. The maps are said to use parameters representative of the device, but their g12 range is 10-20 MHz while the device value is 7.5 MHz, and the coupler anharmonicity used is not stated. ζ values are not shown for panel (d).

**Alternatives.** Not applicable.

**Standard practice.** State all model inputs (P-2).

**Strongest reading.** For some parameters with g12 ≥ 10 MHz the model has a small-ζ line near exchange cancellation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d,f), Table I
- **Would settle it:** Maps that include g12 = 7.5 MHz, with the α_c used.
- **Summary:** The maps exclude the measured direct coupling and omit inputs.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: B-01 and B-02 split the abstract sentence into its ZZ and exchange parts
