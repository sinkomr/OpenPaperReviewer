# Power calibration and spectroscopy

### D-01: we send an offresonant tone to the resonator and

**Check.** Figure 17a shows a reflected-power response and E1 forms its ratio to a linear reference. An on-resonance measurement would mix in the cavity shift. The calibration is off resonance. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure 17a shows a reflected-power response and E1 forms its ratio to a linear reference.

### D-02: we find P0 = 41.2 nW/photon

**Claim (verbatim).** "we find P0 = 41.2 nW/photon" (p. 24, Fig. 17)

**Internal evidence.** The stated scale is plausible. The Fig. 17 notebook copies 41.165 nW from the zero-charge spectroscopy fit, which rounds correctly. The notebook calibrates source power, including downstream attenuation in the inferred conversion.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required. [C-054] supplies analysis details, with archive coverage limited to the inspected files.

**Alternatives.** This is a hardware-referred conversion. The charge choice, inferred coupling and power transfer enter its value.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The stated scale is plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 24, Fig. 17; paper: Figs. 3,17,18
- **Would settle it:** Calibrate occupation by an independently calibrated emitted energy decay.
- **Summary:** The stated scale is plausible

### D-03: The model contains a single fit parameter used for

**Claim (verbatim).** "The model contains a single fit parameter used for converting the resonator input power to photon number" (p. 4, Fig. 3)

**Internal evidence.** For each chosen charge E4 has one free conversion. The Fig. 3 notebook independently fits the two limits and uses the zero-charge result for n.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required. [C-054] supplies analysis details, with archive coverage limited to the inspected files.

**Alternatives.** The polynomial and spline are separately estimated. The statement explicitly distinguishes prior rescaling.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The model contains a single fit parameter used for converting the resonator input power to photon number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3; paper: Figs. 3,17,18
- **Summary:** For each chosen charge E4 has one free conversion

### D-04: frequency decreases with increasing power, while simultaneously its linewidth

**Claim (verbatim).** "frequency decreases with increasing power, while simultaneously its linewidth broadens" (p. 4, Fig. 3)

**Internal evidence.** The digitizer ridge falls from 1.97 to roughly .7 GHz and spreads visibly before it fades. Fig. 18 repeats this trend.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Power-dependent color contrast also affects visual width. The claim describes a qualitative spectrum.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** frequency decreases with increasing power, while simultaneously its linewidth broadens.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3; paper: Figs. 3,17,18
- **Summary:** The digitizer ridge falls from 1.97 to roughly .7 GHz and spreads visibly before it fades

### D-05: the signal vanishes completely

**Claim (verbatim).** "the signal vanishes completely" (p. 4, Fig. 3)

**Internal evidence.** The resolved resonance disappears into the background within the central window.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The plotted response has finite noise and lacks a detection limit. Residual coherence could survive.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The resolved resonance disappears into the background within the central window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3; paper: Figs. 3,17,18
- **Would settle it:** Provide injected-line recovery thresholds across the missing band.
- **Summary:** The resolved resonance disappears into the background within the central window.

### D-06: we observe its revival

**Claim (verbatim).** "we observe its revival" (p. 4, Fig. 3)

**Internal evidence.** The returning ridge at 20000 lies around 1.0±.05 GHz. At this occupation a=.0216√20000=3.05 and the oscillator estimate √(8×.103×5.22×.28)−.103≈.99 GHz. A loop with even phase modulation permits this nonmonotonic response. Reprocessing the archived phase at .803 mW returns a minimum at 856–858 MHz and at 1.300 mW at 1189–1191 MHz across six preprocessing choices.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** A model overlay could mask weak data. The color band extends beyond the thin lines and is present under the different overlays in Fig. 18. This headline covers the observable revival.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** we observe its revival.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3; paper: Figs. 3,17,18
- **Summary:** The returning ridge at 20000 lies around 1.0±.05 GHz

### D-07: qubit frequency going down to zero

**Claim (verbatim).** "qubit frequency going down to zero" (p. 1, Fig. 3 on p. 4)

**Internal evidence.** The sweep shows a loss of contrast followed by recovery. The central frequency is unmeasured. Page 4 explicitly acknowledges the lost signal. The abstract says the potential vanishes and p. 1 describes the frequency reaching zero. These are separate claims. An independent reduction of acquisition 1317 [C-054] finds six masked powers from .504 to .604 mW. The lowest recorded probe is 100 MHz.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The model curves in Fig. 3 separate. At integer charge the leading prediction bottoms at .412 GHz and the charge mean is .206 GHz. The plotted dotted line is calculated. The frequency claim targets a measured trajectory and the point remains outside the probe range.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The sweep shows a loss of contrast followed by recovery.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 1, Fig. 3 on p. 4; paper: Figs. 3,17,18; C-054
- **Would settle it:** Tune half charge and bound the minimum with calibrated low-frequency spectroscopy.
- **Summary:** The sweep shows a loss of contrast followed by recovery

### D-08: This nontrivial power dependence excludes typical effects such as

**Claim (verbatim).** "This nontrivial power dependence excludes typical effects such as power broadening and heating" (p. 4, Fig. 3)

**Internal evidence.** The turning ridge excludes a simple monotonic broadening or heating curve as a complete explanation.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** A newly populated transition and simultaneous heating can coexist with the frequency shift. D3 explicitly invokes thermal excitation.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The turning ridge excludes a simple monotonic broadening or heating curve as a complete explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3; paper: Figs. 3,17,18
- **Would settle it:** Vary duty cycle at fixed field while measuring populations.
- **Summary:** The turning ridge excludes a simple monotonic broadening or heating curve as a complete explanation.

### D-09: we attribute it to a reduction of the system

**Claim (verbatim).** "we attribute it to a reduction of the system coherence as charge sensitivity is restored" (p. 4, Fig. 3)

**Internal evidence.** The missing contrast coincides with calculated charge dispersion and Fig. 14 shows state overlap.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Reduced readout susceptibility and leakage also reduce a two-tone signal without shortening phase memory.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The missing contrast coincides with calculated charge dispersion and Fig. 14 shows state overlap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3; paper: Figs. 3,17,18
- **Would settle it:** Measure dressed Ramsey contrast normalized by local assignment contrast.
- **Summary:** The missing contrast coincides with calculated charge dispersion and Fig. 14 shows state overlap.

### D-10: the faint signature at high power is identified to

**Claim (verbatim).** "the faint signature at high power is identified to be the 1-2 transition," (p. 4, Fig. 18 on p. 25)

**Internal evidence.** The weak secondary feature follows the predicted lower branch in the revived lobe of Fig. 18.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** A two-photon 02 line would be halfway between the branches. There is no state-conditioned line-strength test.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The weak secondary feature follows the predicted lower branch in the revived lobe of Fig. 18.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 18 on p. 25; paper: Figs. 3,17,18
- **Would settle it:** Populate level one selectively and follow the weak peak.
- **Summary:** The weak secondary feature follows the predicted lower branch in the revived lobe of Fig. 18.

### D-11: we measure α/2π ≈ −EC /h

**Claim (verbatim).** "we measure α/2π ≈ −EC /h" (p. 4, Fig. 18 on p. 25)

**Internal evidence.** The lower feature is roughly .10±.04 GHz below the main ridge near the right edge, consistent with minus 103 MHz using signed detuning.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Appendix F orders the frequencies oppositely. Predicted overlays alone do not measure the split.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The lower feature is roughly .10±.04 GHz below the main ridge near the right edge, consistent with minus 103 MHz using signed detuning.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 18 on p. 25; paper: Figs. 3,17,18
- **Would settle it:** Give paired unconstrained peak centers with the signed convention.
- **Summary:** The lower feature is roughly .10±.04 GHz below the main ridge near the right edge, consistent with minus 103 MHz using signed detuning.

### D-12: α = ω01 − ω12

**Claim (verbatim).** "α = ω01 − ω12" (p. 24, Appendix F, Fig. 18 on p. 25)

**Internal evidence.** The printed frequency difference gives a positive number when the second line lies lower, opposite to the negative value on p4.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Either convention is possible, but the two expressions cannot describe the same signed splitting.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The printed frequency difference gives a positive number when the second line lies lower, opposite to the negative value on p4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 24, Appendix F, Fig. 18 on p. 25; paper: Figs. 3,17,18
- **Would settle it:** Define alpha as 12 minus 01 throughout or reverse the reported sign.
- **Summary:** The printed frequency difference gives a positive number when the second line lies lower, opposite to the negative value on p4.

### D-13: it goes down at first

**Claim (verbatim).** "it goes down at first" (p. 24, Appendix F, Fig. 18 on p. 25)

**Internal evidence.** The mean curves approach near 15–17 thousand before separating at the center. At zero cosine uniform charge averaging gives means 2EC and 4EC for 01 and 12.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The nonmonotonic minimum qualifies the trend explicitly.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** it goes down at first.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 24, Appendix F, Fig. 18 on p. 25; paper: Figs. 3,17,18
- **Summary:** The mean curves approach near 15–17 thousand before separating at the center

### D-14: a nonlinear qubit frequency shift consistent with the renormalization

**Claim (verbatim).** "a nonlinear qubit frequency shift consistent with the renormalization of the potential" (p. 5, conclusion, Fig. 3 on p. 4)

**Internal evidence.** Both visible limbs fall near the model envelopes. The low-power limit predicts √(8×.103×5.22)−.103=1.971 GHz, matching Table I.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The scale fit leaves the high-power recovery shape informative. Relabeling the axis alone cannot produce a turn.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** a nonlinear qubit frequency shift consistent with the renormalization of the potential.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, conclusion, Fig. 3 on p. 4; paper: Figs. 3,17,18
- **Summary:** Both visible limbs fall near the model envelopes

### D-15: qubit spectroscopy is only sensitive to the absolute value

**Check.** Translation by π on periodic phase states commutes with charging and maps either cosine coefficient into its negative, preserving every level difference in Eq. 1. A separate phase reference or odd additional harmonic can break this equivalence outside this model. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Translation by π on periodic phase states commutes with charging and maps either cosine coefficient into its negative, preserving every level difference in Eq. 1.

### D-16: driven potential goes to zero

**Claim (verbatim).** "driven potential goes to zero" (p. 1, Fig. 3 on p. 4)

**Internal evidence.** The data support strong suppression of the leading averaged harmonic near a common drive. Using the measured cross-Kerr and C19 gives pφ≈.0217 and n≈12300. For .0216 the calculated root is 12395. The raw loss and return are independent of this rounding. The two-tone experiment cannot resolve the remaining few-MHz scale as shown.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The apparatus probes an even cosine. Averaging cancels its leading amplitude while the second harmonic in C12 survives. The fit on p. 4 infers occupation from the frequency shift. In E4, the argument scales as the coupling times the square root of corrected power divided by the square root of P0. C4 on p. 17 retains a second harmonic explicitly. The central interval contains no fitted peaks. At fixed charge even a finite residual first harmonic can leave an unresolved line. These qualifications narrow the headline to effective suppression. A zero of the entire effective potential and a zero of its leading coefficient differ physically.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The data support strong suppression of the leading averaged harmonic near a common drive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 3 on p. 4; paper: Figs. 3,17,18
- **Would settle it:** Independently calibrate drive and bound both harmonics with charge-resolved transitions.
- **Summary:** The data support strong suppression of the leading averaged harmonic near a common drive

### D-17: The fit excellently captures the evolution of the qubit

**Claim (verbatim).** "The fit excellently captures the evolution of the qubit frequency" (p. 4, Fig. 3)

**Internal evidence.** The outer ridges track the static curves by eye. Figure 3 source excludes the 0.49–0.61 mW interval before fitting. Removing the post-root smoothing shifts the selected frequency at 1.579 mW from about 1207 to 366 MHz using the mean background.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required. [C-054] supplies analysis details, with archive coverage limited to the inspected files.

**Alternatives.** Fitting both limbs and manually excluding the missing band makes the central match a prediction with unknown precision.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** The outer ridges track the static curves by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3; paper: Figs. 3,17,18
- **Would settle it:** Report weighted residuals and a held-out limb prediction.
- **Summary:** The outer ridges track the static curves by eye

### D-18: around 12.3×103 photons, the signal vanishes completely

**Claim (verbatim).** "around 12.3×103 photons, the signal vanishes completely" (p. 4, Fig. 3)

**Internal evidence.** Near the nominal 12.3 thousand point the two-tone line is unresolved. The visible endpoints bracket this nominal location.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required. [C-054] supplies analysis details, with archive coverage limited to the inspected files.

**Alternatives.** Its exact center comes from fitting and the word around permits a finite interval.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** around 12.3×103 photons, the signal vanishes completely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3; paper: Figs. 3,17,18
- **Summary:** Near the nominal 12.3 thousand point the two-tone line is unresolved

### D-19: allows us to unambiguously reveal both the collapse and

**Claim (verbatim).** "allows us to unambiguously reveal both the collapse and inversion of the Josephson potential" (p. 4, readout, Fig. 4 on p. 5)

**Internal evidence.** Together the measurements reveal a gap in visible contrast and a relative field reversal. The two experiments provide complementary constraints.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** A changing mixture can reverse the referenced field without a unique absolute sign assignment. The term unambiguous goes beyond the relative crossing.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** Together the measurements reveal a gap in visible contrast and a relative field reversal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, readout, Fig. 4 on p. 5; paper: Figs. 3,17,18
- **Would settle it:** Measure a signed phase reference for independently tracked levels.
- **Summary:** Together the measurements reveal a gap in visible contrast and a relative field reversal

### D-20: near the collapse α goes down

**Claim (verbatim).** "near the collapse |α| goes down" (p. 4, Fig. 18 on p. 25)

**Internal evidence.** A narrowing of the calculated branch spacing is visible on approach from above in Fig. 18.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Where the weak line fades the orange interpolation dominates the visual inference. The plotted charge mean comes from the same model used to identify the faint branch.

**Standard practice.** Distinguish the plotted response from interpolation on the fitted power axis. (P-4, P-9, P-27, P-26, P-18).

**Strongest reading.** A narrowing of the calculated branch spacing is visible on approach from above in Fig. 18.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 18 on p. 25; paper: Figs. 3,17,18
- **Would settle it:** Fit two peaks with and without a common linewidth constraint.
- **Summary:** A narrowing of the calculated branch spacing is visible on approach from above in Fig. 18.

### D-21: since qubit spectroscopy is only sensitive to the absolute

**Check.** At fixed parameters of Eq. 1 all transition energies are invariant under a π translation that reverses EJ. The explicit qualifier is appropriate. A phase-biased comparison circuit would add a second observable. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** At fixed parameters of Eq. 1 all transition energies are invariant under a π translation that reverses EJ.

## Group D summary

- Verdicts: 9 Supported, 10 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-14, D-16
- Registry changes made in this phase: none
