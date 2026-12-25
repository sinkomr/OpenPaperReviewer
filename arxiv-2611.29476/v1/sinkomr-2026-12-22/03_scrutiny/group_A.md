# Scrutiny, group A: Fabrication and device architecture

### A-01: Patterned 4-inch wafers and chip maps show wafer-scale patterning

**Claim (verbatim).** "we demonstrate wafer-scale fabrication of all-2D, fully solid-state MSCs" (Abstract; Fig. 2c,e)

**Internal evidence.** Wafer photographs before and after VMT (Fig. 2c,e), SEM (Fig. 2d,f) and layer maps of a chip (Fig. 2h, S9) show both layers patterned over a 4-inch substrate.

**Literature.** Wet etching at wafer scale by the same process is reported in ref. 11 [C-002].

**Alternatives.** A photograph could hide local failures; no yield, die count or across-wafer electrical data is given.

**Standard practice.** Yield and device statistics would be normal (P-10); they are not needed for a demonstration of the process.

**Strongest reading.** Both layers can be patterned across a 4-inch wafer.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,e,h
- **Summary:** Patterned 4-inch wafers and chip maps show wafer-scale patterning; yield and across-wafer electrical spread are not reported.

### A-02: Spin coating

**Claim (verbatim).** "Both materials are solution-processable and can be independently patterned using microelectronics compatible fabrication techniques" (Abstract; Fig. 2a,b)

**Internal evidence.** Separate lithography steps are described in full (p.11-12) and the images show MXene without VMT on pads and VMT windows over the fingers.

**Literature.** Ref. 11 reports the MXene etch [C-002].

**Alternatives.** 'Compatible' could be read as contamination-free; Li, K and other ions from these layers are not assessed.

**Standard practice.** Standard for a process demonstration.

**Strongest reading.** The two layers are patterned with standard lithography tools; compatibility with active circuitry is not tested.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods, Fig. 2a-f; C-002
- **Summary:** Spin coating, lithography, wet etch and lift-off are shown to pattern each layer separately.

### A-03: Photograph and SEM images show continuous patterned films

**Check.** Visual coverage is evident in Fig. 2c and SEM; ellipsometry maps are of single chips, so the statement is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Summary:** Photograph and SEM images show continuous patterned films; no quantitative across-wafer uniformity.

### A-04: Fitted Ti 2p spectra differ modestly between pad and treated electrode

**Check.** The electrode spectrum gains TiOF and somewhat more TiO2 components while the carbide peaks remain; at 20 min (Fig. S8b) the oxide dominates. Component fractions are not tabulated, so 'minor' is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, S8
- **Summary:** Fitted Ti 2p spectra differ modestly between pad and treated electrode, in contrast to the 20 min exposure.

### A-05: AFM

**Claim (verbatim).** "The resulting devices showcase an active stack of only 28 nm thick" (Abstract; p.5, p.9; Fig. 2h, S15)

**Internal evidence.** AFM profiles (S15) give about 8 nm bare MXene and heights on the fingers of about 17-28 nm, falling across the electrode, so 28 nm is the upper end; lift-off edges reach about 40 nm (±3, read from Fig. S15). Ellipsometry maps give about 20 nm VMT.

**Literature.** No outside source is needed.

**Alternatives.** Lift-off edge ridges and lateral thickness gradients make the value a central-region typical value, which the text says.

**Standard practice.** Two independent thickness methods (P-7). No uncertainty is quoted (P-2), a minor omission.

**Strongest reading.** A central-region stack of about 28 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, S15, 4c
- **Summary:** Ellipsometry gives roughly 8 nm MXene plus 20 nm VMT; AFM heights of about 17-28 nm are consistent with a stack no thicker than stated.

### A-06: No liquid or gel is added

**Claim (verbatim).** "fully solid-state MSCs by combining conductive Ti3C2Tz MXene electrodes with a natural vermiculite (VMT) clay solid electrolyte" (Title; Abstract)

**Internal evidence.** No liquid or gel electrolyte is applied (Methods). The film is dried for only 15 s at 150 °C. Capacitance falls from 96 to 7 µF/cm2 on heating in air and recovers on cooling (S24), and the paper attributes this to water. Fig. S22 shows that e8 without VMT already has a capacitive impedance whose imaginary part at the last point (about 1.11e6 Ω) is as large as with VMT (about 1.0e6 Ω); frequencies are not given.

**Literature.** Shao et al. report conduction in water-hydrated, ion-exchanged vermiculite [C-003].

**Alternatives.** Conduction through adsorbed or interlayer water on MXene and SiO2, with or without VMT, could give part of the response; no CV or GCD of a bare or VMT-free device is shown.

**Standard practice.** A blank device (P-3) and humidity control (P-14) are needed to assign the storage to the VMT electrolyte.

**Strongest reading.** An MSC with no added liquid, using a hydrated VMT film that changes its impedance strongly; its charge storage depends on retained or ambient water.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S22, S24, p.7
- **Would settle it:** CV/GCD of identical devices with and without VMT, in dry gas and at set relative humidity.
- **Summary:** No liquid or gel is added, but capacitance depends on ambient hydration and the electrolyte's role is not isolated from the bare-electrode response.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05
- Registry changes made in this phase: none
