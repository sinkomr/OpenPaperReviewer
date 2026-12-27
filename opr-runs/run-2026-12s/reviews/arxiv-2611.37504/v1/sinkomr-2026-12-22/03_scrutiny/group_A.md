# Group A: Microcavity design and optical simulation

### A-01: Simulated resonances

**Claim (verbatim).** "The simulated transmission spectra exhibited cavity resonances at 588, 505, and 570 nm for the non-oxidized, thermally oxidized, and oxidized water-immersed microcavities, respectively" (SI p. 11; Fig. S5)

**Internal evidence.** A transfer-matrix calculation from the stated indices, 63/97 nm thicknesses and 6 + cavity + 10 structure gives 589.9, 506.5 and 570.5 nm (air on both sides), within 2 nm of the labels.

**Literature.** [5] uses the same transfer-matrix framework and six/ten-pair design [C-005].

**Alternatives.** Not relevant: this is a calculation from stated inputs.

**Standard practice.** Reproducible from the stated inputs. Separately, the plotted transmission exceeds 1 (methods, Topic 4), which affects heights, not positions.

**Strongest reading.** The resonance positions follow from the stated inputs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 11; paper: Fig. S5
- **Summary:** Independent transfer-matrix calculation reproduces the three positions.

### A-02: Device resonance placement

**Claim (verbatim).** "Using a simulation-guided design, the microcavity resonance was positioned near 570 nm under oxidized, water-infiltrated conditions" (arXiv abstract, sentence 3)

**Internal evidence.** The file shows where the simulation places the resonance (A-01). It contains no measured reflectance or transmission spectrum of any fabricated cavity.

**Literature.** [5] reports measured eigenmodes of 4.8–5.6 nm FWHM at 644 and 678 nm for other cavities [C-005]; it does not document this device.

**Alternatives.** A fabricated cavity can differ from design through index and thickness errors, incomplete infiltration or oxidation.

**Standard practice.** A measured spectrum of the oxidised, infiltrated device is the normal evidence (P-17).

**Strongest reading.** The design places a simulated resonance at 570 nm.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Note 2; paper: Figs. S5-S7
- **Would settle it:** A measured reflectance spectrum of the wet, oxidised cavity used for Raman.
- **Summary:** No measured spectrum of the device is in the posted file.

### A-03: Overlap with Raman range

**Claim (verbatim).** "to overlap the Raman-scattered wavelength range under 532 nm excitation" (arXiv abstract, sentence 3)

**Internal evidence.** Under 532 nm excitation, shifts of roughly 200–1700 cm⁻¹ scatter between about 538 and 585 nm, so a resonance at 570 nm (1253 cm⁻¹) lies inside that range. The calculated FWHM is 6–10 nm (depending on the surrounding media), covering roughly 1150–1350 cm⁻¹. It does not cover the 750 or 1635 cm⁻¹ bands used for the redox ratio (554.1 and 582.7 nm); that limit bears on A-06.

**Literature.** Bands of reduced cytochromes near 1127 and 1313 cm⁻¹ are listed in [C-007]; they scatter at 565.9 and 572.0 nm, on or next to the resonance.

**Alternatives.** Angle collection would blue-shift and broaden the collected resonance, which would still lie in the range. The optics are not stated.

**Standard practice.** The cavity response at each analysed band should be given (P-16; raised under A-06).

**Strongest reading.** As written: the designed resonance overlaps the Raman-scattered wavelength range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5c; paper: p. 14; C-007
- **Summary:** The simulated 570 nm resonance lies within the Raman-scattered range for 532 nm excitation.

### A-04: Field profile in the cavity

**Claim (verbatim).** "the electric-field distribution within the cavity was spatially nonuniform, with local maxima occurring near the interfaces between the defect layer and the adjacent DBRs" (SI p. 13; Fig. S7)

**Internal evidence.** Fig. S7 shows a node at the centre and maxima at the edges. A transfer-matrix field calculation at 570.5 nm reproduces this (|E|/|E incident| about 0.17 at centre, 2.7 at ±50 nm), as expected for a half-wave layer of the higher index.

**Literature.** No outside source bears on this claim.

**Alternatives.** None needed.

**Standard practice.** Absolute V/m values are not normalised to the incident wave (Topic 4).

**Strongest reading.** The relative profile is as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Summary:** Figure and independent calculation agree.

### A-05: Contrast and linewidth

**Claim (verbatim).** "the oxidized water-immersed microcavity exhibited a broader and more pronounced transmission resonance, consistent with reduced DBR reflectivity and weaker confinement of the cavity mode" (SI p. 13)

**Internal evidence.** Index contrast falls 0.83, 0.52, 0.37; the calculated FWHM is larger for water (6.1 nm, air exit) than for the others (4.1 and 3.6 nm), and peak transmission is highest.

**Literature.** No outside source bears on this claim.

**Alternatives.** Higher peak transmission also reflects lower absorption in the oxidised layers.

**Standard practice.** Calculation is reproducible.

**Strongest reading.** The water-immersed cavity has the broadest, strongest transmission peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5; paper: p. 11
- **Summary:** Reproduced by independent calculation.

### A-06: Electromagnetic basis for enhancement

**Claim (verbatim).** "These results provide an electromagnetic basis for interpreting the experimentally observed enhancement of Cytc Raman scattering as a consequence of resonant photon confinement and increased light–matter interaction within the pSi microcavity." (SI p. 14)

**Internal evidence.** Confinement is shown at the resonance wavelength only. In the transfer-matrix model (water, silicon substrate) the cavity mean |E|² relative to incident is about 4 at 570 nm, 0.38 at 554 nm, 0.59 at 583 nm and 0.19 at 532 nm: the excitation sits in the stop band (reflectance 0.86) and neither analysed band is resonant.

**Literature.** No outside source bears on this claim.

**Alternatives.** Enhancement relative to a noncavity film could instead come from surface area, protein loading, collection geometry or broadband mirror reflection of emission; none is examined in the file. In reply, the measured factor could refer to bands near 1127 or 1313 cm⁻¹ [C-007], close to the resonance; the file does not say which bands were enhanced.

**Standard practice.** Excitation- and emission-wavelength enhancement should be computed and compared with the measured factor (P-16).

**Strongest reading.** Simulation shows a confined mode near 570 nm; it can favour scattering near 1250 cm⁻¹. It does not by itself account for enhancement of the 750 or 1635 cm⁻¹ bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 14; paper: Figs. S5-S7; C-007
- **Would settle it:** Calculated enhancement at 532, 554 and 583 nm for cavity and control, compared band by band with measured factors.
- **Summary:** Confinement is shown at 570 nm, not at the excitation or analysed bands.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
