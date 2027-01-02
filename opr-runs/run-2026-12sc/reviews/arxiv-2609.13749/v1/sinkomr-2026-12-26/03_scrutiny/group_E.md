# Group E: Shot-noise limit and the role of the non-linearity

### E-01: beyond the shot-noise limit

**Claim (verbatim).** "The circuit enables interferometry beyond the shot noise limit." (Abstract, p. 1)

**Internal evidence.** Sec. V offers two arguments: the contrast has a maximum against pump photon number n_m rather than rising as √n_m, and the readout photon number is fixed. Neither is a measurement of noise against a limit. No squeezing, photon statistics or noise-versus-photon-number data are shown. The paper itself says the circuit's preamplification is about 10 % (p. 6) and that the Heisenberg limit is not reached (p. 5). Thresholds scale as 1/t, ordinary averaging.

**Literature.** A phase-preserving linear receiver is limited by half a quantum of added noise [C-010]; a claim of beating the limit must be quantified against it [C-009]. Ref. [4] proposes Kerr-enhanced phase sensitivity theoretically in a different (SU(1,1)) arrangement [C-001].

**Alternatives.** Reviewer's estimate: photons leaving the output port during the readout windows of 400 ms are n_w × 8.3e6 s⁻¹ × 0.03 s = 2.5e5 n_w, so an ideal phase-preserving receiver reaches signal-to-noise one near n_w ≈ 4e-6, below the 1e-5 claimed and far below the ≈1e-4 resolved. The data are therefore compatible with ordinary linear detection. The estimate depends on the integration window and on the photon calibration (A-07): if n_w were overestimated by 2π, the claimed 1e-5 would fall below it while the resolved 1e-4 would stay about four times above; a larger overestimate would undo the estimate. The circuit-free comparison below shares the photon scale and does not depend on it.

**Standard practice.** P-6 and P-12 are not met for a tier-3 claim. The circuit-free calibration (Fig. 11, one 4 µs sequence) was not repeated at 400 ms; scaled as 1/t its quoted 10-photon threshold becomes 1e-4, comparable with what Fig. 3c resolves. In the fitted curves, signal equals floor near n_w = 22 without the circuit for one sequence (2e-4 scaled to 400 ms) and near 7e-4 with it at 400 ms: no gain from the circuit is visible.

**Strongest reading.** A grAl circuit can read out a phase-sensitive interference signal; no sensitivity beyond any shot-noise limit is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. V, Figs. 4, 11; C-010, C-009
- **Would settle it:** Measured sensitivity against the computed limit for the same photons and time, with calibrated photon number, plus a control with the circuit detuned.
- **Summary:** No shot-noise limit is computed or measured for comparison, and no quantum resource is shown.

### E-02: shot-noise limit evaded in several ways

**Claim (verbatim).** "Therefore, our non-linear setup evades the shot noise limit in several ways." (Sec. V, p. 7)

**Internal evidence.** The two stated ways are: contrast peaks and then falls with n_m, and the readout photon number is 'kept constant'. The fall is attributed on p. 7 and p. 17 to dephasing, which loses signal. Keeping the readout fixed does not remove its noise.

**Literature.** The quantum limit concerns noise for a given signal and measurement [C-010].

**Alternatives.** Saturation and measurement-induced dephasing of a non-linear oscillator give a contrast optimum with no noise advantage.

**Standard practice.** P-24 is not met.

**Strongest reading.** The readout has an optimum pump power.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. V, Fig. 4c; C-010
- **Would settle it:** As for E-01.
- **Summary:** A non-monotonic contrast and a fixed readout power do not show noise below a quantum limit.

### E-03: contrast departs from a linear interferometer

**Claim (verbatim).** "Such a measurement contrasts with the expected √nm scaling one should have for a conventional linear interferometer subject to the shot noise of the reference beam" (Sec. V, p. 7)

**Internal evidence.** Fig. 4c shows the contrast rising and then falling with n_m. A √n_m signal law for a linear interferometer describes gain, and its breakdown in a non-linear circuit does not say that the noise is lower.

**Literature.** No source is cited for the comparison.

**Alternatives.** Dephasing and frequency shift of the circuit out of the fixed Ramsey frequency (Fig. 4b shows the pattern moving) both produce a peak.

**Standard practice.** P-8: the frequency-shift explanation is not separated out.

**Strongest reading.** The circuit response is non-linear in pump power.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Signal-to-noise against n_m at fixed calibrated n_w, compared with √n_m.
- **Summary:** Contrast saturating or falling with pump power concerns signal, not noise.

### E-04: 10 % preamplification

**Check.** Fig. 10a shows d_IQ rising from about 2.18 mV to 2.44 mV at n_a = 1e5 and falling to 2.12 mV, a 12 % variation. This is a pump-dependent change, plausibly due to the circuit, but not a comparison with the circuit absent. The paper calls the effect modest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10a
- **Would settle it:** The same signal measured with the circuit resonant and far detuned.
- **Summary:** d_IQ varies by about 12 % with pump power; gain relative to no circuit is not measured.

### E-05: very wide scanning range

**Claim (verbatim).** "the dispersive detection enables to detect microwave signals of very different frequencies, thus enabling potentially very wide band scanning range (larger than 10GHz) [31]." (Sec. IV, p. 6)

**Internal evidence.** Only 6.193 and 5.065 GHz are shown, and at the second the threshold is far worse (F-01). The method needs a cavity mode and a sizeable dispersive shift at each frequency, as p. 7 says.

**Literature.** Ref. [31] is listed as unpublished and could not be read [C-008].

**Alternatives.** Not applicable.

**Standard practice.** P-12.

**Strongest reading.** The circuit can respond to a tone in a second cavity mode. The sentence says 'potentially', p. 7 states the condition (a sizable dispersive shift), and neither the abstract nor the conclusion rests on the range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-008
- **Would settle it:** Sensitivity measured at several mode frequencies over the claimed range, or a published calculation.
- **Summary:** One second mode 1.1 GHz away is shown; the source for 10 GHz is unpublished.

### E-06: phase detection gains a square power

**Check.** Eq. (1) has a term linear in √n_w, seen in Fig. 3c. This is ordinary homodyne gain, available to a linear receiver, and holds only while the signal keeps a fixed phase relative to the pump.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3c
- **Would settle it:** State the coherence condition and the comparison receiver.
- **Summary:** The amplitude signal needs a phase reference locked to the signal and applies to linear receivers too.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
