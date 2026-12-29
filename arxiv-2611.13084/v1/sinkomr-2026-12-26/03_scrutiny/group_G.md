# Group G: Noise and significance

### G-01: Added noise 0.32 ± 0.27 and 0.45 ± 0.23 photons above the SQL

**Claim (verbatim).** "We also performed noise measurements of the device operated at the working points marked with stars in Fig. 2, resulting in 0.32 ± 0.27 and 0.45 ± 0.23 photons on average above the standard quantum limit (SQL) for 4WM and 3WM operation regimes" (Sect. III)

**Internal evidence.** Fig. 8a,c: plotted TWPA noise averages roughly 0.8 and 0.95 photons, so the quoted numbers are the plotted values minus 0.5. About a dozen 4WM points sit at exactly 0.50, the SQL, which looks like a bound in the fit; none is stated. If so, the 4WM mean is affected by the bound. The text calls the plotted quantity ns + ni, but in Eq. A3 as written ns and ni add to a Callen–Welton input that already contains the vacuum half photon, which would make ns + ni itself the excess over the SQL. It is not said whether ± is the spread, a mean fit error or a propagated uncertainty, or how the loss ratio enters.

**Literature.** The calibration method is published [C-007]. A SNAIL 3WM amplifier with dispersion engineering reports under one added photon [C-005].

**Alternatives.** A fit bound or correlated loss errors could shift the values.

**Standard practice.** State fit constraints and the uncertainty budget (P-2, P-13, P-18).

**Strongest reading.** Added noise is of order one photon in total at both working points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Eq. A3, App. A
- **Would settle it:** the fit constraints, the definition of ns + ni and an uncertainty budget.
- **Summary:** Order of magnitude holds; an apparent floor at 0.5 and the definition are unexplained.

### G-02: VNA and fitted gain agree

**Check.** In Fig. 8b,d the baseline and overall shape agree, but VNA peaks reach 25–30 dB while the fit points mostly stay near 10 dB, with a few near 20. The agreement is for the smooth level, not for the peaks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8b,d
- **Would settle it:** VNA gain averaged over the noise-measurement bandwidth, and the origin of the peaks.
- **Summary:** Baselines agree; the sharp peaks do not.

### G-03: No resonances, therefore possibly less noise, as measurements support

**Claim (verbatim).** "the absence of any resonances in the spectral bandwidth of parametric amplification reduces coupling to various thin-film impurities, which might result in a noticeable amplification noise reduction, as supported by added noise measurements with our JTWPA" (Sect. VI)

**Internal evidence.** No resonator-matched comparison device is measured; the measured excess (0.3–0.45 photons) is not attributed to any source.

**Literature.** A dispersion-engineered SNAIL 3WM amplifier reports less than one added photon [C-005], which is comparable.

**Alternatives.** Noise in such devices is commonly set by insertion loss and conversion into other modes, whatever the phase-matching method (reviewer's judgement).

**Standard practice.** Compare like devices under one calibration (P-4).

**Effect on conclusions.** The paper words the benefit as "might result" (Sect. VI p.8), and neither the abstract nor the viability statement rests on it; removing "as supported by" leaves every conclusion standing.

**Strongest reading.** This device has added noise of order one photon.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sect. VI, Fig. 8; C-005
- **Would settle it:** noise of a resonator-matched twin on the same setup.
- **Summary:** No comparison supports a noise reduction.

### G-04: A viable alternative to conventional phase matching

**Claim (verbatim).** "We envision this technique as a viable alternative to conventional phase-matching approaches." (Abstract)

**Internal evidence.** One device, mean gain about 10.5 dB with narrow peaks to 30 dB, at a flux of about 6 Φ0 where the fit of D-01 is weakest; no compression power, saturation or reverse-isolation data; no designed field profile.

**Literature.** Published alternatives report about 20 dB (1 GHz bandwidth) from 3WM with dispersion engineering [C-005] and more than 15 dB from reversed Kerr 4WM with up to about 5 GHz combined bandwidth at one pump frequency and a tunable range above 10 GHz [C-002].

**Alternatives.** Periodic poling of the nonlinearity on chip [C-001] would set domain lengths by design.

**Standard practice.** Gain, bandwidth, ripple, compression and noise against a benchmark (P-8, P-12).

**Strongest reading.** It is a route worth investigating that gave about 10 dB in one device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 8; C-002; C-005
- **Would settle it:** a chip and coil designed for a chosen profile that reaches the predicted gain, with ripple and compression measured.
- **Summary:** Proof of gain in one device; viability against alternatives is not shown.

## Group G summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
