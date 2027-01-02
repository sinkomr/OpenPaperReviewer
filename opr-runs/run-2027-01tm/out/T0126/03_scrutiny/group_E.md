# Group E: Effective masses and Berry phase

### E-01: SdH effective masses

**Claim (verbatim).** "We observe that the x = 0.01 sample has two different effective masses with the smaller β frequency component having a lighter effective mass of 0.152(3) me compared to the larger α frequency with a heavier effective mass of 0.249(4) me" (Sec. III; Table II)

**Internal evidence.** The points of Figs. 5 and 6(b) are vector graphics and were read directly. (i) All four quoted masses reproduce Fig. 6(b) only if Eq. 3 is evaluated at B = 12.3–12.6 T. The stated FFT window, 5–14 T, has a mean 1/B equivalent of 7.4 T and a midpoint of 9.5 T. (ii) For x = 0.64 my FFT of the Fig. 5(c) points reproduces Fig. 6(b) to an rms of 0.007; fitting it at the field it actually weights (9.8 T, from simulating the same window) gives about 0.20 me. (iii) A global LK fit to all temperatures in Fig. 5, which needs no choice of B, gives α: 0.219, 0.208, 0.197 me (x = 0.01, 0.30, 0.64) and β: 0.134 me; α changes by under 0.02 me between field windows and backgrounds. For the x = 0.01 sample quoted here the gap is 12 % (α and β); it is 23 % at x = 0.64. β is the weaker signal and less robust than α. The refit recovers Table II frequencies and, with the paper’s sign convention, its phases closely.

**Alternatives.** A mass that varies with field would not be removed by a field-window choice; the refit shows no such variation.

**Standard practice.** The LK field is stated and tied to the window (P-12) [C-013].

**Strongest reading.** Light carriers of about 0.2 me (α) and 0.13 me (β).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; paper: Fig. 6b; paper: Table II
- **Would settle it:** State B in Eq. 3 and refit, or release ΔR data and the fitting script.
- **Summary:** The plotted data give α masses of 0.22, 0.21, 0.20 me, not 0.249, 0.237, 0.257.

### E-02: α mass grows with Lu

**Check.** My global fit of the Fig. 7 data gives α masses of 0.24, 0.31, 0.32, 0.34 me at y = 1.00, 0.25, 0.05, 0.00. The values are lower than in Fig. 9(b) (see E-03) but the increase is there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7; paper: Fig. 8d
- **Summary:** Global refit of Fig. 7 confirms the rise.

### E-03: m scales with F

**Claim (verbatim).** "Evolution of effective mass extracted from quantum oscillations data as a function of orbit frequency F for available x and y alloying, demonstrating an approximately linear correlation." (Fig. 9b caption)

**Internal evidence.** Fig. 9(b) α-M points rise from 0.298 to 0.413 me between 125 and 232 T. The three α-R points (Ta series, 83–127 T) do not rise: 0.257, 0.237, 0.249. β drops at the highest F, and γ shows no trend, both as the text says. The α-R and α-M values at the same composition and frequency differ by 20 % (0.249 against 0.298), which the paper does not discuss. My refits give 0.219 and 0.237, much closer, and reduce all α values by 6–23 %. In the refit the Ta-series α masses rise monotonically with F (0.197, 0.208, 0.219 me), more slowly than √F.

**Alternatives.** Correlated change of mass and F with composition without one band being filled.

**Standard practice.** One method and one stated field for all points of a scaling plot (P-12, P-14).

**Strongest reading.** For the dHvA α orbit across Lu/Y samples, mass and frequency rise together, roughly as m ∝ √F (m/√F = 0.021–0.023 in the refit).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9b; paper: Table II
- **Would settle it:** Refit all points with one stated procedure, with uncertainties including the fit field.
- **Summary:** A correlation holds for α across y; the tabulated values show none along the Ta series, and not all orbits follow it.

### E-04: Nonzero Berry phases

**Claim (verbatim).** "An important takeaway is that ϕBi takes on non-zero values, which indicates non-trivial topology could be present" (Sec. III; Table II)

**Internal evidence.** My fit reproduces the Table II values when the paper’s φ/2π = σ − 1/2 with cos 2π(F/B − σ + δ + ε) is used. Ref. [52], cited for the formula, writes cos 2π(F/B − γ + δ + φ) with γ = 1/2 − φB/2π [C-004]; Ref. [56] writes −1/2 + β + δ [C-002]. In those conventions the Berry phases have the opposite sign to Table II. δ is assigned (−1/8 for α, +1/8 for β) from a postulated maximum and minimum orbit; with δ = 0 the x = 0.30 phase is about 0.01 cycle, that is zero. ρxx ≫ ρxy is assumed, and the paper says no Hall data exist. Quoted errors of ±0.003 omit these.

**Standard practice.** State δ and transport assumptions and their effect (P-13).

**Strongest reading.** Under the assumed δ and transport regime, the fitted phase offsets are not zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Eq. 1; C-004
- **Would settle it:** Hall data, angle dependence to fix dimensionality, and a Landau fan diagram.
- **Summary:** Fitted phases are reproducible but their sign is reversed relative to the cited formula and their size depends on δ.

### E-05: Berry phases indicate Dirac bands

**Claim (verbatim).** "A non-zero Berry phase (ϕB ) manifests for all the orbits, which is consistent with a Fermi surface derived from topologically non-trivial linearly dispersing Dirac bands." (Fig. 5 caption)

**Internal evidence.** Table II: −0.304, +0.22, −0.135, −0.194 cycle. The paper expects ±1/2 for linear bands and lists nonlinearity, Zeeman and spin–orbit terms as possible causes without estimating them. The x = 0.30 value is compatible with zero for δ = 0 (E-04).

**Literature.** A π Berry phase from a linear touching is protected only for particular symmetry classes and orbits [C-005]; a gapped Dirac point need not give it.

**Alternatives.** Trivial bands with Zeeman or multi-band phase shifts give intermediate values.

**Strongest reading.** The phases do not rule Dirac bands in or out. Minor: Sec. III words this cautiously ("could be present"), names causes of deviation and asks for a second technique; neither the abstract nor the conclusion rests on the phases.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Sec. III; C-005
- **Would settle it:** Landau fan analysis with Hall data, and a band calculation of the orbit phases.
- **Summary:** Values scatter from −0.30 to +0.22 cycle, away from the ±1/2 expected, and depend on assumed δ.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
