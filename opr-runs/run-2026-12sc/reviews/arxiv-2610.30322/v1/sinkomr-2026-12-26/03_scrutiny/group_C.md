# Group C: Hybrid modes

### C-01: Magnon degenerate with the resonator at −1.3021 kOe

**Claim (verbatim).** "we set the magnetic field such that the magnon is degenerate with the resonator mode" (p. 5)

**Internal evidence.** The bare resonator is at 4.341 GHz (Fig. 1b, flat away from the crossing; Fig. 2, H = 0: 4.3414 GHz) and 2g = 17.6 MHz. At degeneracy two coupled oscillators give modes at f_r ± g = 4.332 and 4.350 GHz. The measured modes in Fig. 3a are about 4.3215 and 4.344 GHz (± 0.001). The VNA trace in Fig. 4a, at the same nominal field, peaks at about 4.3243 and 4.3457 GHz, which gives a smaller detuning (about −11 MHz, lower-mode photon weight 0.23) but not degeneracy. Their midpoint, 4.3328 GHz, is 8 MHz below f_r. From the trace of the coupled-mode matrix, f_m = f+ + f− − f_r = 4.3245 GHz, so Δ = f_m − f_r = −16.5 MHz (± 1.5). The predicted splitting √(Δ² + (2g)²) = √(272 + 310) MHz = 24 MHz agrees with the measured 22.5 MHz within the reading error. The photon weight of the lower mode is ½(1 − |Δ|/splitting) = ½(1 − 16.5/24.1) = 0.16. Using only g and the splitting, |Δ| = √(22.5² − 17.6²) = 14 MHz and the weight is 0.19. The Fig. 3 caption says the field "is close to the magnon–photon degeneracy condition", while the text says the two are degenerate. The much weaker lower mode (Figs. 3a, 4a) and its smaller pull (about 1 MHz in Fig. 3d against 7 MHz in Fig. 3c) fit this.

**Literature.** Textbook coupled-oscillator relations; no source needed.

**Alternatives.** The bare resonator or g may differ between the Fig. 1b sweep and the Fig. 3 run (field history, cooldown). Fig. 1b has its minimum gap at about −1.300 kOe, next to the Fig. 3 field, so the field calibration or the resonator differs by some amount between the runs. The paper reports no such change. The paper attributes the amplitude contrast to background interference, which would not move the midpoint by 8 MHz.

**Standard practice.** Fit both branches at the working field or show the Fig. 1b cut at −1.3021 kOe (P-13).

**Strongest reading.** The field is inside the anticrossing region, with the lower mode mostly magnon (photon weight about 0.16 to 0.23) and the upper mostly photon. The caption already says "close to", and the Conclusions say only "at the anticrossing region"; the 3.4 dB gain, the 20 MHz shift and strong coupling stand with a detuned magnon, so the correction changes no conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 3a
- **Would settle it:** a VNA field sweep taken in the same run as Fig. 3, with the −1.3021 kOe cut marked.
- **Summary:** The paper's mode frequencies, bare resonator frequency and g place the magnon about 11–16 MHz below the resonator.

### C-02: Pumping one hybrid mode pulls both

**Check.** Fig. 3a shows both branches pulled when the pump crosses either one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both branches shift at each crossing.

### C-03: 3.4 dB in the lower hybrid mode

**Claim (verbatim).** "The maximum of the probe amplitude for the mixing condition is higher than the maximum of the probe amplitude for the no mixing condition by 3.4 dB, which is the signature of parametric amplification." (p. 5)

**Internal evidence.** Fig. 3d and 3f: peaks near −91 (4.3197 GHz) and −94.2 dBm (4.3209 GHz). Traced from Fig. 3f, the pumped peak is also narrower (3 dB width about 1.8 against 3.0 MHz), and Fig. 3d A(II) shows an idler. At 4.3197 GHz itself the pumped trace is roughly 4 dB above the unpumped one.

**Literature.** As for B-02 [C-001].

**Alternatives.** A background tone can change a peak's height when the resonance moves. The shift here (1.2 MHz) is small against the width, and narrowing with an idler points to parametric gain. No uncertainty or repeat is given.

**Standard practice.** As for B-02 (P-10, P-2).

**Strongest reading.** The claim as written, as gain relative to the pump-off resonance.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A higher, narrower peak with an idler supports resonant parametric gain relative to pump-off.

### C-04: Interference explains the absence of gain in regime B

**Claim (verbatim).** "there is no clear gain for the maximum of the Pprobe amplitude [Figure 3(c), B(3)]. This may be attributed to the complex role of background interference" (p. 5–6)

**Internal evidence.** The absence of gain is shown (−84.5 against −84.3 dBm). The explanation is offered as one scenario.

**Literature.** None cited.

**Alternatives.** A large pull (7 MHz) with a Kerr-distorted line shape, a pump detuning that is not optimized, or the different photon weight (C-01). None is tested.

**Standard practice.** Measure the background off resonance and model it; scan pump frequency and power (P-5).

**Strongest reading.** No gain was seen at the one pumped setting shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** complex (amplitude and phase) transmission with the background fitted, and a pump scan.
- **Summary:** The interference account is a hedged, untested hypothesis.

### C-05: No 4WM signature when pump and probe are on different modes

**Claim (verbatim).** "For the regimes A' and B' where fpump and fprobe are at different hybrid modes, SA measurements do not show signatures of 4WM. This is mainly because the expected idler mode is off the resonance" (p. 6)

**Internal evidence.** The panels do not cover the idler. In A′ (pump 4.320, probe 4.333–4.350 GHz) the idler 2 fpump − fprobe lies at 4.290–4.307 GHz; the displayed SA range is about 4.333–4.350 GHz. In B′ (pump 4.340, probe 4.31–4.33) it lies at 4.350–4.370 GHz; the displayed range is about 4.315–4.330 GHz.

**Literature.** Not needed.

**Alternatives.** An idler may be present and simply not plotted.

**Standard practice.** Show the SA window that contains the idler, with the noise floor (P-4).

**Strongest reading.** No gain appears on the probe in A′ and B′. A weak idler off resonance is expected, but its absence is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 3e
- **Would settle it:** the same SA sweeps plotted over the idler frequencies.
- **Summary:** The plotted frequency windows exclude where the idler would appear.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
