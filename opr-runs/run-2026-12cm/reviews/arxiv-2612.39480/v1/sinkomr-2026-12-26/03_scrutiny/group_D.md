# Group D: EPR

### D-01: NV- identified by EPR

**Claim (verbatim).** "The angular dependence and the hyperfine splitting observed are consistent with the NV− standard, which confirm the presence of the nitrogen vacancy" (§3.5, p.14–15)

**Internal evidence.** At [110] the outer lines in Fig. 12b sit near 282 and 383 mT. The 2.87 GHz zero-field splitting predicts a separation D/(gµB) ≈ 102 mT for that orientation, as observed. The irradiated and reference spectra differ in noise and detail, and the unirradiated plate shows no such lines.

**Literature.** NV- spin-Hamiltonian values are reviewed by Doherty et al. [C-007].

**Alternatives.** Other S = 1 defects would not reproduce this separation and the reference pattern.

**Standard practice.** Met.

**Strongest reading.** The claim as written; the line positions, not the size of the hyperfine splitting quoted in the text (D-02), identify the centre.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 11, 12; C-007
- **Summary:** Line positions and reference comparison identify NV-.

### D-02: NV- hyperfine size

**Check.** The NV- 14N hyperfine parameters are A∥ = −2.14 and A⊥ = −2.70 MHz (Doherty et al., table citing Felton et al.) [C-007], that is about 0.08–0.1 mT, twenty times smaller than stated. Splittings of a few mT in Fig. 12b are more plausibly NV orientations separated by second-order shifts.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Replace with the 14N values and say what splits the outer lines.
- **Summary:** The 14N hyperfine coupling is about 0.1 mT, not 2 mT.

### D-03: Detection floor

**Check.** Fig. 12b shows lines for 1e16 (weak) and above, none for the three 1e15 preparations or the clean plate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 12b.

### D-04: P1 consistency

**Claim (verbatim).** "The integrated P1 signal intensity among the three samples used for NV− concentration quantitation exhibited a relative standard deviation of approximately 0.72%" (§3.5, p.15)

**Internal evidence.** P1-normalized ÷ direct = P1(reference)/P1(sample) by construction, so three samples with P1 equal to 0.72% must give the same ratio. Table 2 gives 0.394/0.14 = 2.81, 1.35/0.38 = 3.55, 2.90/0.79 = 3.67. Using unrounded direct values from the listed intensities (0.137, 0.377, 0.804) gives 2.88, 3.58, 3.61: a relative spread of about 12%.

**Literature.** Normalization to P1 is used by Kollarics et al., with a spin-weight factor that cancels against an NV reference [C-005].

**Alternatives.** Rounding cannot explain a 25% difference between ratios. A different normalization formula, sample-dependent mass or filling corrections, or a transcription error could; none is described.

**Standard practice.** Report the P1 integrals.

**Strongest reading.** Table 2 and the quoted 0.72% cannot both follow from the procedure as described.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; §2.6; §3.5
- **Would settle it:** Publish the NV- and P1 integrals of all four samples and the formula used.
- **Summary:** Table 2 implies P1 signals that differ by about 25%, not 0.72%.

### D-05: NV- concentration range

**Claim (verbatim).** "estimated concentrations ranging from 0.14–0.394 ppm at 1016 to 0.79–2.90 ppm at 1017 n cm−2 , depending on the calibration method." (Abstract; Table 2)

**Internal evidence.** Direct values follow from the intensities (×2/139), except 1e17 gives 0.80, not 0.79. The two methods differ by 2.8–3.7 times, which means the samples' P1 integrals are about a third of the reference's, against the P1-normalized method's stated assumption of comparable P1 (D-04). The reference is 'approximately 2 ppm' and 3 × 3 mm (§3.5), with no thickness, mass or uncertainty; no uncertainty is given on any value. The abstract's 'depending on the calibration method' and the P1 caveat (p.15) do not say that the P1 assumption appears to fail.

**Literature.** Kollarics et al. report NV- yields of a few percent of the nitrogen (of order 1 ppm) at total neutron fluences of 1e17 and 2e17 in similar HPHT plates (different reactor; Fig. 2) [C-005].

**Alternatives.** Reference volume or filling-factor mismatch affects the direct method; unequal P1 affects the other.

**Standard practice.** A calibrated spin standard of matched geometry with an uncertainty budget (P-23).

**Strongest reading.** NV- is present at roughly 0.1 to a few ppm; the two numbers are not a bracket on the true value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; §3.5
- **Would settle it:** Calibrate against a spin standard with stated volume and uncertainty and measure P1 absolutely in every plate.
- **Summary:** Only the order of magnitude is established; the two calibrations disagree threefold with no uncertainties.

### D-06: Linear NV- increase

**Claim (verbatim).** "EPR measurements confirmed an approximately linear increase in NV− concentration with neutron fluence" (Abstract; §3.5; §4)

**Internal evidence.** From 1e16 to 1e17 the values rise 5.9 times (direct, unrounded) or 7.4 times (P1-normalized) for 10 times the fluence: exponents 0.77 and 0.87. Per unit fluence, direct values are 0.14, 0.076, 0.079 ppm per 1e16. The R² of 0.993–0.995 comes from three points and a straight line with a free intercept. That line does fit ('linear' in the offset sense), with one degree of freedom; it does not show the proportionality that a comparison with the PL exponent needs. The 1e16 signal is near the noise and no error is given.

**Literature.** Kollarics et al. find NV yield scaling with fluence [C-005].

**Alternatives.** A baseline or integration error on the weak 1e16 line could produce the departure; so could real sublinearity.

**Standard practice.** Errors on each integral; more fluences.

**Strongest reading.** NV- increases monotonically with fluence; proportionality is neither shown nor excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Fig. 13
- **Would settle it:** Replicate EPR with integral uncertainties at four or more fluences, fitted as a power law.
- **Summary:** Three points without errors, with exponents 0.77–0.87, are too few to confirm a linear law.

### D-07: Sensitivity record

**Check.** 394 ppb is the P1-normalized value that D-04 puts in doubt (the direct value is 140 ppb), with no uncertainty. Edmonds et al. report a room-temperature CW EPR detection limit for NV- in the dark of order 0.2 ppb in about 10 mm³ [C-008]; no comparison is made. The qualifier 'at this low of irradiation fluence' has no prior work to test it against.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; C-008
- **Would settle it:** Drop the statement or compare with published EPR detection limits.
- **Summary:** Neither the value's accuracy nor its being the lowest is shown.

### D-08: PL rise is mostly NV-

**Claim (verbatim).** "The agreement between these independent characterization techniques suggests that the increasing PL response is largely associated with the formation of additional NV− centers" (§3.5, p.16)

**Internal evidence.** Fig. 8b shows NV-shaped emission with the 637 nm zero-phonon line growing from 1e16 to 1e17 and a weak 575 nm line, so the growing light is mainly NV- emission; EPR NV- rises too. Over 1e16–1e17 PL rises about 10.5 times and EPR NV- 5.9–7.4 times (1e16–5e16: 5.9 against 2.7–3.4). The techniques agree in direction, not exactly in scaling.

**Literature.** Luminescence is affected by absorption and nitrogen content [C-005].

**Alternatives.** Collection, charge-state or EPR integration errors could account for the difference in scaling; the paper states that PL does not directly quantify NV concentration (p.11).

**Standard practice.** PL per NV- compared sample by sample with uncertainties.

**Strongest reading.** The hedged claim as written ('suggests', 'largely'); not proportionality between PL and NV- count.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; Fig. 8b; Table 2
- **Summary:** NV-shaped spectra and rising EPR NV- support the hedged statement; the two scalings differ by up to about two.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
