# Group C: Spectra

### C-01: Broadening at low field

**Claim (verbatim).** "even at these “low” field strengths, the measured THz photocurrent spectrum (cyan solid line) is already highly nonlinear, i.e., significantly broader than the fundamental drive spectrum" (§3 p.7; Fig. 2e)

**Internal evidence.** The 0.39 spectrum extends to about 3 THz, well beyond the dashed drive spectrum. But that trace is dominated by a narrow negative feature about 0.3 ps wide, on a normalization that divides by a small negative current; attribution to coherent multiphoton polarization is not tested.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** The τ-spectrum at 0.39 is broader than the drive autocorrelation spectrum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** Unnormalized spectra with noise floor and an incoherent-nonlinearity model.
- **Summary:** Spectrum is broader than the drive; its coherent interband origin is not shown.

### C-02: Weight accumulates at odd harmonics

**Claim (verbatim).** "This non-perturbative interaction forces a dramatic redistribution of spectral weight, causing discrete features to accumulate near the high odd-order harmonics of the fundamental center frequency" (§3 p.7; Fig. 2a)

**Internal evidence.** At 1.0 there are broad bumps near 1.5 and 2.9 THz. They do not strengthen steadily with field, and the drive spectrum and waveform change between settings (Fig. 2 dashed lines; Fig. 2f inset). A minimum near 1.15 THz recurs at several fields and at all D (Fig. 3c), so peaks between minima may be shaped by a fixed transfer function.

**Literature.** No outside source needed.

**Alternatives.** Antenna or contact-circuit response, reflections, window and normalization effects: none excluded.

**Standard practice.** P-6, P-15: Fourier processing is not described.

**Strongest reading.** At high field there are broad spectral bumps above the drive band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–f, Fig. 3c
- **Would settle it:** Fixed waveform with attenuators, a measured circuit response, and processing details.
- **Summary:** Odd-harmonic buildup is not separated from waveform changes and fixed spectral notches.

### C-03: Comb up to the 13th order

**Claim (verbatim).** "the intense driving configuration reveals a striking, high-contrast comb of peaks resolving at least 9 ω0 ((9ω0 ≈ 5.2 THz)) and remains trackable up to the 13th order (≈ 7.5 THz) before meeting the experimental noise floor" (§3 p.7; Fig. 2f)

**Internal evidence.** Above about 4.5 THz the blue curve is a forest of narrow peaks spaced about 0.3–0.5 THz, not 1.2 THz, with some as strong between the red lines (≈4.85, 7.5 THz) as on them. The 0.39 curve has comparable spikes. No noise floor is drawn or measured. Fig. 2f values match the square of the Fig. 2a amplitudes (1.5 THz: (9/30)²≈0.09), so the axis appears to be power, and 10⁻³–10⁻⁴ corresponds to the ≈1–3% residual seen in Fig. 2a at 5–6 THz. 13×0.59 = 7.7 THz.

**Literature.** No outside source needed.

**Alternatives.** Noise in the delay trace; reflections.

**Standard practice.** P-15 not met.

**Strongest reading.** Broad features appear near 1.5, 3 and possibly 4 THz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2f
- **Would settle it:** Spectra of delay traces taken with one arm blocked and repeated scans, to set the floor at each frequency.
- **Summary:** Peaks above about 5 THz are not distinguishable from noise; no noise floor is shown.

### C-04: Comb requires very high-order conductivities

**Claim (verbatim).** "Manifesting such an extended, broadband harmonic sequence requires the system to access extreme electronic correlations governed by high-order nonlinear conductivities (σ (n) ) (n = 3, 5, 7, 9, 11 . . . )" (§3 p.7)

**Internal evidence.** The sequence it explains is not established (C-03). A sharp nonlinear f(E1+E2) also produces fine structure in τ without any measurement of σ(n) order by order; no power-law scaling of any peak with field is shown.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** The response is beyond second order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3
- **Would settle it:** Field scaling of each peak.
- **Summary:** No order-by-order field scaling is shown and the sequence itself is unestablished.

### C-05: Multi-quantum coherences along τ

**Claim (verbatim).** "these features are most rigorously interpreted as multi-quantum coherences along the coherent control axis by varying the interpulse delay coordinate (τ )" (§3 p.7)

**Internal evidence.** Only one delay axis and a time-integrated current exist; there is no t axis, so pathways cannot be resolved. Spectral weight along τ at n ω0 is expected from any n-th order nonlinearity, including incoherent ones acting on the summed field at short delay.

**Literature.** Ref. [13] reviews two-time field-detected spectroscopy; only the preprint abstract was read [C-007].

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-7.

**Strongest reading.** Fourier structure of a nonlinear two-pulse correlation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3; C-007
- **Would settle it:** Persistence of the structure for non-overlapping pulses, or phase-resolved separation of pathways.
- **Summary:** A single-delay integrated current cannot identify multi-quantum coherences.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
