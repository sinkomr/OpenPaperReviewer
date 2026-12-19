# Group F

### F-01: Monitoring of magnetic resonances up to several GHz

**Claim (verbatim).** "magnetic resonances, up to several GHz" (Abstract, p. 2; Sec. 3.5, Fig. 6)

**Internal evidence.** Sec. 3.5 and Fig. 6: a 135 nm wire without modulations, ac current of 2.2×10^10 A/m² (Oersted field about 0.93 mT), harmonics of 352.202 MHz up to the eleventh (3874.222 MHz; the paper prints 3885.222 MHz, see F-04). Fig. 6 shows six delays at two frequencies, 704.404 and 2817.616 MHz, with a black-white contrast across the wire that reverses with delay. The paper states: the current 'decreased by about 30 % at 2 GHz ... and could not be quantified at higher frequencies'; 'we could not track the phase of the excitations in this experiment, so that we cannot discuss this response in relation to the resonance frequency, expected to be around 3.7 GHz'; the actual mode 'may however be lower'; and inhomogeneities along the wire were often visible. No amplitude versus frequency, no resonance curve and no mode profile is shown. Fig. 6 has no scale bar and no contrast scale. The frames show a driven response at two frequencies, one below and one near but not at the expected resonance, in the paper's own account. The abstract's 'magnetic resonances' therefore describes more than Sec. 3.5 reports.

**Literature.** Martin et al. 2026 (C-013, full text) measured the lowest mode (ℓ=1, m=0) of a 115 nm wire at 4.88 GHz (Table I), and the paper's 3.7 GHz expectation is for 135 nm by simulation; neither is shown to be reached. Butcher et al. 2025b (C-001) images domain-wall and vortex-core dynamics with ptychography at 500 MHz and 1 GHz, and one-dimensional spin waves in DWs with time-resolved STXM at 1071 MHz, a resonance-related example of time-resolved imaging on a different system.

**Alternatives.** A driven response far from resonance (quasi-static tilt of the magnetization by the ac Oersted field) gives the same black-white contrast reversing with the field. Excitation amplitude differences between frequencies (cable and sample response) change the contrast without any resonance. The paper does not separate these.

**Standard practice.** Demonstrating a resonance needs the amplitude and phase of the response versus frequency across the resonance, with the excitation amplitude calibrated at each frequency (P-5, P-21, P-28). The paper says that this was not possible in this experiment.

**Strongest reading.** Time-resolved XMCD ptychography images of the driven response of a 135 nm permalloy wire to an ac Oersted field at GHz harmonics (shown at 0.70 and 2.82 GHz, taken up to about 3.9 GHz), without identification of a resonance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.5 pp. 17–18, Fig. 6; C-013
- **Would settle it:** Amplitude and phase of the dynamic XMCD contrast versus frequency across the expected 3.7 GHz mode with the current at the wire calibrated, or the abstract reworded to a driven response.
- **Summary:** The paper itself says the phase was not tracked and the response cannot be related to the resonance; the abstract says resonances were monitored.

### F-02: Oersted field of 1 mT

**Check.** Recomputed: B = µ0 J r/2 = 4π×10⁻⁷ × 2.2×10^10 × 67.5×10⁻⁹ / 2 = 0.93 mT for r = 67.5 nm, i.e. 1 mT to one significant figure. The 'periphery' is the right place for a current-carrying cylinder.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed 0.93 mT.

### F-03: Black-white contrast reversing every half period

**Check.** Fig. 6: at 2817.616 MHz the contrast is dark over bright at 0 and 5T/6, bright over dark at T/6, 2T/6 and 3T/6, and mixed at 4T/6 (read from a 170 dpi render in Phase 7, qualitative), a sign change about every three frames, i.e. every half period; at 704.404 MHz the pattern is more inhomogeneous along the wire. The text says 'or so', and the response is plausible for an ac azimuthal field acting on an axial magnetization. Without a contrast scale or a scale bar the amplitude cannot be judged, and only two of the harmonics measured are shown (P-7, P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 6 qualitatively; amplitude and the choice of frequencies shown are not documented.

### F-04: Frequency range written out

**Claim (verbatim).** "Nevertheless, we investigated dynamically up to the eleventh harmonic of the cavity radio-frequency, i.e., from 352.202 MHz to 3885.222 MHz." (Sec. 3.5, p. 17)

**Internal evidence.** The eleventh harmonic of f_RF = 352.202 MHz (p. 9) is 11 × 352.202 = 3874.222 MHz (calculation). The paper prints 3885.222 MHz, 11 MHz (0.3 %) higher. The 8th harmonic, 2817.616 MHz (Fig. 6), and the 3rd, 1056.61 MHz, are correct. The error does not alter any conclusion.

**Literature.** Not applicable.

**Alternatives.** A typographical slip is the ordinary explanation.

**Standard practice.** Not applicable.

**Strongest reading.** The eleventh harmonic is 3874.222 MHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 3.5 p. 17 against Sec. 2.3 p. 9
- **Would settle it:** Correct the number.
- **Summary:** 11 × 352.202 MHz = 3874.222 MHz, not the printed 3885.222 MHz.

### F-05: Expected resonance near 3.7 GHz

**Claim (verbatim).** "the resonance frequency, expected to be around 3.7 GHz for this mode, based on micromagnetic simulations using TetraX." (Sec. 3.5, p. 18)

**Internal evidence.** The value is stated as the result of TetraX simulations 'for this mode' with no input parameters, field, diameter-dependent shape or dispersion, and the paper adds that the real mode may be lower because azimuthal anisotropy was ignored. Martin et al. 2026 (C-013) give the (1,0) mode of a 115 nm wire at 4.88 GHz (Table I; the field of that table was not determined), a different wire, so the two values cannot be compared directly. No measurement in the paper tests 3.7 GHz.

**Literature.** C-013 for the mode labelling; TetraX is attributed to C-023 (supported by C-013, see E-05).

**Alternatives.** Not applicable.

**Standard practice.** A stated simulation value should carry the parameters used (P-31).

**Strongest reading.** The evidence is a simulation that is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5 p. 18; C-013
- **Would settle it:** The simulation inputs and the computed mode frequency versus diameter and field.
- **Summary:** The 3.7 GHz value comes from simulations not shown; the cited measurement is for a 115 nm wire.

### F-06: Time resolution limit of 50 ps for ferromagnetic resonance

**Check.** Table 1 gives bunch lengths of 47 ps (full filling), 89 ps (8-bunch) and 98 ps (single bunch). The sentence says 'limited to 50 ps at most' and the next sentence says that textures call for the 8-bunch mode, where the bunch length is 89 ps. Calculation of the effect of a Gaussian probe of σ = FWHM/2.355 on the first-harmonic amplitude, exp(−(ωσ)²/2): at 5 GHz, 0.82 for 47 ps and 0.49 for 89 ps. So the practical limit of about 5 GHz stated in the paper fits full filling and is lower for the 8-bunch mode (about half the amplitude at 5 GHz).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Sec. 3.5 p. 18
- **Would settle it:** State the time resolution for each filling mode in the text where the limit is discussed.
- **Summary:** The 50 ps holds for full filling; in partial filling modes Table 1 gives 89–98 ps, which the paper's own next sentence needs.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03
- Registry changes made in this phase: none
