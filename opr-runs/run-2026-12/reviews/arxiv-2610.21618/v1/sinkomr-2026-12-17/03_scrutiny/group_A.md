# Group A: Device, protocol and data processing

### A-01: Device stack and area

**Check.** The stack and the area are stated in Sec. 2 and the schematic of Fig. 1a agrees; fabrication details are deferred to Ref. [22], which I could reach only at the level of its bibliographic record (see `04_references/ref_22.md`). No thickness, composition (Mg fraction "not known precisely", p. 3) or morphology data are shown here. The claim is a description of the samples and is consistent throughout (Fig. 1a, Sec. 2, S5 model).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stack and area are stated consistently; fabrication evidence is deferred to an unopened reference.

### A-02: Per-pulse photocurrent as the mean of retained samples

**Claim (verbatim).** "The value assigned to each pulse is the mean of the samples taken while the LED is on; samples below 50 % of the local bright level (LED rising edge, or sample taken after the LED switched off) are excluded" (Sec. 2, p. 2; S3)

**Internal evidence.** The rule is described in Sec. 2 and S3 and applied to every run, and Fig. S3 shows the raw samples of the two runs of Fig. 1b. Read at 300 dpi (+/- 20 nA): in the 365 nm run the 3 to 5 samples of a block spread from about 570 to about 950 nA at late pulses (the lowest sample stays near 570-600 nA, the highest rises from about 700 to about 950 nA); in the 455 nm run the highest samples fall from about 650 to about 570 nA while a lower cluster falls from about 450-490 nA to about 300-340 nA after pulse 33. The samples of one pulse therefore differ by up to a factor 1.6, so the pulse is not at a plateau during sampling. The extracted means (600 to 820 nA and 611 to 480 nA) follow the movement of these sample groups. If only the highest sample of each 455 nm block were used, the decrease would be about 12 %, against 22 % for the mean. Nothing is shown about the response time of the device or the sampling phase relative to the LED edges, and the 50 % threshold (about 300 nA) lies just below the lowest 455 nm cluster.

**Literature.** None needed.

**Alternatives.** A change of the response kinetics (rise time) or of the sampling phase, not of the steady current, would change the mean in the same way; the first two pulses are excluded for exactly this timing instability (A-03). The paper does not exclude it by a measurement with a longer pulse or a fixed-phase sample.

**Standard practice.** A pulsed photocurrent is normally reported at a stated phase on the plateau, with the response time given (P-24, P-9, P-11). The sign of the changes is visible in every sample group, so the direction does not depend on the rule; the size does.

**Strongest reading.** The pulse-averaged current, as defined, rises and falls as reported; that it equals the steady-state photocurrent is not shown, and the magnitudes depend on which samples count.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, p. 21; Sec. 2, p. 2
- **Would settle it:** repeat a train with pulses long against the response time (or with samples at a fixed phase on the plateau) and report the steady-state current and the response time before and after the train.
- **Summary:** Rule is disclosed and uniform, but Fig. S3 shows samples within one pulse spanning a factor 1.6, so sizes depend on sampling.

### A-03: First two pulses excluded, reference is pulses 3 to 5

**Check.** The exclusion is disclosed in Sec. 2, in the legends (open symbols) and in S3 with the supporting sample patterns of Fig. S3 (pulses 1 and 2 of the 365 nm run read about 545 and 745 nA against about 565 to 635 nA for pulses 3 to 5, which supports the statement that they are not comparable). The same rule is applied to every run. The cost is that the first pulses, where a synapse is usually characterised (paired-pulse facilitation), are not available; the paper says so in Sec. 4. For the 365 nm train the reference (pulses 3 to 5) is itself on the rising part of the curve, so the relative change depends on that choice by a few per cent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Exclusion rule is disclosed, applied to all runs and backed by Fig. S3.

### A-04: Photon fluxes

**Claim (verbatim).** "The maximum photon flux available at the sample was 3.1 × 1014 photons cm−2 s−1 at 365 nm (0.17 mW cm−2) and 1.5 × 1015 photons cm−2 s−1 at 455 nm (0.66 mW cm−2). For the comparison of the two wavelengths, both fluxes were set to 3.2 × 1014 photons cm−2 s−1." (Sec. 2, p. 2)

**Internal evidence.** Conversions agree: 3.1e14 photons cm-2 s-1 at 3.40 eV is 0.169 mW cm-2; 1.5e15 at 2.73 eV is 0.656 mW cm-2. The equal flux 3.2e14 is 3 % above the stated 365 nm maximum; Fig. 6a (batch B) uses power densities up to 5.61 mW cm-2, 8.5 times the stated 455 nm maximum. How the fluxes were measured (detector, calibration date, uncertainty, spot uniformity) is not stated (P-5).

**Standard practice.** A flux calibration with a traceable detector and an uncertainty is usual; a 3 % discrepancy is within any plausible calibration uncertainty and does not touch effects of 20 to 40 %.

**Strongest reading.** The fluxes are nominally equal to within an unstated uncertainty of at least a few per cent; the power range of batch B is not explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 2; Fig. 6a, p. 11
- **Would settle it:** state the calibration instrument and uncertainty, and the light source and maximum power used for batch B.
- **Summary:** Conversions agree, but no calibration or uncertainty is given and equal flux exceeds the stated maximum by 3 %.

### A-05: Reproduction over devices

**Claim (verbatim).** "The qualitative behaviour is reproduced over the devices which we fabricated, but the crossover photon energy changes between the two fabrication batches." (Sec. 4, p. 14)

**Internal evidence.** The paper does not say how many devices were measured. Batch A results (Figs 1, 2, S2, S3) are said to come "on the same device" (p. 4); the flexible result is "a single device and one measurement per bending state" (p. 11); the batch B experiments are described for "a batch B device" (pp. 5, 9, 10). The paper itself states that "a statistical study of the device-to-device and batch-to-batch dispersion remains to be done" (p. 14). Between batches the 455 nm response has the opposite sign (Fig. 1b vs Fig. 3a, Fig. 5a,b), so "the qualitative behaviour" is reproduced only if it is taken to mean "short wavelengths potentiate, long wavelengths erase or depress", which is not what the sign of the 455 nm change shows.

**Strongest reading.** Two batches, each represented by one device in the shown data, show potentiation at the shortest wavelength; the sign at 455 nm differs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, p. 14; Fig. 1b, p. 4; Fig. 5a,b, p. 9
- **Would settle it:** the number of devices measured per batch and the same measurement on at least three devices per batch.
- **Summary:** The number of devices is not given; the stated limitation caps this at Minor.

### A-06: External quantum efficiency about 15 %

**Check.** Recomputed: 600 nA / (3.2e14 cm-2 s-1 x 0.08 cm2 x 1.602e-19 C) = 14.6 %, matching "about 15 %" under the stated assumption that the whole area is illuminated. Evidence that the area is uniformly illuminated is not given, and the same figure is used to calibrate the SCAPS model (S5: 12.2 to 15.1 %). At the higher flux, the first-pulse photocurrent of 455 nm trains in Fig. 2b,d is about 600 to 640 nA at 1.5e15, which is an EQE of about 3 %; the paper's remark that the EQE "is decreasing at higher flux" (p. 8) is consistent and implies that the photocurrent is far from proportional to flux (see Methods topic 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** EQE of 14.6 % recomputed from the stated flux, area and current.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03 (all plasticity magnitudes), A-04 (B-10, A-06)
- Registry changes made in this phase: none
