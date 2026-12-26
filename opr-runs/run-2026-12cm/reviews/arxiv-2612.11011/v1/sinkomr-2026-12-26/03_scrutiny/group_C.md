# Phase 3: Group C, Phase extraction and measured phase

### C-01: Drift subtraction isolates the dot phase

**Claim (verbatim).** "To isolate the phase evolution associated with the dot, we subtract the linear background drift ϕ0 (VDR ), using the slope measured on the low-VDR side of the valley as a reference." (p. 4)

**Internal evidence.** Re-implementing the pipeline on the deposited data [C-008] reproduces Fig. 3h (end-to-end totals 0.06, 0.40, 1.11, 1.86, 1.87, 2.15π). The same pipeline with the line fitted to the last 15 points (high-VDR side) gives 0.75, 0.35, 0.09, 0.46, 0.47, 0.58π. Low-side slopes are −0.019, −0.025, −0.035, −0.043, −0.047, −0.039π/mV; high-side slopes are −0.030, −0.024, −0.018, −0.022, −0.026, −0.015π/mV.

**Literature.** The companion paper removes a gate-induced slope in the same way [C-001]; that does not test linearity or equality on the two sides.

**Alternatives.** Dot-phase tails do not explain the difference: Eqs. S3 and S6 with Γ = 300–350 µeV and ΓR rising with VDR give window slopes that differ by at most 0.005 π/mV, with the sign opposite to the measured one for ratios above 0.3 (rough check of Phase 7). A drift slope that varies with VDR produces an apparent accumulated phase of (slope difference) × window: 0.017 π/mV × 66 mV ≈ 1.1π for the third configuration. Nothing in the paper excludes this. In curve a, where no dot phase is expected, the two sides already differ by 0.011 π/mV.

**Standard practice.** The background is normally measured separately or shown to be the same on both sides (P-8). Neither is done, and no uncertainty is given.

**Strongest reading.** The low side is where the right barrier is most closed; that choice gives a flat curve a, while the high-side fit makes curves e and f fall before the valley, which Eq. 1 does not predict above ratio 1. It is the more plausible of two backgrounds, not a demonstrated one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3g; C-008
- **Would settle it:** The drift measured independently over the same window (dot deep in a blockaded region, or decoupled, at each configuration), or a joint fit of drift plus model with its uncertainty.
- **Summary:** The drift slope differs between the two sides, and the choice changes the totals by up to 1.6π.

### C-02: No shift at small ratio

**Claim (verbatim).** "For small asymmetry ratio (curve a), no phase shift is observed" (p. 4, Fig. 3h)

**Internal evidence.** With the low-side fit the total is 0.06π. With the high-side fit it is 0.75π; within ±10 mV it is 0.13 and 0.33π respectively.

**Literature.** No outside source needed.

**Alternatives.** The flatness follows partly from how the drift line is chosen.

**Standard practice.** A null control should not depend on a free analysis choice (P-3).

**Strongest reading.** No step larger than about 0.3π appears inside the valley.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3g,h; C-008
- **Would settle it:** The same independent drift measurement as for C-01.
- **Summary:** Null within ±10 mV to about 0.3π; over the full window it depends on the drift fit.

### C-03: Progressive growth from 0 to 2π

**Claim (verbatim).** "with an overall change that increases progressively from 0 to 2π when the asymmetry ratio increases" (p. 4)

**Internal evidence.** Change within ±10 mV for the six configurations: low-side fit 0.13, 0.28, 0.79, 1.13, 1.24, 1.76π; high-side fit 0.33, 0.26, 0.47, 0.70, 0.85, 1.30π. 'Linear' is a fair description of configurations c–e inside the valley.

**Literature.** No outside source needed.

**Alternatives.** A drift that steepens or flattens across the scan changes the magnitudes (C-01).

**Standard practice.** A quantitative trend needs uncertainties (P-2).

**Strongest reading.** From ratio about 0.7 upward an extra fringe phase develops across the valley and grows with the ratio, up to order π or more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3h; C-008
- **Would settle it:** Totals with uncertainties from an independent drift measurement.
- **Summary:** A valley feature grows with asymmetry; the end values 0 to 2π are not fixed by the data.

### C-04: Two steps of π at ratio 3

**Claim (verbatim).** "for a large ratio around 3, the phase shift increases in two steps of π instead of the previous linear behavior." (p. 4, Fig. 3h)

**Internal evidence.** The raw phase of configuration f jumps by +0.80π between neighbouring VDR points (1 mV) at −8 mV; no other curve has a step above 0.21π. Taking the other branch (−1.20π) changes the total from 2.15π to 0.15π. The second rise near +8 mV is about 0.5π over a few mV.

**Literature.** No outside source needed.

**Alternatives.** The fringe amplitude falls to 0.06 (FFT units; typically 0.5–0.8 away from the jump, noise floor 0.015) at the sample before the jump, so the phase there is poorly defined. Unwrapping takes the branch below π.

**Standard practice.** An ambiguous jump is normally flagged (P-10).

**Strongest reading.** The jump sits near the expected charge resonance, and Eq. 1 predicts a rise there, which favours the +0.8π branch. The data alone do not fix it, and the 2π total at ratio 3 depends on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3f,g; C-008
- **Would settle it:** Finer VDR steps through the jump, or the complex Fourier amplitude tracked in the plane to fix the winding direction.
- **Summary:** The first step is one +0.80π jump where the fringe amplitude nearly vanishes; the model favours that sense but the data do not fix it.

### C-05: Shape predicted at U/Γ = 6

**Claim (verbatim).** "This shape is predicted by the model in Fig. 2(a) plotted for U/Γ = 6." (p. 4)

**Internal evidence.** Fig. 2a at ratio 3 has two steps. The paper's numbers give U/Γ ≈ 1 (A-07); Fig. 4 then shows that the conductance value of Γ does not reproduce the phase, which the paper states.

**Literature.** No outside source needed.

**Alternatives.** Resemblance at a parameter value six times off does not select the model.

**Standard practice.** Comparison at measured parameters (P-11).

**Strongest reading.** The shape is qualitatively like the large-U/Γ curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. S3c
- **Would settle it:** The model at the measured U and Γ overlaid on curve f.
- **Summary:** The curve resembles it, but the device has U/Γ near 1.

### C-06: Limits reproduced by measurement

**Claim (verbatim).** "Measurements performed for coupling ratios ΓR /ΓL between 0.15 and 3 reproduce these two limiting values." (Abstract)

**Internal evidence.** With the authors' choices the extremes are 0.04 and 1.9π (Fig. 4a). These are accumulated over about ±34 mV, although the Kondo valley is marked as ±10 mV (Fig. 3). Fitting the drift on the other side gives 0.75 and 0.58π; the other branch of the jump in f gives 0.15π for ratio 3.

**Literature.** No outside source needed.

**Alternatives.** Drift non-linearity (C-01) and unwrapping (C-04).

**Standard practice.** One run per configuration and no uncertainty (P-7, P-2).

**Strongest reading.** A window wider than the marked ±10 mV is needed to include both charge resonances, and the model limits do not depend on U/Γ. Under the stated analysis the two extreme configurations differ by an accumulated phase near 2π; the data qualitatively show a much larger valley feature at ratio 3 than at 0.15.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 4a; C-008
- **Would settle it:** Independent drift calibration and resolved unwrapping, then totals with uncertainties.
- **Summary:** Reproduced with one drift choice and one unwrapping branch; neither is independently established.

### C-07: Plotted totals of Fig. 4a

**Claim (verbatim).** "Red dots: measurements from Fig. 3(h)." (Fig. 4 caption)

**Internal evidence.** Fig. 4a shows 0.04, 0.50, 1.10, 1.70, 1.70, 1.90π. End-to-end medians of the reproduced Fig. 3h curves are 0.06, 0.40, 1.11, 1.86, 1.87, 2.15π. The notebook assigns the array with the comment 'entered by hand' [C-008].

**Literature.** No outside source needed.

**Alternatives.** A different window or plateau reading could account for the differences; none is stated.

**Standard practice.** A derived quantity needs a stated procedure (P-4).

**Strongest reading.** The dots follow Fig. 3h to within about 0.25π.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3h, Fig. 4a; C-008
- **Would settle it:** A stated rule (window, averaging) that computes the values and their errors from the Fig. 3h data.
- **Summary:** The values are typed by hand and differ from the Fig. 3h end values by up to 0.25π.

## Group C summary

- Verdicts: 0 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
