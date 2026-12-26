# Group B: Design

### B-01: Front end and contactless transition as designed

**Check.** A description of the design, drawn in Fig. 2b,c. Performance of the transition is judged under B-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An accurate statement of the intended optical path.

### B-02: Out-of-plane, planar, scalable layout

**Claim (verbatim).** "To maximize packing density, the filterbanks are oriented out of the focal plane, and an E-plane bend in the output from the cavity filters enables a planar and scalable construction." (Abstract)

**Internal evidence.** Fig. 2a,d,f and the field simulation in Fig. 3a show the geometry. No multi-wafer stack has been built.

**Literature.** An independent group makes the same footprint argument for out-of-plane waveguide filterbank cards (about 5 × 100 mm² per 20-filterbank card) [C-010].

**Alternatives.** Wafer-to-wafer alignment and Nb coverage could limit scaling; not yet tested.

**Standard practice.** Footprint per spectral pixel stated in numbers would be good to have.

**Strongest reading.** The geometry is planar-fabricable and frees focal-plane area.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-010
- **Summary:** A geometric design property; buildability of the stack is still to be shown.

### B-03: Choke prevents leakage with misalignment or gap

**Claim (verbatim).** "We designed a contactless choke to prevent signal leakage between two waveguides even if they are misaligned or present a gap." (§2.1)

**Internal evidence.** Fig. 5a: with the flange, |S21| stays within about ±0.05 dB of 0 for 10–50 µm gaps except near 160 GHz, where it falls by 0.18, 1.17 and 2.55 dB. Lateral or angular misalignment was not varied; S11 and leakage were not measured.

**Literature.** A WR03 pin-flange of the same principle was tested with 30–100 µm gaps [C-013, abstract].

**Alternatives.** The central circular boss alone may do much of the work, as in a conventional choke; no control separates pins from wall (P-3).

**Standard practice.** Gap, tilt and offset sweeps with S11 and S21, compared with a plain and a choke flange (P-8).

**Strongest reading.** For 10–50 µm axial gaps the flange keeps transmission near the no-gap value over 110–170 GHz except around 160 GHz.

The severity rests on lateral and angular misalignment, which the claim names and no measurement varies; the paper states the 160 GHz dip itself.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3, Fig. 5a
- **Would settle it:** S11 and S21 against lateral offset and tilt, and at gaps up to the expected cryogenic value.
- **Summary:** Shown for small axial gaps outside 160 GHz; misalignment untested.

### B-04: Gap-waveguide stop condition

**Check.** The textbook statement of the gap-waveguide principle for an ideal artificial magnetic conductor; a finite pin surface satisfies it only over a stop band set by pin height, period and gap, which the paper does not compute. The WR03 adapter in [13] rests on the same principle [C-013, abstract].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct for an ideal magnetic conductor surface.

### B-05: TE101 because b < a < d

**Claim (verbatim).** "The dominant resonant mode is the TE101 mode, since b < a < d." (§2.2)

**Internal evidence.** The built WR6 cavity is 1 mm × 1.573 mm (§4.2). With a = 1.651 mm (guide broad dimension) and d = 1.573 mm, f101 = (c/2)·sqrt(1/a² + 1/d²) = 131.6 GHz, matching a Fig. 4 channel near 130 GHz; here d < a. In general d < a for every channel above c/(√2·a) = 128.4 GHz (calculation; assumes the cavity keeps a = 1.651 mm and that b = 1.0 mm).

**Literature.** Standard cavity theory: TE101 is lowest when b is the smallest dimension.

**Alternatives.** None.

**Standard practice.** State the cavity's three dimensions (P-6).

**Strongest reading.** TE101 is dominant because b is the smallest dimension.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.2, §4.2, Fig. 4
- **Would settle it:** a table of cavity a, b, d per channel.
- **Summary:** Right mode; the stated ordering fails for the upper part of the band.

### B-06: KID design adopted from SPT-3G+

**Check.** The SPT-3G+ 220 GHz MKIDs use an aluminium inductor that acts as the absorber under a feedhorn-coupled waveguide [C-015], as the paper says. Matching in the SWISS waveguide is a plan; no simulation is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited detector is as described; its use here is a plan.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
