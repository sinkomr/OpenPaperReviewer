# Phase 3: Group C, Continuous detection

### C-01: photon clicks seen as jumps

**Claim (verbatim).** "Photon “clicks” are revealed as quantum jumps in the continuously monitored dark state." (Abstract)

**Internal evidence.** Fig. 3b shows telegraph events above threshold; Fig. 3c shows the rate rising from 1.3 to about 5.9 kHz over 10 kHz of flux.

**Alternatives.** Noise or readout-induced jumps would not scale with the input photon flux.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Summary:** Jumps are seen and their rate rises linearly with photon flux.

### C-02: continuous efficiency 0.47, dark 1.3 kHz

**Claim (verbatim).** "We extract a detection efficiency ηcont = 0.47 from the slope and a dark count rate Γcont dark = 1.3 kHz from the y-axis intercept." (Sec. II C, p. 4; Fig. 3c)

**Internal evidence.** (5.9 − 1.3)/10 = 0.46 from the plot, agreeing with 0.47. The intercept agrees with the cyclic 1.38 kHz. Dead time at 6 kHz blocks about 10% of the time and is not corrected, which lowers rather than raises the slope.

**Alternatives.** False triggers depend on the threshold, but they enter the intercept, not the slope.

**Standard practice.** Uncertainty on flux calibration, fit uncertainty and the threshold choice (P-9, P-11).

**Strongest reading.** The claim as written, without stated precision.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Linear fit supports both values; no uncertainties or threshold study.

### C-03: 0.47 over 5 MHz bandwidth

**Claim (verbatim).** "a continuous detection efficiency of 0.47 over a 5 MHz instantaneous bandwidth" (Abstract)

**Internal evidence.** Fig. 7 is η_cyc. In continuous mode the readout tone broadens |s⟩ and shifts it by about 1 MHz at Γm/2π = 0.10 MHz (App. I slope times n̄ ≈ 1.3). Even in Fig. 7 the efficiency falls to half at the band edges, so 0.47 is a centre value.

**Alternatives.** Readout broadening would likely widen the band, but its height and centre could change.

**Strongest reading.** The continuous efficiency is 0.47 at the centre frequency; the cyclic response has a 5.4 MHz width.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. F, Fig. 7
- **Would settle it:** Measure η_cont against photon frequency at the operating readout power.
- **Summary:** The bandwidth was measured only in the cyclic sequence, without the continuous readout; 0.47 is at one frequency.

### C-04: 1 µs temporal resolution

**Claim (verbatim).** "with a 1 µs temporal resolution" (Abstract)

**Internal evidence.** The record is binned in 1 µs, then filtered with a five-tap kernel (25 taps at the two lowest Γm); App. E gives t_int = 5 µs. At Γm/2π = 0.10 MHz the model's fidelity for a 5 µs window is 0.79. No jitter or arrival-time measurement is shown.

**Alternatives.** Sharp filtered peaks could localise an edge better than the window length; only a timed-pulse measurement can show how well.

**Standard practice.** Timing jitter from a pulsed source.

**Strongest reading.** The record is sampled at 1 µs and clicks are identified with a filter several µs long.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II C, App. E
- **Would settle it:** Histogram click times against a sharply timed weak pulse.
- **Summary:** 1 µs is the storage bin; detection uses a filter and integration window of about 5 µs, and timing resolution is not measured.

### C-05: dead time 15 µs

**Claim (verbatim).** "we use the dwell time distribution of the |a⟩ state to estimate the dead time of the detector, which we find to be tdead = 15 µs" (Sec. II C, p. 4; App. H)

**Internal evidence.** Fig. 9 counts fall from about 350 to about 6 over 60 µs: τ ≈ 60/ln 60 = 15 µs (calculation). The record is at Γm/2π = 0.8 MHz, not 0.10 MHz where η_cont = 0.47. The dead time is the mean of an exponential, not a fixed blind interval. T1 = 18 µs shows the scale holds at weaker readout.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, App. H
- **Summary:** Exponential dwell-time fit gives 15 µs, near T1; taken at a stronger readout than the efficiency.

### C-06: efficiency peaks at 0.10 MHz

**Claim (verbatim).** "The detection efficiency ηcont peaks at Γm /2π = 0.10 MHz." (Sec. II C, p. 5; Fig. 3d)

**Internal evidence.** Points read at (0.025, 0.22), (0.05, 0.34), (0.10, 0.47), (0.20, 0.44), (0.40, 0.40), (0.80, 0.32), (1.58, 0.23). The two lowest use a different filter, which does not move the maximum's high side.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Seven measured points peak at 0.10 MHz.

### C-07: decrease caused by dephasing

**Claim (verbatim).** "We attribute the decrease in efficiency to this dephasing, which suppresses the coherent component of photon absorption and hence the absorption efficiency." (Sec. II C, p. 5)

**Internal evidence.** App. I measures 2χs = 0.837 MHz per photon, so |s⟩ is shifted by about 1 MHz at n̄ = 1.3 and 17 MHz at n̄ = 20 (calculation). The paper does not say the drives were retuned. A measured 0.23 at the top power suggests they were, but it is not stated.

**Literature.** Photon shot noise dephases a dispersively coupled qubit [C-005, C-006].

**Alternatives.** Uncompensated ac-Stark detuning (not excluded in the text); readout-induced transitions of |a⟩ or |2−⟩ (not tested; the dwell time at 0.8 MHz is 15 µs against T1 = 18 µs).

**Standard practice.** Direct measurement of absorption with the readout on (P-6).

**Strongest reading.** Stronger readout lowers efficiency, and |s⟩ is measurably coupled to the readout resonator.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E, App. I; C-006
- **Would settle it:** Report pump and photon frequencies at each readout power, and η_cyc measured with the readout tone on.
- **Summary:** Readout backaction is a plausible cause, but drive retuning against the ac-Stark shift is not reported and other readout effects are not tested.

### C-08: model agrees without fit parameters

**Claim (verbatim).** "The model agrees well with the experimental data without any fit parameters." (Sec. II C, p. 5; Fig. 3d)

**Internal evidence.** Data/model ratios (calculation from Fig. 3d): 0.57 at 0.025, 0.75 at 0.05, 0.93 at 0.10, 0.92 at 0.20, 1.0 at 0.40, 1.2 at 0.80, 1.4 at 1.58 MHz. Re-evaluating Eqs. (9) and (10) from Table I reproduces the plotted curve (0.505 at 0.11, 0.27 at 0.8, 0.17 at 1.58). Eq. (7) gives the |s⟩ coherence an excess half width wφ/4, while App. I says |s⟩ is broadened about as much as |a⟩ (excess half width wφ). Putting wφ and 4wφ into Eq. (7) gives 0.11 at the operating point. A non-Hermitian Hamiltonian also counts dephased excitation as lost. A Lindblad calculation by this review with excess coherence decay wφ on |g⟩-|s⟩ gives η_cont 0.41 at 0.10 MHz and a similar shape (see Topic 4), so the two approximations largely offset.

**Strongest reading.** With independently measured inputs the model gives the position and approximate height of the maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Eqs. (7)-(10), App. I
- **Would settle it:** A master-equation model with dephasing and ac-Stark terms for |s⟩ and |2−⟩, compared over all seven points with error bars.
- **Summary:** Agreement holds near the peak only; elsewhere data and curve differ by 20 to 45%, and the dephasing terms are not consistent with App. I.

### C-09: η and Γφ from ac-Stark shift

**Claim (verbatim).** "We calibrate η and Γϕ independently using an ac-Stark shift measurement on the anti-symmetric mode (Appendix G)." (Sec. II C, p. 4)

**Internal evidence.** App. G extracts η from the SNR of the continuous detection records, using n̄ from the ac-Stark calibration.

**Strongest reading.** Γφ and n̄ are calibrated by the ac-Stark measurement and line shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: App. G
- **Would settle it:** Reword the sentence.
- **Summary:** Γφ comes from the ac-Stark calibration; η comes from the continuous records.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-08
- Registry changes made in this phase: none
