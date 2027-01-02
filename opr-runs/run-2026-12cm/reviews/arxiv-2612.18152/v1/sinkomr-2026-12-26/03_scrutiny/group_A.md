# Scrutiny, group A: devices and drive

### A-01: wafer-scale fabrication

**Check.** Sec. IV gives the layer stack (200 nm Cu, 10 nm Pt, 800 nm Py, Bosch-etched 30 um aperture); Fig. 1(b) and the Fig. 2(a) inset show fabricated devices. No yield statistics are given, which the claim does not need.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV, Fig. 1(b)
- **Summary:** Process flow is described and two fabricated geometries are imaged.

### A-02: pole-piece size

**Claim (verbatim).** "The fabricated lateral dimensions of the magnetic pole pieces are in the range of 10 – 100 µm." (Sec. II B; also Sec. I ('several tens of µm across') and Sec. III)

**Internal evidence.** Measured from the source figures (reading uncertainty about 10%). Fig. 2(a): the scale bar is 300 um; the yoked pole piece is about 0.8 mm across and its central bar about 0.2 mm wide. The caption of Fig. 2 says panels (b) and (c), the deflection and FMR data, use the same pole-piece geometry. Fig. 1(b): the two outlined Py pole pieces are each about 200 um by 140 um on a 250 um scale bar. Neither is within 10-100 um. No figure shows a device in that range with data.

**Literature.** Not a literature question.

**Alternatives.** The range might refer to the pole gap or to devices fabricated but not shown (30 um apertures are stated). The sentence says pole pieces, and no data from such a device are identified.

**Standard practice.** Device dimensions are part of the sample description and should match the images (P-2).

**Strongest reading.** Not counted as headline: the abstract says only um-sized, which E-03 covers, and no headline result depends on the 10-100 um range. The devices are lithographically made, planar, sub-millimetre electromagnets, far smaller than conventional TEM deflection coils. The 800 nm height is as stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a) inset, scale bar 300 um; Fig. 1(b), scale bar 250 um
- **Would settle it:** A dimensioned micrograph of every device used for Figs. 2, 4 and 5, and of any 10-100 um device with its own data.
- **Summary:** The imaged and characterized devices are several hundred micrometres across, not 10-100 um.

### A-03: other multipoles

**Claim (verbatim).** "various planar multipole designs — such as dipoles, quadrupoles, and higher-order multipoles with arbitrarily shaped pole pieces — can be fabricated with high precision" (Sec. II A)

**Internal evidence.** Only dipoles (open and yoked) appear. No quadrupole or higher-order device is shown, and 'high precision' has no tolerance or overlay figure.

**Literature.** Huber et al. built and ran a quadrupole micro-optic by a different (self-assembly) route [C-001].

**Alternatives.** None needed.

**Standard practice.** A capability claim would normally show one example beyond the dipole (P-4).

**Strongest reading.** Dipoles of two layouts were fabricated; the planar process should extend to other pole shapes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(b), 2(a)
- **Would settle it:** Images and deflection data of a fabricated quadrupole or higher multipole.
- **Summary:** Only dipoles are shown; other multipoles are a reasonable expectation, not a demonstration.

### A-04: RF matching

**Claim (verbatim).** "A 50 Ω series resistor is added on the PCB, which, together with the negligible impedance of the Cu strip, provides radio-frequency (RF) impedance matching." (Sec. II A)

**Internal evidence.** No S-parameters, no measured current, no calibration of the line. The chip is wire bonded to a PCB and reached by coaxial cables and feedthroughs. Estimate: a bond wire has about 1 nH per mm, so |Z| = 2*pi*f*L = 2*pi*(3e9 Hz)*(1e-9 H) = 19 ohm per mm, against a 50 ohm load. Two or more millimetres of bond wire give a reflection large enough to change the strip current strongly with frequency. The estimate is the reviewer's; bond lengths are not stated.

**Literature.** A comparable RF-biased TEM experiment reports monitoring the drive with a directional coupler and adding an attenuator to suppress standing waves from the unmatched sample [C-002].

**Alternatives.** A well-matched line with short bonds is possible; nothing in the paper shows it.

**Standard practice.** RF devices are characterized by reflection or delivered current over the band used (P-5).

**Strongest reading.** A 50 ohm series resistor gives nominal matching at low frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II A, Sec. IV (only a nominal current is given); C-002
- **Would settle it:** S11 of the mounted chip and holder, or the measured strip current, from 1 MHz to 5 GHz.
- **Summary:** No reflection or current measurement is shown, and bond wires are not negligible at GHz, so the current versus frequency is unknown.

### A-05: drive current

**Claim (verbatim).** "This enables driving currents of several hundred mA through the Cu strips at GHz frequencies" (Sec. II A)

**Internal evidence.** Sec. IV states a nominal amplitude of 125 mA for the deflection sweep. No data at several hundred mA and no current measurement appear.

**Literature.** None cited.

**Alternatives.** The generator setting may overstate or understate the strip current through mismatch (A-04).

**Standard practice.** Quote a measured current (P-5).

**Strongest reading.** Currents of order 100 mA were nominally applied.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV (nominal 125 mA only)
- **Would settle it:** Measured current in the strip at the highest drive level and frequency.
- **Summary:** Only a nominal 125 mA generator setting is documented; no current at GHz is measured.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
