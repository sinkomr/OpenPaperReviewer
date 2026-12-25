# Phase 3: Group C, Interconversion measurements and their analysis

### C-01: Signal reverses with the CoFe magnetization

**Check.** Fig. 4a-c show steps of 3.4, 12.9 and 24.3 mohm with scatter of about 1, 3 and 6 mohm, and the three traces differ in noise. What reverses is the transverse voltage about a baseline, not its absolute sign. Magnetization switching is not measured independently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Each trace shows a step between the two field polarities, larger than the scatter.

### C-02: Baseline does not affect the output

**Check.** The statement about a constant offset is correct. The offsets themselves differ widely (about 0, 1.08 and 24.3 ohm) and their attribution to misalignment is not tested; 24 ohm is close to the 28 ohm/sq of the S1 stack.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A constant offset cancels in the difference.

### C-03: Reciprocity confirms a genuine conversion signal

**Claim (verbatim).** "exchanging the current and voltage leads reverses the sign of the signal while leaving its magnitude unchanged. This is what we measure, 2ΔR = +7.6 mΩ and −8.9 mΩ, which confirms that the signal is a genuine interconversion signal." (S2, p.12; Fig. S2)

**Internal evidence.** Fig. S2 shows steps of +7.6 and -8.9 mohm on one 250 nm device, with scatter of a few mohm. The legends read ΔR where the text says 2ΔR.

**Literature.** Reverse-field reciprocity holds for any electrically linear specimen whose conductivity obeys the Onsager form [C-009]. Ref. [31] [C-003] notes that anomalous and ordinary Hall effects can give signals with the same symmetry.

**Alternatives.** Anomalous Hall voltage in CoFe, and ordinary Hall voltage from fringing fields, obey the same reciprocity and are not excluded.

**Standard practice.** Reciprocity is a check of linearity and contacts (P-27). Excluding artefacts needs geometry, material or temperature controls.

**Strongest reading.** The signal behaves as a linear magnetization-odd response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S2; C-009
- **Would settle it:** A reference device without GeTe, or a measured and modelled bound on each Hall contribution.
- **Summary:** Reciprocity holds for any linear electrical response, including anomalous and stray-field Hall voltages, so it cannot identify spin-charge conversion.

### C-04: AHE is a small part of the signal

**Claim (verbatim).** "The simulations show that the AHE accounts for only a small part of the signal measured in the main text." (S4, p.15; Fig. S7b)

**Internal evidence.** Fig. S7b: 2ΔR_AHE is 2.5 mohm at 90 nm and 2.0 at 120 nm, so about 2.3 at 100 nm. Against Table 2 this is about 72 % of sample 1 (3.2), 23 % of sample 2 (9.8) and 12 % of sample 3 (19.8). At 250 nm (about 1.1) it is 15-30 % of sample 2 and about 9 % of sample 3. Fig. S7c at t_fm = 20 nm, t_GeTe = 10 nm gives ΔR near 0.3 mohm, which would be smaller if it refers to the same size; size, AHE angle, resistivities and the t_fm of S7b are not stated, so the two panels cannot be reconciled.

**Literature.** Ref. [38] [C-001] measured the AHE angle in a cross on the same device and found less than 5 % of the signal for CoFe/Pt. No such measurement is reported here.

**Alternatives.** The sign of the AHE term relative to the conversion term is not stated; it could add or subtract.

**Standard practice.** Measured AHE angle and stated FEM inputs (P-24).

**Strongest reading.** By the model shown, AHE is a minor part for the Ti samples; for sample 1 it may be most of the signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S7b, Table 2
- **Would settle it:** Measured AHE angle of the CoFe and resistivities of each layer, with the FEM rerun for each sample.
- **Summary:** The paper's own Fig. S7b gives about 2.3 mohm at 100 nm, about 70 % of the 3.2 mohm of sample 1.

### C-05: FM thickness can cancel the AHE

**Check.** In Fig. S7c the 5 nm curve crosses near 22 nm and the 10 nm curve near 29 nm; the 15 nm curve is still about +0.15 mohm at 30 nm. The statement holds for two of the three curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7c
- **Summary:** The 15 nm curve does not cross zero in the plotted range.

### C-06: Spin Hall angles of 15 % and 30 %

**Claim (verbatim).** "Assuming a spin diffusion length λ = 9 nm taken from previous reports [S2], we extract spin Hall angles of 15% and 30% for the GeTe1 and GeTe2 nanodevices respectively." (S4, p.16; Fig. S6b)

**Internal evidence.** Fig. S6b places single-device values (12.9 and 24.3 mohm, the showcase traces of Fig. 4) on one simulated line, although the two films differ threefold in resistivity. No resistivities, interface resistance, CoFe polarization or uncertainties are given. The main text says the origin cannot be assigned to the spin Hall or Rashba-Edelstein effect, while this extraction assumes spin Hall only.

**Literature.** Ref. [24] [C-004] finds |θ_SH| around 1 % for epitaxial GeTe. The abstract of [S2] [C-007] concerns anisotropic damping in Fe/GeTe and does not state λ; the full text was not read. Ref. [32] [C-005] shows that interface resistance strongly changes extracted spin Hall angles.

**Alternatives.** Anomalous or stray-field Hall voltages, conversion at interfaces, or orbital currents from the Ti layer would each inflate θ.

**Standard practice.** State all inputs, measure interface resistance, give a range for λ (P-26).

**Strongest reading.** Under unstated assumptions an effective θ of this size reproduces two devices. The values appear only in S4; the abstract and conclusions do not use them, and p.8 declines to assign the mechanism, so no conclusion changes without them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4, Fig. S6b; C-004; C-007
- **Would settle it:** The full FEM inputs and a sensitivity analysis over λ, resistivity and interface resistance.
- **Summary:** The model inputs are not given, alternatives are not excluded, and the values are far above the cited literature for GeTe.

### C-07: Output rises from 3 to 24 mΩ

**Claim (verbatim).** "we increase the interconversion output signal from 3 mΩ to 24 mΩ" (Abstract; p.8)

**Internal evidence.** Table 2 gives means of 3.2 ± 0.8 (N=5), 9.8 ± 2.5 (N=4) and 19.8 ± 4.8 mohm (N=3; standard deviation). Fig. 4d shows the three sample 3 devices at 15, 20 and 24.5 mohm. The abstract and p.8 quote 24 (and 13 for sample 2), the value of the trace shown, against a typical value of 3 for sample 1. Mean to mean the factor is 6.2; the quoted pair implies 8. Welch test on Table 2: sample 1 against 3, t = 5.9 with about 2 degrees of freedom.

**Literature.** No outside source is needed.

**Alternatives.** The selection of the shown trace explains the difference between 24 and 19.8.

**Standard practice.** Quote the same statistic at both ends (P-22).

**Strongest reading.** The mean output at 100 nm rises from 3 to about 20 mohm; the best device reaches 24.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 4
- **Would settle it:** Restate with means and spreads, or best with best (4 against 24.5 mohm, a factor 6).
- **Summary:** 3 mΩ is about the mean of sample 1; 24 mΩ is the best of three sample 3 devices, whose mean is 19.8 ± 4.8 mΩ.

### C-08: Table 2 device statistics

**Claim (verbatim).** "Each value is the mean of the N devices measured for that condition, and the quoted uncertainty is the standard deviation over those devices." (Table 2 caption, p.7)

**Internal evidence.** Fig. 4d shows sample 2 at 100 nm at 12, 10, 9 and 7 mohm: mean 9.5, s.d. 2.1. Table 2 gives 9.8 ± 2.5, which follows exactly from 13, 10, 9, 7. The trace of Fig. 4b is 12.9 mohm and no point is plotted there. Sample 3 (15, 20, 24.5) reproduces 19.8 ± 4.8. Most points sit on whole or half numbers, which suggests rounding before plotting. The number of devices fabricated and the rule for counting one as working are not stated (yield 5-15 %).

**Literature.** No outside source is needed.

**Alternatives.** A plotting or transcription slip for one point.

**Standard practice.** Per-device table with exclusion rules (P-22).

**Strongest reading.** The table's means and spreads are right to within about 0.4 mohm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 4b,d
- **Would settle it:** A table of every device value and the exclusion criteria.
- **Summary:** The sample 2 entry does not follow from the points plotted in Fig. 4d.

### C-09: All samples measured at both sizes

**Check.** Fig. 4d has squares (250 nm) for samples 2 and 3 only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** Sample 1 has no 250 nm point.

### C-10: Ordering across samples and sizes

**Claim (verbatim).** "The signal increases systematically from sample 1 to sample 3, and is larger at 100 nm than at 250 nm as expected from the scaling demonstrated in Ref. [38]." (p.8; Fig. 4d)

**Internal evidence.** At 100 nm the ranges are 2-4, 7-12 and 15-24.5 mohm; at 250 nm 4-7.5 and 12-13 for samples 2 and 3. The size comparison cannot be made for sample 1.

**Literature.** Ref. [38] [C-001] shows the signal growing as the channel narrows.

**Alternatives.** Device-to-device selection at low yield.

**Standard practice.** Small N, with all points shown.

**Strongest reading.** The ordering holds for the devices reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-001
- **Summary:** At each size the samples do not overlap, and 100 nm exceeds 250 nm in samples 2 and 3.

### C-11: Sample 3 nearly twice sample 2

**Check.** The ratio is the same for means and shown devices. With N = 3 and 4 the uncertainty on the ratio is about ±0.7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Means give 19.8/9.8 = 2.0 and the shown traces 24.3/12.9 = 1.9.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
