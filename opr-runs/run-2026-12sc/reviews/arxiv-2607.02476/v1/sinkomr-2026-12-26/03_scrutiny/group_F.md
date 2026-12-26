# Group F: Mechanical quality factors

### F-01: Earlier assumed Qm were unrealistic

**Claim (verbatim).** "Until now, the values of Qm used in the literature for sensitivity predictions have not been based on measurements resembling realistic experimental setups, and as a result, tend to be overestimates." (p. 5)

**Internal evidence.** Asserted; the paper's points are all far below 1e6.

**Literature.** Recent projections use 1e6 [C-009]. But the 2005 report computed sensitivity for both Qm = 1e3 and 1e6 [C-001], and Qm = 1000–5000 had been measured at 4.2 K on a pill-box prototype [C-002].

**Alternatives.** Not interpretive.

**Standard practice.** Cite the earlier measurements (P-10).

**Strongest reading.** Recent projections assume about 1e6, not based on a measurement of a mounted cavity of this kind.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-009
- **Would settle it:** restricting the statement to the studies that assume 1e6.
- **Summary:** Earlier work had used and measured Qm near 1e3.

### F-02: First measurements, far below assumed values

**Claim (verbatim).** "first cryogenic measurements of the mechanical eigenmodes yielded mechanical quality factors significantly below commonly assumed theoretical values" (abstract)

**Internal evidence.** Fig. 9: Qm ≈ 230–5400 against 1e6. Read as first for this cavity, the novelty part matches the earlier survey, which listed the measurement as not yet done [C-008].

**Literature.** Values of 1000–5000 were measured earlier on a different prototype [C-002], so this is not first for the MAGO programme; the abstract's wording should say "of this cavity".

**Alternatives.** Damping by frame, piezo mounts and helium; the paper states that the values are for the whole system.

**Standard practice.** Adequate for an order-of-magnitude comparison.

**Strongest reading.** As written, for this cavity in its frame.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9; C-002; C-008
- **Summary:** Orders of magnitude below 1e6, and new for this cavity.

### F-03: Choice of mechanical mode candidates

**Check.** Candidates were picked from the size of the sideband during a sweep (Fig. 8b shows one). No mode shapes, no piezo-off or off-resonance control and no count of candidates rejected are given; frame or mount resonances are not excluded as the source of a peak, which the paper partly acknowledges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An adequate description of how peaks were selected.

### F-04: Qm of order 1e3

**Claim (verbatim).** "Mechanical quality factors were extracted from RF measurements and found to be of the order of Qm ∼ 10^3, substantially lower than the idealized values commonly assumed in the literature." (§V, p. 9)

**Internal evidence.** Five points from about 230 to 5400 (Fig. 9). The ring-up in the inset reaches steady state in about 1 s at 3.75 kHz, which excludes Q near 1e6 (that would take minutes). Ring-down suggests a lower Q for that mode (F-05), which does not change the order of magnitude.

**Literature.** Consistent with [C-002]. The 1e6 estimate is for helium-loading of a bare sphere [C-001] and is assumed by [C-009].

**Alternatives.** Fit bias; not enough to move the values by two orders.

**Standard practice.** Meets it for the order of magnitude (P-10).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9; C-001; C-002
- **Summary:** Both ring-up and switch-off timescales exclude very high Q.

### F-05: Fit error of about 6 %

**Claim (verbatim).** "By performing the fits for different acceptable times, we estimate a ∼ 6% relative error for the fit." (p. 6)

**Internal evidence.** The inset also records the switch-off near t − ton = 2.55 s. A free mechanical decay has sideband power ∝ exp(−ωm t/Qm). Taking the data curve from the PDF's vector path, the fall from 2.62 to 2.85 s has τ = 0.060 s, giving Qm = ωmτ ≈ 1400 at 3.75 kHz. The fitted point near 3.75 kHz is about 3900 (τ = 0.17 s). A re-fit of the rise to Eq. (1) over −0.3 to 2.4 s gave about 3300. So rise and fall of the same trace disagree by a factor of 2.3–2.8 (figure `figures/fig9_ringdown.png`). The text also gives a pulse of "about 10 s", while the inset shows about 2.6 s. The "grey points" of the caption are not visible.

**Literature.** None needed.

**Alternatives.** The drive or piezo circuit may have added damping at switch-off; the analyser may have been processing the trace; the RF drive may have changed at the same moment; or the ring-up fit, with free detuning and hand-chosen ton, overestimates Qm. The paper discusses none, and does not mention the decay.

**Standard practice.** Fit ring-down as well as ring-up, over repeats (P-5, P-8, P-10).

**Strongest reading.** 6 % is the spread from the choice of ton in the ring-up fit, not the accuracy of Qm. The conclusions claim only Qm of order 1e3 (§V, p. 9), which a factor of 2–3 does not change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9 inset, pp. 5–7
- **Would settle it:** ring-down fits for all five modes, with the drive chain's off state described.
- **Summary:** The same trace's switch-off implies a Qm far outside the quoted error.

### F-06: In line with comparable set-ups

**Check.** Reference [11] reports Qm of 1000–5000 (about 3000 at 650 Hz) for a pill-box prototype at 4.2 K [C-002], the same order as Fig. 9.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited source reports the same range.

### F-07: Frame influence falls with frequency

**Claim (verbatim).** "Preliminary simulations indicate that the influence of the frame decreases at higher frequencies, which may explain the observed increase of Qm with frequency, assuming that the bare cavity exhibits intrinsically higher quality factors." (p. 9)

**Internal evidence.** The simulations are not shown.

**Literature.** None.

**Alternatives.** Frequency dependence of helium or piezo-mount damping.

**Standard practice.** Show the simulation, or measure with a changed support (P-4).

**Strongest reading.** Qm rises with frequency across five points.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §V
- **Would settle it:** the simulations, or Qm measured with a different support.
- **Summary:** The supporting simulations are not available.

### F-08: Appendix shows the measurement probes Qm

**Claim (verbatim).** "the decay measurement in Section III D is a clean probe of the mechanical quality factor even though nearby electromagnetic resonances complicate the signal transfer function" (Appendix, p. 9)

**Internal evidence.** The algebra from (A.7) to (A.9) gives Eq. (1) when the drive is near ωm and back-action is negligible. The back-action condition (A.6) uses Cm ≲ 0.1 (F-09) and the stored energy, which is not stated for these runs. With Cm = 0.1, M ≈ 4.4 kg, V ≈ 8.9 L and U0 = 0.1 J the left side is about 220·U0 s⁻¹ at 200 Hz (22 s⁻¹) against γm ≈ 5 s⁻¹, so the condition is not automatic. A resonant pump gives two sidebands whose spring effects partly cancel, so the practical effect may be small.

**Literature.** Eq. (A.1) is from [15], not opened.

**Alternatives.** Not applicable.

**Standard practice.** State U0 and check (A.6) per mode (P-7).

**Strongest reading.** Holds when (A.6) is met.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix; C-008
- **Would settle it:** the stored energy and computed Cm for each measured mode.
- **Summary:** The neglect of back-action rests on unstated energy and a doubtful coupling bound.

### F-09: Coupling coefficient bound taken from [4]

**Claim (verbatim).** "since we generically expect Cm <∼ 0.1 for mechanical modes in this frequency regime [4], we have" (p. 9)

**Internal evidence.** Citation only.

**Literature.** Figure 15b and the text of [4] (read as arXiv v2) give |C01| up to about 0.7 for the as-scanned geometry and say all its modes above 4 kHz couple "of order O(1)"; the ideal geometry and modes below 3 kHz are mostly ≲ 0.1 [C-008]. The O(0.1) in that paper is the gravitational-wave coupling, a different coefficient.

**Alternatives.** Not applicable.

**Standard practice.** Use the computed values for the modes measured (P-7).

**Strongest reading.** Cm ≲ 0.1 holds for the lowest modes and, mostly, for the ideal geometry, not for the scanned one (which [C-008] says does not yet match measured mechanical modes).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** Cm for the five measured modes.
- **Summary:** The cited work reports larger couplings for the real geometry above 4 kHz.

## Group F summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-04
- Registry changes made in this phase: F-09 added
