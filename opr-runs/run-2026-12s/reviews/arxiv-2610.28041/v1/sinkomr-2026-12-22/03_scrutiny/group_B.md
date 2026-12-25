# Phase 3: Group B, Bulk magnetization and heat capacity

### B-01: c as easy axis in susceptibility

**Claim (verbatim).** "The compound remains paramagnetic down to 1.8 K and exhibits a pronounced magnetic anisotropy, with the c direction being the easy axis." (Sec. III.B, p. 4)

**Internal evidence.** Fig. 2a at 1.8 K: chi_ab about 2.9, chi_c about 2.73 emu/mol/Oe. The paper's own 1.8-5 K Curie-Weiss fits give chi = mu_eff^2/[8(T-theta)]: ab 2.81 and c 2.71 at 1.8 K, crossing at T = 1.93 K. Extrapolated to lower T the in-plane value grows much faster (theta -0.11 K against -2.14 K).

**Literature.** The abstract of the earlier study reports NaBaEr(BO3)2 as "nearly isotropic" [C-001]; the paper does not mention this.

**Alternatives.** Sample misalignment, demagnetization or mass error could move the two curves by several percent; none of these is discussed (P-5).

**Standard practice.** State demagnetization correction and alignment.

**Strongest reading.** c is the larger response from about 2 K to intermediate temperatures; near 1.8 K the response is nearly isotropic with ab slightly larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; CW fit values p. 4
- **Would settle it:** chi(T) for both directions from 1.8 K down to below 0.5 K, with demagnetization correction.
- **Summary:** The c axis leads only above about 2 K; at 1.8 K the in-plane susceptibility is larger.

### B-02: Saturated moments

**Claim (verbatim).** "Subtracting this linear contribution yields saturated moments of µc = 4.26 µB /Er3+ and µab = 2.76 µB /Er3+ , for H ∥ c and H ∥ ab, respectively." (Sec. III.B, p. 4)

**Internal evidence.** Intercepts read from Fig. 2b agree. The in-plane slope (about 0.22 muB/T) is about five times the c slope, so about a third of the 7 T in-plane moment is assigned to the subtraction. The low-field slope (about 5 muB/T in both directions) is larger in-plane than a g = 5.5 doublet alone would give at 1.8 K (about 2.8 muB/T).

**Literature.** Not needed.

**Alternatives.** Field mixing of the level at 4 meV (46 K) makes the high-field part not purely linear: g = 5.5 at 7 T corresponds to a Zeeman splitting of about 26 K.

**Standard practice.** Give uncertainty and fit-window dependence (P-3, P-10).

**Strongest reading.** Apparent high-field saturation values of about 4.3 (c) and 2.8 (ab) muB, not necessarily the doublet g/2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Extrapolation using the fitted CEF Van Vleck term, or EPR g values.
- **Summary:** Values follow from the 5-7 T lines but carry no uncertainty, and the in-plane one depends strongly on that extrapolation.

### B-03: Sign of theta_CW

**Claim (verbatim).** "The negative θCW suggests predominantly antiferromagnetic (AFM) correlations" (Sec. III.B, p. 4)

**Internal evidence.** theta = -0.11 K (ab) and -2.14 K (c). A mean-field estimate by this review for dipoles alone with g = (5.5, 8.5) on one layer gives about +0.17 K (ab) and -0.8 K (c), so dipoles contribute to the sign along c.

**Literature.** Not needed.

**Alternatives.** Van Vleck susceptibility not subtracted before the fit; sample-shape effects.

**Standard practice.** Subtract Van Vleck term and demagnetization before interpreting theta.

**Strongest reading.** The c-axis theta is negative; its origin as exchange is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4, Sec. IV
- **Would settle it:** Refit after subtracting Van Vleck and demagnetization terms.
- **Summary:** Dipolar interactions, Van Vleck terms and demagnetization all enter theta and are not separated.

### B-04: Transition at 0.10 K

**Claim (verbatim).** "A pronounced λ-like anomaly was observed at TN = 0.10 K, signaling a magnetic phase transition" (Sec. III.B, p. 4; Abstract (TN))

**Internal evidence.** Fig. 2d shows a peak at 0.10 K; Fig. 4b intensity falls to zero near 0.10 K on a different measurement.

**Literature.** The earlier study saw no order down to 0.35 K [C-001], consistent.

**Alternatives.** A Schottky anomaly would not produce Bragg peaks.

**Standard practice.** Two independent probes (P-12). No uncertainty on TN is quoted (P-3); not material.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c-d, 4b
- **Summary:** Heat-capacity peak and loss of the magnetic Bragg intensity near 0.1 K agree.

### B-05: Entropy approaches R ln 2

**Claim (verbatim).** "The recovered magnetic entropy approaches R ln 2, consistent with a well-isolated ground-state doublet and an effective spin-1/2 description at low temperatures." (Sec. III.B, p. 5)

**Internal evidence.** Fig. 2d: entropy is zero at about 0.055 K and about 5.5 J/mol/K at 10 K (R ln 2 = 5.76). Cm there is about 2.3 J/mol/K. For Cm proportional to T^n below that point the omitted entropy is Cm/n: 2.3 (n=1) to 0.8 (n=3), giving a total of 6.3 to 7.8, or 1.09 to 1.35 R ln 2.

**Literature.** No source opened.

**Alternatives.** A nuclear (167Er hyperfine) contribution at the lowest temperatures could inflate Cm; the paper does not discuss it (P-23). Its size was not verified here. Phonon subtraction is negligible below 1 K.

**Standard practice.** State the low-T extrapolation and the nuclear term.

**Strongest reading.** The entropy is of order R ln 2, well short of two doublets; it does not test the value to a few percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Heat capacity below 0.05 K, or a nuclear-term subtraction with the integration constant stated.
- **Summary:** Integration starts at about 0.055 K, so adding the missing part would put the total above R ln 2 unless something is unaccounted.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
