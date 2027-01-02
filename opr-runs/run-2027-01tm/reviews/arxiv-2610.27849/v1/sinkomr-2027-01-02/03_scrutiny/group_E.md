# Scrutiny: Group E, Gate enhancement and temperature

### E-01: gate enhancement

**Claim (verbatim).** "The nonreciprocal signal near the charge neutrality point is about one order of magnitude larger than that without gate modulation" (Abstract; Fig. 5a,b)

**Internal evidence.** At 1 T and low T, Fig. 5a reads 3.2 Ω and Fig. 5b at most 0.2 ± 0.05 Ω, a ratio of about 16; Fig. 4 (0.3 Ω, zero gate) gives about 11.

**Alternatives.** Different currents in 5a and 5b would change the ratio; the current is not stated, but R2ω ∝ I and equal current is the natural reading.

**Standard practice.** At 300 K both are tiny, and the zero-gate trace of Fig. 5b tilts at least as much (opposite sign; about 0.05 against 0.03 Ω at 1 T, pixel reading), so 'one order' applies to low T only.

**Strongest reading.** As written, at low temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; Fig. 4
- **Summary:** At low temperature the gated traces are about ten or more times the ungated ones.

### E-02: robust to 300 K

**Claim (verbatim).** "remains robust up to 300 K" (Abstract; p.6; conclusion)

**Internal evidence.** Fig. 5c: γ falls from about −520 at 20 K to between 0 and −10 (reading) at 300 K, at least two orders of magnitude. The 300 K trace in Fig. 5a looks flat by eye but its pixel centreline tilts by about 0.03 Ω at 1 T, with the low-temperature sign, which matches a γ of a few A⁻¹T⁻¹; the tilt is well inside the plotted linewidth (about 0.15 Ω). No error bars, noise floor or 300 K sweep on its own scale is given.

**Alternatives.** A residual offset or thermoelectric voltage of this size cannot be judged.

**Standard practice.** A magnified 300 K antisymmetrized sweep with uncertainty (P-3).

**Strongest reading.** A response is clearly resolved up to intermediate temperatures (visibly sloped traces well above 100 K) and persists weakly at 300 K, about a hundred or more times smaller than at 20 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,c
- **Would settle it:** The 300 K R2ω(B) on an expanded scale, with noise and repeatability.
- **Summary:** The signal falls at least about a hundredfold; a weak 300 K tilt is visible but no noise floor shows how robust it is.

### E-03: 75 K onset

**Claim (verbatim).** "a rapid enhancement of the nonreciprocal coefficient γ is found upon cooling below approximately 75 K, which coincides with the temperature range where the transport becomes dominated by the TSSs" (p.6, Fig. 5c)

Fig. 5c is a smooth curve with no distinct onset at 75 K. Fig. 1b, which locates the crossover near 90 K, is at zero gate while Fig. 5c is at (−2 V, 2 V). The coincidence is approximate and correlational.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Fig. 5c
- **Would settle it:** R(T) at (−2 V, 2 V) alongside γ(T).
- **Summary:** γ rises steeply on cooling, but smoothly; the transport maximum used for comparison was measured at a different gate setting.

### E-04: bulk suppression

**Claim (verbatim).** "At higher temperatures, bulk carriers participate in charge transport but do not contribute to the nonreciprocal response, which suppresses the nonreciprocal coefficient γ." (p.6)

For parallel channels, γ is reduced by about the square of the surface conductance fraction, so a factor of 100 needs that fraction to fall tenfold; no bulk/surface decomposition is shown. Thermal broadening and changes of scattering time or chemical potential can also reduce γ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; p.6
- **Would settle it:** Two-channel fit of R(T) at the same gate setting.
- **Summary:** Shunting is plausible but not quantified against other causes of the hundredfold fall.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
