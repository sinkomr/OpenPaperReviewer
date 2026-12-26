# Group C: channel analysis

### C-01: Channel fits

**Claim (verbatim).** "We fitted each spectrum to a multichannel MAR model (details in the SM), which reliably extracts the number of transport channels and their transmissions" (p. 3)

**Internal evidence.** Fig. 3(a) shows fits on a log axis; no residuals or uncertainties. SM IV states that for more than three channels only dominant ones are determined to about 1 % of G_N and smaller ones are poorly constrained. Fig. 3(b) has channels with transmissions near 1e-5 to 1e-4 that jump by orders of magnitude between neighbouring setpoints, and up to 42 channels.

**Literature.** [C-013] shows the method for Al contacts with up to six channels.

**Alternatives.** At large channel number many sets give nearly the same spectrum.

**Standard practice.** Uncertainties or a stability test for the channel set (P-2, P-15).

**Strongest reading.** Total conductance and the few dominant, high transmissions are extracted; the total count and weak channels are not established at large G_N.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM IV; Fig. 3(b); C-013
- **Would settle it:** Fit residuals against channel number and the spread of solutions at a few large-G_N setpoints.
- **Summary:** Dominant channels are plausible; a unique set of up to 42 is not shown.

### C-02: Single channel below 0.1 G0

**Claim (verbatim).** "For low conductances, GN ≲ 0.1 G0 , a single channel of low transmission reproduces the spectrum" (SM IV)

**Internal evidence.** Fig. 3(b) shows below 0.1 G0 one blue curve (channel 1) at half the value of the sum curve: ~0.0036 against ~0.0072 at the lowest setpoint, and ~0.053 against ~0.105 near 0.1 G0. Eq. S14 gives G_N = G0 sum(tau), so a single channel would lie on the sum. The markers look larger than the legend's multiplicity 1, consistent with two equal channels (marker size is a less certain reading than the factor of two).

**Literature.** [C-013] found at least two channels even below G0 in Al.

**Alternatives.** A factor of two in the plotted axis or in the G0 convention would also explain it.

**Standard practice.** Figure and text should give the same channel content (P-7).

**Strongest reading.** One transmission value fits at low G_N; the figure indicates it is carried twice.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); Eq. S14
- **Would settle it:** The fitted transmissions and multiplicities at one low setpoint in numbers.
- **Summary:** Fig. 3(b) places the fitted channel at half the total conductance.

### C-03: I_C above AB

**Check.** In Fig. 2 at 28.5 G0, I_C(fit) ~3.6 uA and I_C(AB) ~2.6 uA, ratio 1.4; for high transmissions the zero-temperature ratio per channel, 2(1 - sqrt(1 - tau))/tau, is 1.67 at tau = 0.96, so 1.4 for a mixture is in range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted ratio is 1.4 and is of the expected size.

### C-04: Current-phase relation

**Check.** Fig. 3(c) shows the calculated relations skewing with G_N, as expected for higher transmission [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The calculated relations show the stated trend.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
