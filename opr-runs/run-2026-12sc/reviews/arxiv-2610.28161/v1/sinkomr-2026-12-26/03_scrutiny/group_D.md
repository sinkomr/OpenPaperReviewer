# Group D: Particle discrimination

### D-01: Peak ratio depends on particle type

**Claim (verbatim).** "neutron events exhibit smaller values, consistent with their reduced scintillation light output." (Sec. 5, p.15; Fig. 6a)

**Internal evidence.** Fig. 6a: ten neutron events at A/B 0.85–2.15 and ten e−/γ at 2.4–4.3. Neutron Efit is 170–240 mV; e−/γ Efit is 310–2100 mV. Every class difference is therefore also an energy and signal-to-noise difference.

**Literature.** None.

**Alternatives.** Energy dependence of A/B (the paper itself reports one for NaIce2); fit bias at low signal-to-noise, where priors weigh more; TES non-linearity for large pulses.

**Standard practice.** Compare at matched energy, state how events were drawn and how many fits failed to converge (P-12, P-17).

**Strongest reading.** In 20 selected events the fitted ratio does not overlap between NTD tags. The e−/γ points trend upward toward low Efit, which favours separation surviving, but no e−/γ event exists at neutron energies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** A/B for e−/γ events in the 170–240 mV window, or in matched energy bins with a larger sample.
- **Summary:** The classes separate in these 20 events but do not overlap in energy.

### D-02: Peak ratio scales with S

**Check.** In Fig. 6d, A/B ≈ 405·S/(1−S) for points read at S = 0.142, 0.16, 0.19 and 0.24: the two are one observable for NaIce2, not independent evidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The trend is visible; it is built into the model.

### D-03: S does not separate the classes

**Check.** e−/γ S ≈ 0.017–0.027, neutrons ≈ 0.004–0.021, with overlapping error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The S ranges overlap.

### D-04: NaIce2 outlier as discrimination

**Claim (verbatim).** "This pattern is consistent with the outlier being an 𝑒 − /𝛾 event among only neutron-induced events, which would imply that S can provide discrimination power" (Sec. 5, p.15; Fig. 6c–d)

**Internal evidence.** The NaIce2 data are untagged and their source and run conditions are not given. Reading the outlier as e−/γ requires all nine others to be nuclear recoils. Gamma events are common in such detectors.

**Authors' caveat.** The paper says more data are required (p.15), but Sec. 6 counts the outlier toward a demonstration, so the caveat does not lower the severity.

**Literature.** The NaIce2 pulses of [16] came from 241Am gamma calibration and background [C-001].

**Alternatives.** Carrier or TES hit, pile-up, a poorly converged fit, or an ordinary tail of the e−/γ distribution. The nine main points already span S = 0.142–0.192 with errors near 0.002–0.005, so spread well beyond the quoted errors is normal here (P-13).

**Standard practice.** A tagged sample or a neutron-versus-background comparison, which the paper itself says is required.

**Strongest reading.** One of ten NaIce2 events has an unusual fitted ratio.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6c–d, p.15
- **Would settle it:** Fits to NaIce2 neutron and background data sets with stated provenance.
- **Summary:** One untagged outlier with no stated reason why the other nine should be neutrons.

### D-05: Ratio falls with energy in NaIce2

**Claim (verbatim).** "We observe that the light-to-phonon ratio 𝐵𝐴max max decreases with increasing Efit (Fig. 6c)." (Sec. 5, p.15)

**Internal evidence.** Without the outlier, A/B falls from about 95 at Efit 10–11 mV to 67–79 at 16–17.5 mV, but one event at 14 mV has 96. Efit and S are computed from the same amplitudes (Efit = L/S), so fit noise anticorrelates them.

**Literature.** [33] discusses non-proportionality of room-temperature NaI(Tl) [C-007]; a COSINUS mK measurement of undoped NaI reported none at low energies [C-002].

**Alternatives.** Fit covariance; TES non-linearity; position dependence.

**Standard practice.** Correlation coefficient with uncertainty and a calibrated energy (P-2).

**Strongest reading.** A tentative trend, origin unknown, as the paper says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c; C-007; C-002
- **Would settle it:** Larger calibrated sample and the posterior covariance of Efit with S.
- **Summary:** A loose tendency in nine events; a fit correlation could produce it.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
