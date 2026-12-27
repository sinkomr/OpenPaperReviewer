# Scrutiny, group D: In-plane sweeps

### D-01: In-plane ρxx is AMR

**Check.** Peak-to-peak 0.21 µΩcm (280 K) and 0.27 µΩcm (190 K). A small fourth harmonic remains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Dominant second harmonic.

### D-02: AMR magnitude

**Claim (verbatim).** "further confirming the AMR origin of the signal with AMR values of ∼ 0.3%" (p. 4)

**Internal evidence.** 280 K: (156.15-155.94)/155.94 = 0.13%. 190 K: (155.96-155.69)/155.69 = 0.17%. A value near 0.3% would need a definition as twice the peak-to-peak ratio, which is not given.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** None that changes the verdict.

**Standard practice.** See P-4.

**Strongest reading.** The AMR ratio is about 0.13–0.17% (reading uncertainty 0.01%).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b
- **Would settle it:** State the definition and values.
- **Summary:** Plotted data give 0.13–0.17%.

### D-03: M closely follows H

**Claim (verbatim).** "These results indicate that the magnetization closely follows the direction of the magnetic field, even at 190 K when the easy axis is almost out of the film plane." (p. 4)

**Internal evidence.** cos² dependence on φH tests the azimuth of M, not its elevation. The dotted curve of Fig. 3d reaches about 17°.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** None that changes the verdict.

**Standard practice.** Nothing further required.

**Strongest reading.** The azimuth of M follows the in-plane field closely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d
- **Would settle it:** Say azimuth.
- **Summary:** Holds for azimuth; the paper's own model leaves M up to 17° out of plane at 190 K.

### D-04: ρxx insensitive to tilt

**Claim (verbatim).** "the longitudinal resistivity is essentially insensitive to the tilt of the uniaxial anisotropy axis" (p. 4)

**Internal evidence.** With mz up to 0.3, mx² at φH=0 is reduced by about cos²17° = 0.91, a 9% change in the AMR term, so "insensitive" is not obvious.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** None that changes the verdict.

**Standard practice.** Nothing further required.

**Strongest reading.** The effect of the tilt on ρxx is probably small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Show simulated ρxx for θK = 0 and 5°.
- **Summary:** No simulation with different tilts is shown.

### D-05: Harmonic and square-wave shapes

**Claim (verbatim).** "At 280 K, the ρxy exhibits a nearly harmonic angular dependence, whereas at 190 K, it displays an approximately square-wave-like profile." (p. 4, Fig. 3c,d,f)

**Internal evidence.** Fig. 3f: 280 K first:second = 0.73:1; 190 K 1:0.22 with third about 0.07. A square wave has no second harmonic and a third of 1/3.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** None that changes the verdict.

**Standard practice.** See P-5.

**Strongest reading.** 190 K is mainly one-fold; 280 K is a mixture of one-fold and two-fold.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3d, 3f
- **Would settle it:** Correct the sentence.
- **Summary:** It is the 280 K trace that mixes two harmonics; the 190 K trace is a skewed sinusoid.

### D-06: First harmonic is AHE

**Claim (verbatim).** "The presence of the first harmonic component suggests a contribution from the AHE, indicating that the magnetization is not entirely on the film plane." (p. 4)

**Internal evidence.** This review's fit: second harmonic 0.115 and 0.14 µΩcm against half the in-plane AMR, 0.105 and 0.135 µΩcm. First harmonic 0.089 and 0.57 µΩcm, equal to mz of 0.05 and 0.31 for an AHE step of 1.85 µΩcm.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** An anomalous-Nernst or other thermoelectric term can also be one-fold; only dc current without stated reversal was used, though heating at 1 mA is likely small. Whether mz comes from tilt or from field misalignment is E-03.

**Standard practice.** See P-4.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-d
- **Summary:** Second harmonic matches the PHE expected from the AMR; the first has the size of a plausible AHE.

### D-07: In-plane field control of AHE, sign included

**Claim (verbatim).** "enabling in-plane field control over the out-of-plane anomalous Hall response, sign included" (Abstract)

**Internal evidence.** Fig. 3d goes from about +0.55 to -0.53 µΩcm between φH = 0° and 180°. At 280 K the total ρxy also contains a two-fold PHE of similar size. The polar sweep gives at the same two field directions, as labelled, only about +0.16 and -0.13 µΩcm at 190 K and ±0.03 µΩcm at 280 K, against ±0.09 µΩcm in-plane (E-02).

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** Out-of-plane field component from a tilted rotation plane (E-03).

**Standard practice.** See P-8, P-15.

**Strongest reading.** As the nominal in-plane field direction is rotated, a one-fold Hall component reverses sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 3c, 3d, Fig. 2d
- **Would settle it:** The field-misalignment test of E-03.
- **Summary:** The nominally in-plane sweep changes the sign of a one-fold Hall term; that the field was in plane and the control is intrinsic is not shown.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
