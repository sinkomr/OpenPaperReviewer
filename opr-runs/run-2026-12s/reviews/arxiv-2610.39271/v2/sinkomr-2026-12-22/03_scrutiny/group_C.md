# Scrutiny, group C: Dynamic strain coupling

### C-01: Clamp localization of dynamic strain

**Claim (verbatim).** "we observe that dynamical strain localizes near the clamps of these resonators under static strain" (Abstract)

**Internal evidence.** Under one drive, both clamps show Δν_pp of 126-132 GHz and the centre 15 GHz (Fig. 3a). Across stress, clamp g exceeds centre g (Fig. 3b). The centre SiVs act as the comparison.

**Literature.** The boundary layer is established [C-004].

**Alternatives.** Different emitter orientations at different spots could give a factor of a few, not the consistent factor at both clamps.

**Standard practice.** The exponential profile itself is not mapped; only two positions are sampled.

**Strongest reading.** Dynamic strain per displacement is much larger near the clamps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-004
- **Summary:** Clamp modulation far exceeds centre modulation under the same drive.

### C-02: Ten-fold clamp over centre

**Claim (verbatim).** "SiVs at the clamp show ten-fold improvement of gorbit over those at the center" (p. 4; Fig. 3b)

**Internal evidence.** From Fig. 3b: near 190-210 MPa clamp 2.2-3.4 kHz against centre 0.26-0.42 kHz (5-13); near 320-395 MPa clamp 3.0-3.5 against 0.26 at 335 MPa (about 12). The Fig. 3a values give 3.3/0.38 = 8.7. g = (Δν_pp/2)(x_zpf/q) reproduces 3.3 kHz with 66 GHz, 27 fm and 535 nm.

**Literature.** No external source needed.

**Alternatives.** Orientation assignment of the emitters is not resolved, which adds scatter.

**Standard practice.** No uncertainties on points; number of devices not stated.

**Strongest reading.** About one order of magnitude at stresses above roughly 200 MPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Read values give ratios of about 5-13, about ten at high stress.

### C-03: Ten-fold enhancement from static strain

**Claim (verbatim).** "we show that static strain not only enables ten-fold enhancement in coupling rates" (p. 5, discussion)

**Internal evidence.** The paper states the baseline: the Fig. 3 caption says static stress enhances clamp coupling "tenfold compared to those at the center", and p. 4 says the same. Fig. 3b gives about that at high stress. Over the measured 68-395 MPa the clamp g itself rises only about 3-3.5-fold (0.93-1.1 to 3.2-3.5 kHz).

**Literature.** Not applicable.

**Alternatives.** A zero-stress clamp is not measured; read as a gain over an untensioned clamp, the factor would be untested.

**Standard practice.** Restating the baseline in the discussion would help.

**Strongest reading.** Tension makes clamp SiVs couple about ten times more strongly than centre SiVs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Note:** The discussion sentence omits the baseline (clamp against centre).
- **Summary:** Ten-fold holds against the centre, the baseline the Fig. 3 caption states; the clamp rate alone rises about 3.5-fold over the measured stresses.

### C-04: Theory agreement validates correction

**Claim (verbatim).** "The close agreement between the theoretically predicted values and our measurements further validates the correction of SiV strain sensitivity" (p. 4; Fig. 3b)

**Internal evidence.** The bands span a factor of about 2.7. The clamp strain carries exp(−x0/ℓ) (SI H) and x0 is not stated; with ℓ ≈ 3 µm, a 3 µm change in x0 changes the prediction by e. Centre values do not depend on x0: they lie at or above the upper edge of the band, and a band 2.8 times higher (unscaled values) would lie mostly above them.

**Literature.** Not applicable.

**Alternatives.** An error in x0, z0 (A-08) or orientation assignment could offset the scale factor at the clamps.

**Standard practice.** A validation needs independently fixed inputs.

**Strongest reading.** The centre data favour a susceptibility below the literature value; the clamp data are consistent with it for the chosen x0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, SI H
- **Would settle it:** State x0 with its uncertainty and overlay the literature-value bands.
- **Summary:** Consistency with a broad band; the centre data favour a lower value, the clamp band rests on an unstated emitter offset.

### C-05: Dilution-like strain enhancement value

**Claim (verbatim).** "leading to a maximal dynamical strain enhancement factor around Dϵ = √12ϵ/kh, which is evaluated to be around 15 for the best device in this study" (SI H, p. 11)

**Internal evidence.** With ε = σ/1.05 TPa: at 320 MPa (highest Q point) ℓ = 3.6 µm, D_ε = L/πℓ = 18; at 395 MPa 20; at 500 MPa 22. A value of 15 corresponds to about 230 MPa.

**Literature.** The formula follows Ref. [8] [C-004].

**Alternatives.** 'Best device' may mean the highest-Q device near 230 MPa.

**Standard practice.** Not applicable.

**Strongest reading.** D_ε of order 15-22.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI H; C-004
- **Would settle it:** Name the device and its stress.
- **Summary:** The formula gives about 18-22 at the highest stresses reported.

### C-06: Non-ideal spectra from nonlinear modulation

**Claim (verbatim).** "This behavior explains some of the non-ideal modulation shape we observed in Fig. 3a" (p. 4)

**Internal evidence.** The right-clamp spectrum has a tall central peak where the single-tone fit has a minimum. A two-tone envelope (Fig. 4a) gives peaks at ±|A1 − A2| and no isolated single central peak of this kind unless A1 ≈ A2, which the text does not test. No fit of this spectrum is shown.

**Literature.** The paper cites Ref. [23] for amplitude modulation; it was not opened.

**Alternatives.** A second SiV with small modulation in the 3-5 SiV ensemble would give a central line; the centre panel also shows an extra line.

**Standard practice.** A fit of the Fig. 3a spectrum with the proposed model is needed.

**Strongest reading.** Combs occur in this device at large drive; their role in this spectrum is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. G.1
- **Would settle it:** Simultaneous interferometer record and PL spectrum, or a drive-off spectrum of the same spot and a two-tone fit.
- **Summary:** The comb was not recorded with that spectrum, and a second emitter is not excluded.

### C-07: Comb assisted by third mode

**Claim (verbatim).** "we find that the frequency comb formation is assisted by the nonlinear excitation of the third-order out-of-plane flexural mode that approaches the 1:3 frequency ratio under Duffing hardening" (SI G, p. 9)

**Internal evidence.** Fig. G.1 shows a comb spaced 21 kHz around 810 kHz but no third-mode frequency or response; the caption says the assistance is 'likely'.

**Literature.** The paper cites Refs. [24, 25] for the mechanism; they were not opened.

**Alternatives.** Parametric coupling to another mode or drive electronics could also modulate the envelope.

**Standard practice.** A spectrum near three times the drive frequency would test it.

**Strongest reading.** A comb is observed; its mechanism is proposed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. G.1
- **Would settle it:** Third-mode frequency and response spectrum under the same drive.
- **Summary:** No third-mode spectrum is shown.

### C-08: Two-tone ratios agree

**Claim (verbatim).** "yield consistent modulation ratios A2 /A1 inferred from optical interferometry signals measured 3-5 µm away from the clamping point" (p. 5; Fig. 4b)

**Internal evidence.** Fig. 4b points (i)-(iv) lie within their 2σ bars of equality; point (iii) spans about 0.32-1.0, so it constrains little. SI G reports Δχ² ≥ 86 in favour of the two-tone shape.

**Literature.** Not applicable.

**Alternatives.** Fit degeneracy at high A2/A1 explains the wide bar.

**Standard practice.** Fit details are brief.

**Strongest reading.** PL-derived ratios are consistent with interferometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** All points agree with the diagonal within the 2σ bars.

### C-09: SiVs as unique strain probes

**Claim (verbatim).** "SiVs can uniquely provide a direct strain probe at displacement nodes of acoustic devices" (p. 5)

**Internal evidence.** The data show a local strain readout near a clamp. No survey of other strain-sensitive probes is offered.

**Literature.** Other strain-sensing methods exist; none was opened here.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** SiVs give a local strain readout where displacement is small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** A comparison with other local strain probes, or removal of 'uniquely'.
- **Summary:** A local probe is demonstrated; uniqueness is asserted without comparison.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
