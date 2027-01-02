# Scrutiny: group D, Chiral domain walls and quantum geometry

### D-01: Identification as chiral domain walls

**Claim (verbatim).** "Observation of metastable chiral domain walls in a topological magnet" (Title; Abstract; Results, p.8-9)

**Internal evidence.** Every measurement is a spatially averaged, out-of-plane magnetization signal from a spot of about 1 µm. Nothing measures in-plane order, winding number, wall radius, or the charge dipole of Fig. 4a,b, which are illustrations. The identification is by elimination ('likely corresponds', 'We propose') plus one slope comparison (D-05). The title states it as observed.

**Literature.** Charged textures in Chern ferromagnets are established theory [C-008]; that shows plausibility, not presence. Domain walls in tMoTe2 have been treated theoretically, with an energy of about 2.7 meV per moiré cell [C-006].

**Alternatives.** Pinned ordinary domains, skyrmion or bubble textures without the proposed mechanism, a competing magnetic order near D = 0. None is tested by a discriminating measurement.

**Standard practice.** P-17 asks for a signature specific to the proposed texture.

**Strongest reading.** The data show a long-lived magnetic state; chiral domain walls are one hypothesis for it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1-4 contain no spatial, chirality or in-plane-order measurement
- **Would settle it:** Phase- or spin-texture-resolved imaging, or a probe whose signal changes with winding number, showing closed walls with in-plane winding.
- **Summary:** No measurement is sensitive to winding, chirality, wall size or the proposed charge dipole.

### D-02: Quantum-geometric origin of metastability

**Claim (verbatim).** "Their metastability arises from the interplay between the topological winding in real space and the quantum geometry of the parent bands in momentum space through a universal mechanism." (Abstract)

**Internal evidence.** The arXiv version gives only the SI title; the listing shows no ancillary files. cG is never given a number. 'Universal' is not tested: one material, one filling.

**Literature.** The cited works on polarization in inhomogeneous crystals were not opened.

**Alternatives.** Anisotropy, pinning or competing order could set the barrier without any geometric term.

**Standard practice.** P-14.

**Strongest reading.** A proposed mechanism.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supplementary Information heading only, p.27
- **Would settle it:** Supply the derivation and parameters; test the predicted dependence on a system where quantum geometry is tuned.
- **Summary:** The derivation and parameters are in Supplementary Information that is not in the posted paper.

### D-03: Dipole energy scaling

**Claim (verbatim).** "The dipole-dipole repulsion then yields an energy ∼ 𝑁𝑤2 𝑐𝐺2 /𝑅 for a chiral domain wall with radius 𝑅" (Results, p.9; Fig. 4c)

**Internal evidence.** Dimensional check: a local line-dipole self-energy scales as p² times the wall length 2πR. With p ∝ cG only, as the text says, that is ∝ R (a tension correction), not 1/R. Nw² cG²/R follows if p ∝ Nw cG/R, which is natural for a response to the winding gradient but is not what the sentence says. A nonlocal dipole-dipole sum also gives a ln R factor. Fig. 4c omits the Zeeman term that the text includes.

**Literature.** Nothing opened settles it.

**Alternatives.** Not applicable.

**Standard practice.** P-14.

**Strongest reading.** E ∝ Nw²cG²/R if the dipole density itself scales as Nw/R.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results, p.9
- **Would settle it:** The derivation, including the dependence of the line dipole density on Nw and R and any term linear or logarithmic in R.
- **Summary:** As stated in the main text the scaling does not follow; the derivation is not available.

### D-04: Measured T* slope

**Check.** Reading Fig. 4d (4.09, 3.92, 3.75, 3.75, 3.59, 3.50 K; ±0.02) and fitting gives 4.6 ± 0.5 K/T, matching '≈ 5'. The rule that turns ED Fig. 10 traces into T* is not stated, so the individual error bars cannot be checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** A linear fit to the six points gives 4.6 ± 0.5 K/T.

### D-05: Agreement with theory slope

**Claim (verbatim).** "in quantitative agreement with the theory estimated slope of 4 ~ 6 K/T (Fig. 4d, see Methods for details)" (Results, p.9)

**Internal evidence.** Only the slope is predicted; the shaded band's offset is placed around the data. cG comes from ref. 58 ('To appear'). Order-of-magnitude check (assumption: Arrhenius escape, ln(τ/τ0) = 11 to 18): dT*/dB = Ng µB/(kB ln(τ/τ0)) gives 5 K/T for a moment change Ng of about 80 to 135 µB. Any magnetic texture whose barrier involves that moment change would do that.

**Literature.** Ref. 16 gives the wall energy [C-006]; it does not give cG.

**Alternatives.** Zeeman lowering of the barrier of an ordinary pinned domain.

**Standard practice.** P-5, P-14.

**Strongest reading.** A measured slope of about 5 K/T.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Methods, Quantitative comparison
- **Would settle it:** Publish the calculation and parameter list, predict T* itself and not only its slope, and show what a geometry-free wall model gives.
- **Summary:** The calculation is not available, and a field slope of this size does not single out this mechanism.

### D-06: Doping sensitivity explained

**Claim (verbatim).** "This picture also naturally explains the sensitive doping dependence of chiral domain walls, as the bound charge dipole is no longer stably definable for locally charge compressible systems." (Results, p.9)

**Internal evidence.** No calculation of screening by doped carriers is given in the main text.

**Literature.** Nothing needed.

**Alternatives.** Pinning, anisotropy and stiffness also vary with filling; any texture tied to the incompressible state would behave so.

**Standard practice.** P-14.

**Strongest reading.** A consistent qualitative argument.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i
- **Would settle it:** Compare the predicted screening with the measured compressibility against filling.
- **Summary:** The dependence is observed; the explanation is not tested.

### D-07: Low and high D differ in topology

**Claim (verbatim).** "Therefore, the most probable qualitative difference between the two states is their different topology." (Methods, Quantitative comparison, p.22)

**Internal evidence.** D1's Streda measurement is at D = 0 only (ED Fig. 1). The D = 60 mV/nm state has similar hysteresis and Tc (Fig. 3c,d).

**Literature.** Transport on 3.7° to 3.9° tMoTe2 finds the ν = -1 QAH state up to about 120 to 150 mV/nm [C-002], [C-003], [C-004], above 60. Ref. 47 predicts a field-driven transition, without fixing the field for this device [C-012]. In the sample imaged in ref. 57, the Chern-gap signal stays finite up to the first-order transition where magnetization vanishes [C-009]. On D1 itself, optical switching works for -90 to 40 mV/nm and the authors of that study link the limit to the gap closing [C-005]; this favours the paper's reading but is not a measurement of topology.

**Alternatives.** A change in anisotropy, pinning or optical response with D, with no change in Chern number.

**Standard practice.** P-18.

**Strongest reading.** The two D values differ in a way that matters for the slow component.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004; C-005; paper: Fig. 3c,d
- **Would settle it:** Measure the Chern number (Streda slope) on D1 at D = 60 mV/nm.
- **Summary:** No Chern number is measured at 60 mV/nm, and transport on comparable devices finds the QAH state there.

### D-08: Window matches quantized transport

**Claim (verbatim).** "Interestingly, this region of phase diagram matches with the parameter space showing well quantized topological transport" (Introduction, p.3)

**Internal evidence.** No transport data or citation accompanies the sentence.

**Literature.** At ν = -1 quantized transport extends to about 150 mV/nm in a 3.9° device [C-002], to about 120 mV/nm at 3.7° [C-003], and beyond 100 mV/nm in the Fig. 1 maps of the paper's ref. 50 [C-004]. These are other devices and their D calibrations may differ, hence Medium confidence.

**Alternatives.** Not applicable.

**Standard practice.** P-18.

**Strongest reading.** The window lies inside the quantized region; it does not match it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004
- **Would settle it:** Cite the transport data meant, with its device and D calibration, or measure transport and dynamics on one device.
- **Summary:** Published transport shows quantization over a much wider D range than -60 to 40 mV/nm.

### D-09: Match to first-order transition

**Claim (verbatim).** "which matches quantitatively with the first order topological transition from theory." (Methods, Quantitative comparison, p.22)

**Internal evidence.** No transition field, uncertainty or conversion from interlayer potential to D is stated.

**Literature.** Transport on a comparable device finds a continuous transition near 150 mV/nm [C-002], not a first-order one near 40 to 60.

**Alternatives.** Not applicable.

**Standard practice.** P-18.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ref. 58 is 'To appear'; C-002
- **Would settle it:** Release the Hartree-Fock phase diagram with the D conversion and transition field.
- **Summary:** The theory is unpublished; no transition field is given to compare.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
