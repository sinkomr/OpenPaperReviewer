# Group B: Sensor response and white-noise sensitivity

Passages re-read: p. 2 col. 2 – p. 3 col. 2; Fig. 2 viewed at 110 dpi and Fig. 2(f) at 250 dpi. Φ0 = 2.068×10⁻¹⁵ Wb throughout; loop area A = π(⌀/2)².

### B-01: Interference period gives ⌀ = 160 nm

**Check.** Recomputed: A = Φ0/ΔB = 2.068×10⁻¹⁵ / 0.103 T = 2.01×10⁻¹⁴ m², ⌀ = 2(A/π)^1/2 = 160 nm, as stated; 10 % larger than the 145 nm SEM diameter, as expected for an effective area that includes flux focusing and penetration. Fig. 2(b) shows ~2.5 periods over ±130 mT, consistent with 103 mT.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Modulation up to ~100 mT

**Check.** Fig. 2(b,c) show modulation of It and of ∂It/∂B out to roughly ±100 mT, weakening beyond. The stated cause (suppression at the apex) is plausible for In and not needed by any conclusion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: White-noise floor 1–8 nT Hz−1/2, 30–200 nΦ0 Hz−1/2 above 2 kHz

**Claim (verbatim).** "At the white noise floor (observed above 2 kHz) we find S_B^1/2 = 1–8 nT Hz−1/2, corresponding to flux sensitivities of S_Φ^1/2 = 30–200 nΦ0 Hz−1/2." (p. 3)

**Internal evidence.** Fig. 2(d,e) show five sensors (140–350 nm). Above ~2 kHz the spectra are flat apart from spurs: red (350 nm) ≈ 1–2 nT, green (240 nm) ≈ 8–10 nT; purple (140 nm) ≈ 30–40 nΦ0, green ≈ 150–200 nΦ0. The two ranges are consistent with the diameters: 1 nT at 350 nm is 47 nΦ0, and 200 nΦ0 at 240 nm is 9 nT, so the endpoints map to each other only approximately, as one expects of ranges over different sensors. The knee is near 1–2 kHz in Fig. 2(e). Fig. 2(f) values are taken at "f ≈ 1.5 kHz", below the 2 kHz floor stated here and in the abstract (Q-2); from Fig. 2(e), the spectra at 1.5 kHz are within tens of percent of the floor, so this does not change the claim. Noise is the SSAA output divided by a transfer function from dc It(B) maps; Fig. 2(d,e) show that the referral was done, but no uncertainty is given and the amplifier noise floor is not shown for these sensors (P-24). Temperatures of the five sensors are not given.

**Literature.** Ref 6 [C-002] reports a white floor above 3 kHz with 42 nΦ0 Hz−1/2 for a 39 nm In SOT, the same order.

**Alternatives.** A transfer function overestimated at dc (e.g. a different working point than during the spectrum) would make the noise look lower; the paper uses the same working point, and the effect would be modest at kHz in the positive-slope regime. Spurs are visible and excluded by eye.

**Standard practice.** P-43 is met in outline (calibration via the interference period); uncertainties (P-21) and the amplifier floor (P-24) are absent but optional for a range statement.

**Strongest reading.** As written, for these five sensors.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d,e), p. 3 col. 1

### B-04: 47 sensors; flux noise independent of diameter

**Claim (verbatim).** "Comprehensive statistics for 47 measured nSOTs are shown in Fig. 2(f); larger sensors show comparable flux noise, and thus lower magnetic field noise." (p. 3)

**Internal evidence.** Fig. 2(f) shows 47 points (my count of open/filled symbols is consistent with ~47) from ~80 to ~450 nm. Field noise falls from ~10–40 nT near 100 nm to ~2–3 nT near 350 nm, and most points lie between the 30 and 100 nΦ0 Hz−1/2 isograms across the whole range, i.e. flux noise is roughly diameter-independent. Points are at mixed temperatures (100 mK to >2 K) and the measurement method (spectrum vs lock-in) is not given per point; this adds scatter but does not create the trend. Whether the 47 sensors come from many fabrication runs is not stated (P-32).

**Literature.** For planar SQUIDs, white flux noise depends on inductance and junction parameters; for nSOTs ref 4 [C-001] attributes the floor to kinetic inductance. A diameter-independent floor across this narrow range is plausible.

**Alternatives.** Survivorship (only working sensors plotted) does not affect the diameter trend.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f)

### B-05: Flux sensitivity as good as 25 nΦ0 Hz−1/2; a few nT for 150 nm tips

**Claim (verbatim).** "Above the 1/f noise knee of 2 kHz, our sensors show flux sensitivity as good as 25 nΦ0 Hz−1/2, corresponding to magnetic field noise of a few nT Hz−1/2 for 150 nm diameter tips." (Abstract, sentence 4)

**Internal evidence.** Reading Fig. 2(f) at 250 dpi, the lowest points relative to the isograms are a triangle near 125 nm at ~4.3 nT (25.5 nΦ0) and the purple circle near 140 nm at ~4 nT (30 nΦ0); several others lie at 30–40 nΦ0. For a 150 nm loop, 25 nΦ0 Hz−1/2 corresponds to 25×10⁻⁹ × 2.068×10⁻¹⁵ / 1.77×10⁻¹⁴ m² = 2.9 nT Hz−1/2, "a few nT" as written. The abstract value is the best sensor, and the text says so ("Our best measured flux sensitivity"); the abstract's "as good as" also signals a best value. Only the purple sensor's full spectrum is shown (Fig. 2(e), ~30–40 nΦ0 Hz−1/2 above 2 kHz); the 25 nΦ0 point comes from a single value at 1.5 kHz without uncertainty.

**Literature.** Ref 6 [C-002]: 42 nΦ0 Hz−1/2 (39 nm, 300 mK); ref 4 [C-001]: 50 nΦ0 Hz−1/2 (Pb, 4.2 K). 25 nΦ0 is a modest improvement, which the paper itself states (B-06); it is not beyond established limits (P-13).

**Alternatives.** A single favourable point could reflect a transfer-function overestimate at that working point; the cluster of points at 30–40 nΦ0 makes the order of magnitude secure.

**Standard practice.** Best-device values should be labelled as such and accompanied by typical values (P-31); the paper gives both (B-03, B-04).

**Strongest reading.** As written, as a best-sensor value.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e,f), p. 3 col. 1; C-002

### B-06: Only a marginal improvement over the prior 42 nΦ0 Hz−1/2

**Check.** Ref 6 [C-002] reports "flux noise as low as 42 nΦ0 Hz–1/2 at 0.74 T" for a 39 nm In SOT at 300 mK in the white region above 3 kHz; the paper quotes it correctly and draws a modest conclusion. The prior sensor was much smaller (39 nm gives ~73 nT Hz−1/2), which Fig. 2(f) plots as the nSOT literature point near 40 nm.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Larger sensors routinely below 5 nT Hz−1/2, "not previously reported"

**Claim (verbatim).** "the diameter-independent flux noise means that our larger sensors routinely show exceptional magnetic field sensitivity below 5 nT Hz−1/2, which has not been previously reported." (p. 3)

**Internal evidence.** In Fig. 2(f), about half of the sensors above ~150 nm lie below 5 nT Hz−1/2, down to ~1.4 nT (red, 350 nm), so "routinely" is fair. The same panel plots a planar-nanoSQUID literature point (refs 26, 27) near 800 nm at ~1 nT Hz−1/2, below the paper's best field noise; the novelty therefore holds only for nSOTs (or for sensors of this size), which the sentence does not say.

**Literature.** Ref 4 [C-001] reports "5.1 nT/Hz1/2 in the ø160 nm Pb SOT" (4.2 K); Fig. 2(f) plots it. So prior nSOTs reached 5.1 nT; values below 5 nT are new for nSOTs, but by a step of degree rather than kind.

**Alternatives.** None needed for a literature comparison; the statement depends on which sensor class is meant.

**Standard practice.** P-36: comparisons with other laboratories should state the sensor class and conditions.

**Strongest reading.** Among nSOTs, field noise below 5 nT Hz−1/2 has not been reported before; previous nSOTs reached 5.1 nT Hz−1/2, and planar nanoSQUIDs in the paper's own Fig. 2(f) reach ~1 nT Hz−1/2.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(f); C-001
- **Would settle it:** restating the comparison as "for nSOTs" and adding the lowest field noise of earlier nSOTs of similar size.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (calibration of effective area)
- Registry changes made in this phase: none
