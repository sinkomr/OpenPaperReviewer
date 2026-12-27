# Group C: Spatial and bias dependence

### C-01: Lifetime ≈44.6 ps across positions

**Check.** Fig. 2c inset shows lifetimes of ≈40–48 ps (read, ±2 ps) with a dashed 44.6 ps line across −6 to +6 µm, both on Au and on MoS2; no error bars. The value agrees with the 48.5 ps of Fig. 1b to within the apparent scatter of the points. Taken as a statement about the plotted decay constants it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2c inset shows a near-constant ≈44 ps across positions.

### C-02: Invariance shows no transit dependence

**Claim (verbatim).** "this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit" (p. 6)

**Internal evidence.** The decay constant is the same for excitation on the MoS2 (to +6 µm) and on the Au electrode (to −6 µm; Fig. 2c inset). The peak current is ≈100 pA at −4 µm (Au side) and ≈15 pA at +4 µm (MoS2 side) (Fig. 2d). Light at 680 nm is absorbed within a few tens of nm in 200 nm Au, so a current from Au excitation cannot come from carriers excited in the TMDC. A time constant that is the same on both sides of the interface, in a signal that exists on the metal, is what a time constant of the electrode/readout/thermal system would produce, and it is not specific to TMDC carrier transport. Further, transport from a distance x by diffusion or drift would produce a delayed arrival; the peak delay vs position, which would test this directly, is not given (Fig. 2c shows the traces overlay approximately). Fig. 2d also contradicts a simple picture: the Au-side signal is non-monotonic (98 at −4 µm, 68 at −3 µm) and large.

**Literature.** [5] is a phonon-limited mobility calculation; it does not bear on this test.

**Alternatives.** Heating of the Au electrode with PTE or a thermal readout; line response; substrate heating. Nothing in the paper excludes these.

**Standard practice.** Separate arrival time and decay time vs position; run a metal-only control (P-4, P-5).

**Strongest reading.** The decay constant of the zero-bias photocurrent does not depend on where the spot is, for ±6 µm; this rules out a decay set by the transit time from the spot to the contact over that range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-01
- **Basis:** paper: Fig. 2c inset, 2d
- **Would settle it:** rise-time/peak-delay vs position and a metal-only illumination control.
- **Summary:** Invariance rules out transit-limited decay but equally fits a circuit or thermal time constant; Au-side signal is unexplained.

### C-03: Exponential fall-off of peak current

**Check.** Fig. 2d (MoS2 side, ±8 pA): 235, 225, 165, 35, 15, 15, 0 pA at 0–6 µm. This is a plateau to ≈2 µm and a drop by a factor 5 between 2 and 3 µm, not an exponential (a pure exponential from 235 to 35 over 3 µm would give 165 pA at ≈0.6 µm). The 1/e length near 2–3 µm is ≈1.5 µm. The text omits the Au-side signal, which is comparable (180–200 pA at −1 to −2 µm).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** a semilog plot with fits, including the Au side.
- **Summary:** The signal falls with distance but is not exponential, and the Au side is omitted.

### C-04: Fast component is bias immune

**Claim (verbatim).** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias" (p. 6; Fig. 3c–f)

**Internal evidence.** Fig. 3e shows Ifast between 150 and 168 pA for −1 to +1 V (a ±5% scatter with a slight upward trend, read ±3 pA), with a constant fit at ≈157 pA; this supports amplitude immunity for one device. Polarity: the fast component is positive at both signs (Fig. 3a,c). Lifetime: no panel shows the lifetime vs bias. The caption of 3e says "response time", the axis plots current, so the lifetime claim has no plot. Internal consistencies: the fast peak at −0.3 V is ≈128 pA in 3c but ≈155 pA from 3e (difference ≈27 pA, 5× the reading uncertainty); the slow amplitude is ≈90 pA in 3a and ≈145 pA from 3f at 0.3 V. The two-component fits in 3a, c have visible systematic deviations (data above the fit between 50 and 150 ps in 3a), and bias is limited to ±1 V on one device; a Schottky device was not biased.

**Literature.** None needed.

**Alternatives.** A bias-independent PTE current (the authors' own label "PTE Current", Fig. 3e) is what this is; bias immunity is expected for a thermoelectric signal and says little about "hot-carrier super-diffusion".

**Standard practice.** Plot the fitted lifetime vs bias with uncertainty; show the same for several devices (P-14, P-17).

**Strongest reading.** In one MoS2/Au device the amplitude and sign of the fast component are bias independent to ±5% (±1 V); lifetime is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c,e,f and captions
- **Would settle it:** the fitted fast lifetime vs bias with uncertainties, and a consistent fit table.
- **Summary:** Amplitude and sign are bias independent in one device; lifetime vs bias is not shown, and panels disagree by ≈25 pA.

### C-05: Slow component is photoconductive

**Check.** Fig. 3f shows a linear trend (≈ −510 to +455 pA, slope ≈480 pA/V) odd in bias; that the slow part is bias-driven drift-like photoconductive current is a standard, plain reading. The amplitude disagreement with 3a/c (Q-7) does not change linearity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3f is linear and odd in bias, as drift photoconduction is.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
