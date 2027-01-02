# Phase 3: Group D, Correlation field and dephasing

### D-01: AFM correlation field independent of T

**Check.** Averages read from Fig. S3b,e: AFM 37, 36, 31 mT (A) and 26, 30, 28 mT (B) at 0.05, 1, 5 K, against 59, 80, 155 and 48, 125, 200 mT at high field. The figures show the trend. The scatter between segments (about 25–45 mT) is larger than any temperature trend. Whether these traces are signal or noise is taken up in D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The extracted values are flat in temperature and below the high-field values.

### D-02: low-field Bc set by magnetism

**Claim (verbatim).** "the smaller BC value is not related to Lφ (T ) anymore but to the fast spin precession in exchange fields, e.g. due to pinned domain walls at the interface between AFM domains with opposite Néel vector" (p. 6)

**Internal evidence.** The evidence is that Bc is small and flat in temperature. No measurement images or controls domain walls. The AFM window is about 1.2 T wide, and the autocorrelations in Fig. S3c,f have large side lobes (about ±0.5 in the AFM state; device B's high-field curve also dips to about −0.35).

**Literature.** The cited (Ga,Mn)As study found temperature-independent fast fluctuations [C-011], but assigned them to a band-structure Berry phase during magnetization rotation, not to exchange precession at AFM domain walls.

**Alternatives.** Residual background after hysteresis subtraction; domain motion during the sweep; a field-induced phase of another origin, such as the Berry phase. Noise would also give a short, temperature-independent Bc, but is unlikely for the medium-length segments plotted in Fig. S3c,f, whose AFM traces retrace (Fig. S1b,e); it is not excluded for the other segments entering the averages (B-03).

**Standard practice.** Repeatability and noise floor before interpreting Bc (P-4).

**Strongest reading.** The low-field autocorrelation is narrower than the high-field one and does not broaden with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs S1, S3; C-011
- **Would settle it:** Field-cooling or training runs that change the domain state and with it the low-field Bc, and a noise floor for every segment.
- **Summary:** No measurement detects the domain walls or tests exchange precession; a short, temperature-independent correlation field alone does not identify the mechanism.

### D-03: canted-state Bc flat above 1 K

**Check.** Averages: 68 and 73 mT (A), 64 and 65 mT (B) at 1 and 5 K. Only two temperatures lie at or above 1 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two points at and above 1 K agree in both devices.

### D-04: high-field Bc tracks coherence length

**Check.** Bc rises with temperature in both devices (59→155 mT in A, 48→200 mT in B), as orbital dephasing predicts. But for Lφ > W the quasi-1D relation Bc ∝ Φ0/(W Lφ) would give the 500 nm wide device B a smaller Bc than the 100 nm device A at equal Lφ; B has the larger one (125 against 80 mT at 1 K). The difference in thickness and in which surfaces carry the loops could account for it, but the paper does not address it, and it uses no formula to obtain Lφ from Bc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3b,e; p. 10
- **Would settle it:** Give Lφ from Bc per segment with the formula and dimensionality used.
- **Summary:** The temperature trend fits; the width dependence does not follow the simple relation and is not discussed.

### D-05: statistics confirm 2D interference

**Claim (verbatim).** "In the self-averaging regime, the statistical properties of conductance fluctuations confirm the 2D nature of quantum interference" (abstract, p. 2)

**Internal evidence.** The self-averaging statistics are α ≈ 3, β ≈ 0.25 and Bc(T). None is predicted from a 2D model in the paper. α ≈ 3 is not the 3/2 of either a quasi-1D wire or a quasi-2D strip (derivation: δG ∝ (W/Lφ)^{1/2} (Lφ/L)^{3/2} for W > Lφ). Device A (W = 100 nm) is narrower than the claimed Lφ, so its loops in the wire plane are width-limited.

**Literature.** Standard scaling [C-007] was not opened.

**Alternatives.** Quasi-1D transport; 3D bulk transport in 55–110 nm flakes.

**Standard practice.** A quantitative test against dimensional predictions (P-14).

**Strongest reading.** Loops threaded by perpendicular field contribute more to the fluctuations than those threaded by in-plane field (Fig. 3).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6–7, Fig. 2d, Fig. 3
- **Would settle it:** Compare α, Bc(L, W) and field angle with explicit 2D and 1D predictions on a device with four or more lengths.
- **Summary:** No statistic of the self-averaging data is compared with a 2D prediction; what supports planar loops is the field-angle comparison, not the statistics.

### D-06: two dephasing mechanisms identified

**Claim (verbatim).** "different dephasing mechanisms are identified, as due to either magnetism or magnetic flux through coherent loops" (abstract, p. 2)

**Internal evidence.** High field: reproducible traces and Bc increasing with T. Canted state: hysteresis between sweep directions, which ties the fingerprint to the magnetic configuration. AFM state: see B-03 and D-02.

**Literature.** Domain-configuration dependence of the fingerprint was reported for MnBi2Te4 films [C-003].

**Alternatives.** For the AFM state: background-subtraction residue, domain motion, or noise in the segments that do not retrace (B-03).

**Standard practice.** Controls that change the domain state at fixed field (P-5).

**Strongest reading.** Orbital dephasing dominates above saturation; at canted fields the fingerprint also depends on the magnetic history.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs S1, S3; p. 6
- **Would settle it:** Domain-state control at low field, with a noise floor.
- **Summary:** Orbital flux dephasing at high field is well supported and fingerprints track the magnetic state, but the mechanism of the AFM-state dephasing is not identified.

### D-07: citation: magnetism-controlled fast UCF in GaMnAs

**Check.** Granada et al. [C-011] report fast fluctuations with a temperature-independent pseudo-period in the low-field regime of GaMnAs, attributed to a Berry phase as magnetization rotates; their amplitude disappears above about 1 K. The sentence as written is borne out.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source reports what is cited.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
