# Group D: Fabrication and measurement

### D-01: measured dimensions

**Check.** Fig. 4(a) shows one device. Pitch measured from a 600 dpi render (about 1.49 µm, ±0.03) matches L + G = 1.50 µm; the split between length and gap depends on the edge definition. The meaning of the quoted uncertainties is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The SEM image is consistent with the quoted dimensions.

### D-02: saturation at 8 T

**Check.** 8 T is several times µ0Ms (about 1.8 T), enough to saturate Co during the field step. It says nothing about the remanent state in which the fields were later measured; the cited [36] is a Co/Si multilayer study [C-016].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The field is far above the shape anisotropy; remanence is a separate question.

### D-03: NV stand-off of 350 nm

**Claim (verbatim).** "NV centers were located approximately 350 nm above the Co micromagnet to avoid fluorescence quenching induced by large stray fields" (p.8)

**Internal evidence.** The paper says the SNVM range is typically below 10 mT. Its own Fig. 4 simulation, which the calculation reproduces exactly at 350 nm, reaches 27 mT in By and 49 mT in Bz, so the stated height would not keep an ideal magnet within range. How the height was set or calibrated is not stated.

**Literature.** [38], cited for quenching, is an NV study of magnetic domain patterns [C-019]; only its abstract was read, which does not address the stand-off.

**Alternatives.** The true stand-off could be much larger, or the magnetization much smaller.

**Standard practice.** Calibrate the NV height and axis on a reference structure (P-13).

**Strongest reading.** A nominal stand-off of 350 nm was intended.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8, Fig. 4
- **Would settle it:** A height calibration, for example an approach curve or a fit to a known structure.
- **Summary:** The height is uncalibrated and the stated range and simulated fields do not fit together.

### D-04: three components from BNV

**Claim (verbatim).** "We obtained all three magnetic field components (Bx , By , and Bz ) using the method reported in Ref. [40]" (p.9)

**Internal evidence.** Only the converted maps are shown. NV axis, bias field, raw BNV, pixel size and filtering are absent.

**Literature.** [40] is an NV study that reconstructs spin structures from a field map [C-012]; reconstruction of components from one projection in a source-free plane is established, but depends on the axis direction and boundary handling.

**Alternatives.** A wrong axis angle or sign, or sign ambiguity of the ODMR splitting, would distort the components.

**Standard practice.** Show BNV beside the simulated projection (P-6).

**Strongest reading.** Components were computed by a standard method; their correctness cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9, Fig. 4
- **Would settle it:** The raw BNV map, NV axis angles and bias field.
- **Summary:** Raw data and reconstruction inputs are not given.

### D-05: measurements agree with simulations

**Claim (verbatim).** "these results using bilinear interpolation are in general agreement with micromagnetic simulations, as shown in Fig. 4(b)" (p.9)

**Internal evidence.** The colour scales of Fig. 4 differ by more than an order of magnitude. Read from the bars (mT): Bx simulated −19 to +19, measured −0.63 to +0.46; By −22 to +27, measured −0.5 to +1.2; Bz −49 to +49, measured −1.0 to +1.4. Ratios of spans are about 35, 29 and 41. Measured Bz is opposite in sign to the simulated panel at both outer ends and in the gap. The calculation shows the simulated panel has the Bz sign of a plane 350 nm below the magnets, while the NV is above, where the sign is reversed; so the sign mismatch probably comes from the simulated plane, not the magnet. The By pattern also differs: the upper magnet shows little of the positive lobe the simulation has. What does agree is the general lobe arrangement of Bx and, with the plane corrected, of Bz.

**Literature.** Reduced effective magnetization of tens of percent is reported for unprotected Co [C-005], far short of a factor of about 30.

**Alternatives.** Magnets largely demagnetized or multidomain at remanence; a stand-off of roughly 2 to 2.5 µm (calculation: |B| maxima fall to about 1.7 to 1.8 mT at 2 µm) instead of 0.35 µm; a units or calibration error in the NV processing. None is excluded.

**Standard practice.** Overlaid line cuts on a common scale, with a fitted magnetization and height (P-2, P-4).

**Strongest reading.** The measured maps show a weak field whose lobe pattern partly resembles that of two bar magnets. There is no quantitative agreement.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4b–d
- **Would settle it:** BNV line cuts and simulation on one scale, with calibrated height and a fitted magnetization.
- **Summary:** Measured fields are about 30 to 40 times smaller than simulated, and the Bz panels have opposite signs.

### D-06: field at the qubit plane also consistent

**Claim (verbatim).** "we can indirectly infer that the magnetic field distribution at the qubit location is also generally consistent with the simulation results" (p.9)

**Internal evidence.** The inference needs the source magnetization to match the model. It does not: fields at the measurement height are about 1/30 of the model (D-05). If the same magnetization applies 40 nm below, the peak gradient would be about 0.04 mT/nm (calculation: 1.06/30), a tenth of the 0.45 mT/nm criterion, and the effective range would be zero. A far-field map at 350 nm also cannot resolve structure on the tens-of-nanometres scale of the design.

**Literature.** [31] shows that non-uniform magnetization changes local fields [C-005].

**Alternatives.** If the shortfall is a measurement error (stand-off or calibration), the qubit-plane field is simply unmeasured.

**Standard practice.** Fit a magnetization model to the data and propagate it (P-7).

**Strongest reading.** Nothing is established about the qubit-plane field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4, p.9
- **Would settle it:** A measurement whose fitted magnetization reproduces the data, extrapolated to 40 nm.
- **Summary:** Taken at face value, the measured fields imply a qubit-plane gradient far below the design threshold.

### D-07: causes of the shortfall

**Claim (verbatim).** "the experimental results exhibit a non-ideal local distribution and a smaller strength of the stray magnetic field, which may be attributed to the following factors" (p.9)

**Internal evidence.** Multidomain structure, polycrystalline grains, oxidation, edge roughness and residues are listed; none is measured. The size of the shortfall is not stated.

**Literature.** [31] finds polycrystallinity and fabrication effects with roughly 23 % lower effective Ms for Co [C-005]. [30] is the Magpylib software paper and does not bear on these causes [C-009]; [41] concerns Hall-bar magnetometry of CoFe micromagnets [C-017].

**Alternatives.** Stand-off, NV calibration, and magnetization history after removal from the PPMS are not considered.

**Standard practice.** MFM, hysteresis loop of a witness film, or micromagnetics (P-5, P-11).

**Strongest reading.** These are candidate contributors of unknown size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.9; C-005; C-009; C-017
- **Would settle it:** M-H of a witness film and MFM of the measured device.
- **Summary:** No cause is tested, and the named ones are not shown able to give a thirtyfold shortfall.

### D-08: effect on addressability "to a certain extent"

**Claim (verbatim).** "These inhomogeneity-inducing factors affect the addressability to a certain extent, since the strength of the magnetic field gradient at certain positions may fail to meet the design specifications." (p.9)

**Internal evidence.** With fields about 30 times below the model, the specification would fail everywhere, not at certain positions (calculation as D-06).

**Literature.** Not applicable.

**Alternatives.** The measurement may be wrong (D-03).

**Standard practice.** Quantify the achieved gradient.

**Strongest reading.** Imperfections affect addressability; by how much is unquantified and, on the data shown, could be total.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p.9
- **Would settle it:** A gradient estimate from the measured data.
- **Summary:** The stated limitation greatly understates what the measured amplitudes imply.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
