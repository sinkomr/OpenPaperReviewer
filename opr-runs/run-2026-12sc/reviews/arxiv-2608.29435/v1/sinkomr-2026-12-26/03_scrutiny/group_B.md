# Group B: Blue-detuned response, Kerr factor and field

### B-01: Red shift under a blue pump

**Claim (verbatim).** "Under the application of a blue-detuned pump, the device shows a decrease in the resonant frequency which is used to estimate the Kerr factor." (Abstract)

**Internal evidence.** Fig. 2(a) shows the dip moving down from about 5.62678 to 5.62663 GHz as pump power rises from −80 to −65 dBm; Fig. 2(b) shows the shift against nc at three fields. The shift is large against the noise.

**Literature.** A two-tone Stark-shift measurement is the standard route to K [C-002, C-004].

**Alternatives.** Heating or quasiparticles could also lower f0; the smooth, nearly linear dependence on nc and the unchanged linewidth (asserted, A-07) favour a reactive Kerr response but do not exclude a kinetic-inductance contribution. The claim itself only says the shift is used to estimate K.

**Standard practice.** A bare resonator on the same chip would give a control (P-7); optional for the observation.

**Strongest reading.** The resonance shifts down under the pump and K is estimated from it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The shift is plainly visible.

### B-02: Zero-field Kerr factor value

**Claim (verbatim).** "The final fit showing a zero-field Kerr factor of -2.14 mHz/photon is shown in Fig. 2(b)" (Sec. 3.1)

**Internal evidence.** The fit is shown in Fig. 2(b). The data slope (about −3.7 mHz per photon) is consistent with Eq. 5, which gives between −√3K and −2K, so K ≈ −2 mHz follows from the plotted nc. No uncertainty is given. nc, and hence K (K ∝ 1/Ppump at fixed shift), depends on the on-chip power, and no line-loss calibration is described beyond nominal attenuators: a 1 dB error changes K by 26%.

**Literature.** My own estimate for a λ/4 resonator with 50 Ω impedance (assumed) and two 330 µA bridges, K/2π ≈ f0 (LJ,SQ/Ltot) h f0 / (2 Ltot Ic,SQ²) with Ltot = Z0/(4 f0) = 2.2 nH, gives about 2.4 mHz, the same order. [C-002] tied its K to a measured line attenuation.

**Alternatives.** A kinetic-inductance or thermal contribution to the shift would be absorbed into K.

**Standard practice.** Stated line attenuation with uncertainty, and fit uncertainty (P-14, P-15, P-18).

**Strongest reading.** |K|/2π is about 2 mHz per photon to within the unstated power calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; Fig. 2(b); C-002
- **Would settle it:** A cryogenic calibration of the input line and an uncertainty on K.
- **Summary:** Order of magnitude is credible; value has no uncertainty or calibration.

### B-03: Agreement with the lumped-element estimate

**Claim (verbatim).** "This gives a Kerr factor of -2.13 mHz/photon which is in close agreement with the experimentally obtained value." (Sec. 3.1)

**Internal evidence.** The formula is printed as K = −(e²p³)/(2ħC) with p = 2LJ/(L+LJ). L and C are not given. With Ic = 330 µA (LJ = 1.0 pH) and the textbook equivalent of a 50 Ω λ/4 resonator (L = 4Z0/(πω) = 1.8 nH, C = π/(4ωZ0) = 444 fF; assumed), p = 1.1 × 10^-3 and |K|/2π ≈ 59 mHz, not 2.13 mHz. Getting 2.13 mHz needs p = 3.7 × 10^-4, for example L ≈ 5.5 nH.

**Literature.** The source cited, [C-002], prints K = −(e²/4C)·(2LJ/(L+2LJ))³, which differs from the paper's version in the prefactor and in the denominator, and there the estimate disagreed with the measured value (380 Hz against 2.5 kHz). With the same assumed L and C that form gives about 30 mHz.

**Alternatives.** Different L and C conventions, a different Z0 or a different reading of Ic could change the number; none of these choices is stated.

**Standard practice.** Give L, C, Z0 and the arithmetic (P-2, P-4).

**Strongest reading.** The order of magnitude of the measured K is what a participation estimate gives (my estimate under B-02); the printed route to −2.13 mHz cannot be reproduced.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; C-002
- **Would settle it:** The values of L, C and p used, with the formula corrected or derived.
- **Summary:** The printed formula with stated inputs does not give the quoted number.

### B-04: Fits to detuning data

**Check.** Fig. 2(b) points lie close to the fit lines at all three fields. The low-nc points sit at 0 to +11 kHz although Δ is defined as ωs − ω0 with K negative, so the reference ω0 appears to carry an unstated offset; this does not affect the slopes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The lines follow the data.

### B-05: Response persists to 2.48 mT

**Claim (verbatim).** "We show the Kerr response persists up to an applied perpendicular field of 2.48 mT" (Sec. 1)

**Internal evidence.** Fig. 2(b) shows Kerr shifts at 0, 1.24 and 2.48 mT with fitted K of −2.14, −2.28 and −5.96 mHz. f0(B), Q(B) and the field history (field-cooled or ramped cold) are not given, and the near tripling of K between 1.24 and 2.48 mT is not discussed.

**Literature.** Flux-dependent Kerr factors in Nb constriction SQUIDs are reported [C-004].

**Alternatives.** Vortices could change the response; a nonlinear response existing at 2.48 mT is not in doubt whatever its origin.

**Standard practice.** State the field procedure and show f0(B) (P-19).

**Strongest reading.** A Kerr-like pumped shift is measured at 2.48 mT perpendicular field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** Measured directly at 2.48 mT.

### B-06: Tenfold higher than conventional Al

**Check.** 2.48 mT is about 25 times 100 µT, so 'approximately an order of magnitude' is, if anything, modest. The comparison is with conventional wide Al resonators and not with the narrow or granular designs the paper itself cites [23–25], which work at much higher fields. Read as written ('conventional'), it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratio is correct for the stated comparison class.

### B-07: Jumps attributed to vortices

**Check.** The jumps above 2.48 mT are described but no data are shown and no test (field cooling, hysteresis, a bare resonator) distinguishes vortices from SQUID flux jumps, which the group's earlier device showed as discontinuities in f0 versus flux [C-003].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; C-003
- **Would settle it:** Show the data and repeat on a resonator without a SQUID.
- **Summary:** Data not shown; SQUID flux jumps not excluded.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05
- Registry changes made in this phase: none
