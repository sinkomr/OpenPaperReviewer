# Group B: Lifetimes and bandwidths

Values below "digitised" were read from the 600-dpi rendering of Fig. 1b (about ±0.02 in normalised current) and refitted.

### B-01: pulse and decay

**Check.** Fig. 1b shows a zero-bias pulse that rises in about 10 ps or less and decays over tens of picoseconds in both devices. The MoS2 trace is described adequately by one exponential plus baseline (rms about 0.02); the MoSe2 trace is noisy and less clearly single-exponential.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The traces show a picosecond rise and a decay over tens of picoseconds.

### B-02: 48.5 ps in MoS2/Au

**Claim (verbatim).** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface" (p. 4)

**Internal evidence.** No fit curve, fit function, window, baseline, deconvolution kernel or uncertainty is given. Fig. 2b replots the same MoS2 trace to 350 ps (the two digitised traces correlate at r = 0.99 after a 3.75 ps shift and share the same bumps) and shows it levelling at 0.115 of peak. With a constant of that size, an exponential fitted to the digitised Fig. 1b trace gives 53 ps. Other constants change the result: 47 ps at 0.15, 57 ps at 0.10, about 80 ps at 0. So 48.5 ps is consistent with the data if the plateau is treated as baseline, to roughly 10 to 15%.

**Literature.** Not applicable.

**Alternatives.** The decay may be a circuit time (A-01); that bears on what the number means, not on its value.

**Standard practice.** Report the model, baseline and uncertainty (P-2, P-6). This is a missing disclosure that the conclusions can absorb.

**Strongest reading.** As claimed, to about 15%, with the plateau subtracted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 2b
- **Summary:** About 50 ps follows from the trace if its late plateau is subtracted; no fit or uncertainty is reported.

### B-03: 14.2 ps in MoSe2/Ag

**Claim (verbatim).** "and 14.2 ps for MoSe2/Ag." (p. 4)

**Internal evidence.** The digitised trace gives 14 ps with a constant of 0.05 fitted from 3 ps. Constants of 0.05 to 0.10 and starts of 3 or 10 ps give about 10 to 25 ps: the trace falls fast to about 0.2 by 20 ps and then has a slow noisy tail, so one exponential is a coarse description. No fit or uncertainty is given. One device.

**Literature.** Not applicable.

**Alternatives.** As B-02.

**Standard practice.** As B-02 (P-2, P-6). An uncertainty of several picoseconds should be quoted.

**Strongest reading.** As claimed, as an initial decay time of order 10 to 20 ps, clearly shorter than in the MoS2 device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** The value is reproducible with a plausible baseline, though the trace only fixes it to about 10 to 25 ps.

### B-04: 3-dB bandwidths

**Claim (verbatim).** "translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively." (Abstract)

**Internal evidence.** In Fig. 1c the threshold line that fixes 4.4 and 7.5 GHz sits at 0.50 of the low-frequency current, not at 0.707. Half the current is -6 dB of electrical power. (It is 3 dB only in the "optical" convention, which the paper does not state.) A Fourier transform of the digitised MoS2 trace, over the plotted window with no baseline removed, crosses 0.50 at 4.4 GHz and 0.707 at 3.1 GHz; removing a constant of 0.1, as the lifetime requires, moves these to 5.4 and 3.7 GHz. For MoSe2 the same procedure gives 8.4 and 3.7 GHz; with a baseline of 0.1 removed the values change greatly. The bandwidths also do not follow from the lifetimes. For a single exponential, |H(f)| = 1/sqrt(1+(2πfτ)^2), so the 0.707 point is 1/(2πτ): 3.3 GHz for 48.5 ps and 11.2 GHz for 14.2 ps. The 0.50 point is sqrt(3)/(2πτ): 5.7 and 19 GHz. Under either definition the ratio should be 3.4; the paper's is 1.7.

**Literature.** Not applicable; this is arithmetic on the paper's numbers.

**Alternatives.** The FFT includes the finite window, the rise and the baseline, which explains why it need not match the fitted times.

**Standard practice.** State the definition and give bandwidth consistent with the fitted response (P-12, P-18).

**Strongest reading.** The Fourier magnitude of the plotted traces falls to half near 4.4 GHz (MoS2, reproduced) and near 7.5 GHz (MoSe2). Conventional 3-dB values are lower (about 3 to 4 GHz), depend on the baseline, and do not follow from the quoted lifetimes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1c; Abstract
- **Would settle it:** the FFT procedure, with bandwidths quoted at 0.707 and compared with 1/(2πτ).
- **Summary:** The values are half-current (-6 dB) points, not conventional 3-dB ones, and do not follow from the lifetimes.

### B-05: cold-carrier diffusion time

**Check.** Einstein relation: D = μkT/q = 100 cm2/Vs × 0.0259 V = 2.6 cm2/s, so crossing 1 µm takes about L^2/(2D) = 2 ns. The paper's "hundreds of picoseconds" holds as a lower bound for sub-micron to micron distances and understates the time at 1 µm and lower mobility, which does not weaken its argument. This assumes non-degenerate carriers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cold-carrier diffusion over micrometres is indeed far slower than the observed decay.

### B-06: speed demonstrates hot-carrier transport

**Claim (verbatim).** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport" (p. 4)

**Internal evidence.** Only the speed is offered.

**Literature.** Fast photocurrent in TMD devices does not require hot-carrier transport. Monolayer MoS2 photodetectors show 3 to 5 ps and 80 to 110 ps response times set by carrier capture at defects [C-003]. WSe2 heterostructures reach 5.5 ps, set by drift out of a nanometre-thick layer and an interface step of 3 to 5 ps [C-005]. The cited [14] was not found.

**Alternatives.** Short carrier lifetime (recombination or trapping), a short drift path at a junction field, a circuit time.

**Standard practice.** A speed alone does not identify a mechanism (P-5, P-7).

**Strongest reading.** The response is much faster than cold-carrier transit across micrometres.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003; C-005; paper: p. 4
- **Would settle it:** a measurement that separates hot-carrier transport from recombination-limited and circuit-limited response.
- **Summary:** Several ordinary processes give gigahertz response, so speed does not show the mechanism.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
