# Group C: Spectral diffusion and comparison with earlier work

### C-01: Feature undergoes diffusion

**Claim (verbatim).** "the highlighted TLS feature undergoes a diffusive process" (Sec. III.A, p. 4; Abstract ("spectral diffusion"))

**Internal evidence.** The only test of diffusion is an Ornstein–Uhlenbeck fit to the MSD. A two-state process with level spacing Δ, occupancies p, q and total rate k has MSD(τ) = 2Δ²pq(1−e^(−kτ)), the same functional form (calculation), so a good fit does not select diffusion. Fig. 2(b) shows the feature stepping abruptly between two main positions (near 4.815 and 4.825 GHz), with broad jitter about each. The PSD in Fig. S8(b) is Lorentzian-like, as both processes give.

**Literature.** Klimov et al. distinguish telegraphic from diffusive defects by their trajectories [C-001].

**Alternatives.** Switching among a few levels driven by one or two fluctuators; broadband jitter of a broad line.

**Standard practice.** Test the step-size distribution or compare a discrete-level model (P-18).

**Strongest reading.** The feature's frequency fluctuates by about 5 MHz r.m.s. with correlation time of tens of seconds.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. S8, Eq. (S.22)
- **Would settle it:** Fit an N-level hidden Markov model and a continuous OU model to the map and compare them.
- **Summary:** The mean-squared displacement cannot tell diffusion from jumps between levels, and jumps are visible.

### C-02: D ≈ 0.9 MHz² s⁻¹

**Claim (verbatim).** "spectral diffusion with diffusivity D ≈ 0.9 MHz2 s−1" (Abstract; p. 4; Eq. (S.23))

**Internal evidence.** D comes from a Viterbi track with penalty λ = 10 on a smoothed, median-subtracted map; the units of λ and of the signal are not given. In Fig. S8(a) the track runs flat along the window edge near −240 MHz for parts of the record. This review ran the same kind of tracker on the reconstructed Fig. 2(b) image (signal on its 10–20 kHz colour scale, 1 px smoothing): the fitted D was 2.7, 1.15, 0.96 and 0.56 MHz² s⁻¹ for λ = 0.15, 0.3, 0.4 and 0.8 kHz per MHz step, levelling only near 0.5 above that. The image is colour-clipped and the units may differ, so this shows the kind of sensitivity, not an error in 0.93. The time step for this data set is about 1.02 s.

**Literature.** Not comparable directly (C-04).

**Alternatives.** Tracking noise adds to short-lag MSD, penalty removes real motion; the fit has no offset term for noise. The OU slope is set mostly by lags of seconds to tens of seconds.

**Standard practice.** Validate the tracker on synthetic maps with known D and matched noise, or show a penalty plateau (P-4, P-9).

**Strongest reading.** D of order 1 MHz² s⁻¹ for this feature under the chosen tracker.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (S.19)–(S.24), Fig. S8
- **Would settle it:** Inject synthetic trajectories of known D into measured noise and recover them; report λ with units over two decades.
- **Summary:** D is the slope of one tracker output for one feature; its dependence on the tracker is only partly tested.

### C-03: D insensitive to analysis choices

**Claim (verbatim).** "the conclusion that this feature is a rapidly diffusing TLS is insensitive to reasonable analysis choices" (SM Sec. III)

**Internal evidence.** The 27-point grid gives D = 0.70–0.96 MHz² s⁻¹, as printed. It varies window width, smoothing and λ (5–20). It does not vary background subtraction, window position, tracker type or model, and does not show that the λ range spans the regime where the tracker changes behaviour. This review's reconstruction found strong λ dependence (C-02), with units that may not match.

**Literature.** None relied on.

**Alternatives.** Insensitivity could mean λ is negligible against the signal in that range.

**Standard practice.** Vary parameters until the output changes (P-9).

**Strongest reading.** D is stable over the grid tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Eq. (S.24)
- **Would settle it:** State the units of λ and extend the scan to where the track degrades.
- **Summary:** The grid varies the penalty only over a factor of four and omits the window position and tracker type.

### C-04: 3×10² times faster than conventional spectroscopy

**Claim (verbatim).** "These timescales are about 3 × 102 times faster than what is observed in conventional nonadaptive spectroscopy" (Abstract; pp. 4, 5)

**Internal evidence.** 0.93 MHz² s⁻¹ is the OU slope of one selected feature; the MSD levels off near 2Dτc ≈ 60 MHz² after about a minute.

**Literature.** Klimov et al. give σ(t) = 2D t^1/2 with D = 2.5 MHz h^−1/2 from 13 defects sampled every ~15 min [C-001]; Weeden et al. give D = 2.2 from eight defects at 20 min resolution [C-002]. Recomputed: σ² = 4D²t = 25 MHz² per hour, so MSD = 2D′t gives D′ = 12.5 MHz²/h = 3.5×10⁻³ MHz² s⁻¹, and 0.93/0.0035 = 270 (Weeden: 340). The unit conversion therefore reproduces 3×10². But those values describe ensemble motion at lags of 10³ s and above and cannot see a slope at 1 s; the present process saturates, so its displacement at one hour (~60 MHz²) is only a few times Klimov's 25 MHz². The abstract applies the factor to "these timescales", including the telegraphic one, for which no conventional value is computed.

**Alternatives.** The shown feature may have been chosen for being fast; how features were selected is not stated (P-14).

**Standard practice.** Compare like quantities at like lags, ideally on the same device with a slow protocol (P-19).

**Strongest reading.** This feature's short-lag D is about 300 times the hour-scale figure reported for other devices; it is not a measured speed-up of TLS dynamics in general.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; C-001; C-002
- **Would settle it:** Measure the same defect with 15 min sampling, or downsample the present data and show what a conventional protocol would infer.
- **Summary:** The ratio compares a short-lag slope of one feature with hour-scale ensemble spreads.

### C-05: Earlier sampling: tens of minutes

**Claim (verbatim).** "previous transmon TLS and coherence-tracking experiments [9, 28, 30] typically used sampling intervals of tens of minutes, approximately two orders of magnitude longer than ours" (Sec. III.A, p. 4)

**Internal evidence.** The arithmetic does not agree: tens of minutes (600–3000 s) over 0.78 s is a factor of about 800–4000, about three orders, not two.

**Literature.** Schlör et al. state a time resolution of 10 s over a 19 h record, report telegraph-like switching and relate frequency fluctuations on the order of seconds to relaxation and dephasing [C-003]; their qubit was fixed-frequency. Klimov used about 15 min per spectrum [C-001] and Carroll about 20 min per spectral sweep [C-004], so the statement holds for those two.

**Alternatives.** The authors may have meant frequency-resolved data only; the sentence names "TLS and coherence-tracking experiments" and cites [9].

**Standard practice.** Check each cited interval (P-13).

**Strongest reading.** Earlier frequency-resolved transmon maps [28, 30] used intervals of roughly 15–20 min. The novelty rests on frequency resolution (Sec. I), so it survives the correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; paper: p. 4
- **Would settle it:** Correct the sentence for [9] and the factor.
- **Summary:** Ref. [9] sampled every 10 s, not every tens of minutes; the sentence needs correcting.

### C-06: Conventional spectroscopy needs hours

**Claim (verbatim).** "conventional nonadaptive spectroscopy, which typically requires hours of measurement time" (Abstract)

**Internal evidence.** Asserted in the abstract.

**Literature.** Klimov et al.: a spectroscopic T1 trace across 400 MHz in about 15 minutes, data sets of many hours [C-001]; Weeden et al.: 20 min per scan over 24 h [C-002].

**Alternatives.** None.

**Standard practice.** State per-scan time.

**Strongest reading.** Conventional spectroscopy takes tens of minutes per spectrum and hours to follow dynamics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Reword to per-spectrum time.
- **Summary:** A single earlier 400 MHz spectrum took about 15 minutes; hours is the length of a data set.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
