# Group D: Band reconstruction

### D-01: structure hidden from Y-factor analysis

**Claim (verbatim).** "This allows us to resolve spectral structure in the extracted noise, including standing waves, weak resonances, and frequency-dependent optical-coupling effects that would otherwise be hidden in a Y-factor analysis." (Sec. I)

**Internal evidence.** Hot/cold spectra give a Y factor in every IF bin, so a Y-factor analysis is equally frequency-resolved. In Fig. 6a the unsmoothed Tnoise trace shows at least as much structure as the unsmoothed TRF trace. No feature is shown that appears in TRF and not in the noise temperature, and none is identified as a resonance or coupling effect.

**Literature.** [C-007] reports frequency-resolved window results from Y-factor measurements.

**Alternatives.** Removing the IF and mixer-output term could in principle make optical ripple easier to see; this is not shown.

**Standard practice.** Show the two analyses side by side and name a feature (P-12).

**Strongest reading.** The extraction is frequency-resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-007
- **Would settle it:** A named optical feature visible in TRF and absent from the per-bin Y-factor noise temperature.
- **Summary:** Per-bin Y-factor data are equally resolved and show as much structure.

### D-02: closure rms

**Check.** The thirteen points read from Fig. 6b give an rms of 4.0 K, matching 4.1 K. The closure C itself is not defined by an equation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the figure.

### D-03: largest closure deviation

**Claim (verbatim).** "with the largest deviation occurring near an LO frequency of 325 GHz, where C ≃ −9.7 K" (Sec. II-D)

**Internal evidence.** The point at 325 GHz in Fig. 6b, rendered at 600 dpi, sits at -9.3 ± 0.1 K. The quoted uncertainty, 0.26 K, is smaller than the 0.4 K difference and much smaller than the scatter between tunings.

**Literature.** Not needed.

**Alternatives.** Text and figure from different processing runs.

**Standard practice.** Internal consistency (P-14).

**Strongest reading.** The largest deviation is at 325 GHz, about -9 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** The tabulated closure values.
- **Summary:** Fig. 6b shows -9.3 K, not -9.7 K.

### D-04: origin of the closure failure

**Claim (verbatim).** "This is consistent with an additional tuning-dependent contribution, such as LO AM noise, residual standing-wave effects, or other pump-dependent receiver fluctuations." (Sec. II-D)

**Internal evidence.** Non-zero closure shows that the data do not fit a single sky spectrum under Eq. 10. Unequal sideband gains also break Eq. 10; the conclusion says equal gains "may not hold", but this list omits it. None of the causes is tested.

**Literature.** Not needed.

**Alternatives.** Sideband imbalance; drift over the 90 min set.

**Standard practice.** Measure the sideband ratio or bound its effect (P-24).

**Strongest reading.** A tuning-dependent contribution or a failure of the equal-sideband model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** D-02
- **Basis:** paper: Eq. 10, Fig. 6b, Sec. III
- **Would settle it:** A sideband-ratio measurement, or repeating one tuning at the start and end of the set.
- **Summary:** Sideband imbalance and drift are also consistent and untested.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
