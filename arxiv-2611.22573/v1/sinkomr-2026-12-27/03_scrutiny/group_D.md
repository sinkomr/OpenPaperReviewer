# Group D: Electrical anisotropy

### D-01: Anisotropy at 475 and 540 mJ/cm2

**Claim (verbatim).** "areas processed at 475 mJ/cm2 show an anisotropy factor ξ ~ 2 … By increasing the processing fluence up to 540 mJ/cm2, the anisotropy factor reaches values as high as ξ = 89" (Sec. 3.3)

**Internal evidence.** Values are given in the text only: no table, figure, I–V data or repeat. Sec. 2.3 gives an Ossila four-point probe with one spacing, 1.27 mm (an in-line array: the instrument's geometry, not stated in the paper [C-010, not opened]), on a 6 × 6 mm² isolated square, with a geometry correction entered in software. For an in-line array on an infinite anisotropic sheet both orientations read √(R∥R⊥), so anisotropy is invisible [C-001]; on a finite square it appears only through the boundaries. Methods topic 3 models this (assumed centred probe, aligned, uniform film): a measured ratio of 2, 8, 89 corresponds to a true R⊥/R∥ of about 6, 100, 1e4, with R∥ read too high by about 2, 9, 100 times.

**Literature.** The method follows [4], which uses the same device and gives no analysis converting the two probe readings into sheet-resistance components [C-002]. [4] does report a microprobe cross-check on FTO (R∥ 2.2e4 micro against 5.7e4 Ω/□ macro; ratio about 20 against 50), the authors' best support for the method. It was made on another material, its probe-geometry analysis is not given, and no such check is reported for ZnO. A factor of 2.6 in R∥ is also well below what the model below would predict for a macroscopic reading of 50, so the corrected values in this review should be held loosely. [4] also says a precise resistivity would need the ridge thickness and a fuller model like the one used for ITO [3], which was not read.

**Alternatives.** The measured ratios reflect both material anisotropy and probe-boundary geometry.

**Standard practice.** Anisotropic sheets need a van der Pauw, Montgomery or square-probe analysis [C-001] (P-26, P-3).

**Strongest reading.** The processed areas are electrically anisotropic, more so at 540 than at 475 mJ/cm2. The values are probe readings, not sheet-resistance components.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Sec. 3.3; C-001; C-002; C-010
- **Would settle it:** Montgomery or two-terminal bar measurements along and across the ripples on patterned strips.
- **Summary:** An in-line four-point probe on a square does not give the two sheet-resistance components.

### D-02: R∥ = 920 Ω/□, R⊥ = 7.5 kΩ/□ at 500 mJ/cm2

**Claim (verbatim).** "at 500 mJ/cm2, the sheet resistance values achieved are R□|| = 920 Ω·□-1 in the parallel direction and R□⊥ = 7.5 kΩ·□-1 in the perpendicular one" (Sec. 3.3)

**Internal evidence.** Single values without uncertainty. Sec. 2.3 gives an Ossila four-point probe with one spacing, 1.27 mm (an in-line array: the instrument's geometry, not stated in the paper [C-010, not opened]), on a 6 × 6 mm² isolated square, with a geometry correction entered in software. For an in-line array on an infinite anisotropic sheet both orientations read √(R∥R⊥), so anisotropy is invisible [C-001]; on a finite square it appears only through the boundaries. Methods topic 3 models this (assumed centred probe, aligned, uniform film): a measured ratio of 2, 8, 89 corresponds to a true R⊥/R∥ of about 6, 100, 1e4, with R∥ read too high by about 2, 9, 100 times. At 500 mJ/cm2 the model gives true R∥ near 105 Ω/□ and R⊥ near 10 kΩ/□ (calculation, conditional on the assumptions).

**Literature.** In-line arrays give the geometric mean on a large anisotropic sheet [C-001].

**Alternatives.** As D-01.

**Standard practice.** P-26, P-3, P-20.

**Strongest reading.** The probe reads about 8 times more resistance across than along the ripples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Sec. 3.3; C-001; C-002; C-010
- **Would settle it:** As D-01, on the same area.
- **Summary:** Probe readings, not sheet-resistance components; boundary geometry strongly shapes them.

### D-03: Factor 16 in R∥ explained by ridge cross-section

**Claim (verbatim).** "R□|| is only a factor 16 compared to that of the pristine material, which can be explained by the cross-sectional area diminution of the LIPSS regions." (Sec. 3.3)

**Internal evidence.** For conduction along ridges, R∥/R0 = 1/f, with f the remaining cross-section fraction. Image thresholding of Fig. 8(b) (489 mJ/cm2) gives ridge fraction about 0.6–0.7, so 1/f ≈ 1.5. Even rounded ridges (area π/4 of the bounding box, silica Fig. 7b) give f about 0.55. A factor 16 needs f ≈ 0.06; even the 671 mJ/cm2 image (f about 0.25–0.35) gives only 3–4. The pristine value for the sapphire film is not reported; 920/16 = 58 Ω/□ is close to the 61 Ω/□ of the same composition on glass (Table 2).

**Literature.** Not needed.

**The authors' best reply.** The ridge fraction from a top view is a width only; no cross-section of a sapphire sample is shown, so thinner ridges could lower f. The paper's own statements point the other way (ridge height like the pristine film on fused silica, Fig. 7b; ridges "apparently flat" on sapphire), but the height on sapphire is not measured. The claim is therefore judged not shown rather than contradicted.

**Alternatives.** Cracks, damaged ridge material, or the probe-geometry overestimate of D-02 could supply the excess. The last would give R∥ near 105 Ω/□, about 1.8 times 58, close to 1/f (hypothesis).

**Standard practice.** Measure ridge width and height, and R∥ by a geometry-independent method (P-17).

**Strongest reading.** Ridge narrowing accounts for only a small part of the reported rise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; Table 2; Fig. 7b
- **Would settle it:** Cross-section at 500 mJ/cm2 on sapphire and a bar-geometry R∥.
- **Summary:** Imaged ridge widths give about 1.5 times, not 16; ridge height on sapphire is not measured.

### D-04: About ten times anisotropy with small penalty

**Claim (verbatim).** "we have been able to produce electrically anisotropic surfaces with conductivities along the LIPSS about ten times higher than perpendicularly to them and with a relatively small penalty" (Sec. 4)

**Internal evidence.** The usable point is one reading: ξ ≈ 8 with R∥ 16 times pristine. Higher ξ (89) comes with R∥ > 150 kΩ/□. A 16-fold rise is not a small penalty on the numbers as reported.

**Literature.** In-line probing does not give the tensor components [C-001].

**Alternatives.** The true anisotropy may be much larger and the true penalty much smaller than reported (D-02), which the paper does not analyse.

**Standard practice.** No replicate, no uncertainty, one film and substrate (P-20, P-26).

**Strongest reading.** LIPSS processing of a 5 wt% film on sapphire produces anisotropic conduction with higher conductance along the ripples; its magnitude and penalty are not yet measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3; Sec. 4; C-001
- **Would settle it:** Tensor-resolved resistance on several areas per fluence.
- **Summary:** Anisotropy is real in the readings; its size and penalty are not established by the method.

### D-05: Easily generated large anisotropy, several times

**Claim (verbatim).** "enable using these structures to easily generate large electrical anisotropies over macroscopic regions with conductivities along the LIPSS several times larger than transversally." (Abstract)

**Internal evidence.** ξ goes from 2 to 89 between 475 and 540 mJ/cm2, a 14 % change in fluence, on one 5 wt% film on sapphire. "Easily" is not supported by so narrow a window without repeats. "Several times" is met by the 500 and 540 readings.

**Literature.** Under the probe model the true ratio is at least as large as the reading [C-001 and methods topic 3].

**Alternatives.** Fluence drift or film non-uniformity could move results across the window.

**Standard practice.** P-20, P-26.

**Strongest reading.** Anisotropic conduction with ratio of several or more was produced on one sapphire-substrate film over 6 × 6 mm².

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3; C-001
- **Would settle it:** Repeat across films and report the window.
- **Summary:** One film, one substrate, narrow fluence window.

### D-06: About a hundred times anisotropy

**Claim (verbatim).** "LIPSS processed surfaces show a strong electrical anisotropy, with conductivities along the LIPSS about hundred times larger than transversally." (Sec. 1)

**Internal evidence.** The Introduction says about a hundred, the abstract "several", the conclusion about ten. The only reading near a hundred is 89, at which R∥ > 150 kΩ/□, which the paper calls unusable.

**Literature.** Not needed.

**Alternatives.** The model of D-02 would put the true ratio at 500 mJ/cm2 near 100, but the paper does not argue this.

**Standard practice.** P-16.

**Strongest reading.** A reading of 89 was obtained at 540 mJ/cm2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; Sec. 3.3; abstract; Sec. 4
- **Would settle it:** State one value with its condition.
- **Summary:** Disagrees with the abstract and conclusion; the only value near 100 comes with R∥ above 150 kΩ/□.

### D-07: Electrical properties of ridges and feasibility

**Claim (verbatim).** "the generation and coherent propagation of LSF-LIPSS does compromise the electrical properties of the material remaining at the ridges and suggests that large area applications … are feasible." (Sec. 3.3)

**Internal evidence.** As printed the sentence says propagation "does compromise" the properties and in the same breath that applications are feasible; "not" seems to be missing, but the reading is unclear. R∥ is reported 16 times pristine.

**Literature.** None.

**Alternatives.** The properties of ridge material were not measured separately from geometry.

**Standard practice.** P-14.

**Strongest reading.** Some conduction along the ridges survives processing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Correct the sentence and measure ridge resistivity.
- **Summary:** The sentence is garbled and ridge properties are not separated from geometry.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
