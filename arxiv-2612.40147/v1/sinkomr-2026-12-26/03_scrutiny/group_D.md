# Phase 3: Group D

### D-01: Electrodes raise or lower alpha by chirality

**Claim (verbatim).** "the electrodes cause a pronounced decrease or increase in α depending on the chirality" (p.4, Fig. 4b)

**Internal evidence.** Fig. 4b, read with its two y-axes: at E11 = 0.930, 0.977, 0.995, 1.015 eV, α with electrodes is 0.2, 0.95, 11.0, 12.5 (left axis, 0-13) and without is 1.4, 3.0, 1.45, 0.02 (right axis, 0-3.5). The signs of the changes follow. The magnitude for (12,1) with electrodes does not agree across figures: Fig. 1e gives 1.0/0.44 = 2.3 ± 0.2 (E22 taken at 1.54 eV), the data curve in Fig. 4a gives about 5, the Gaussian fit drawn in Fig. 4a about 10, and Fig. 4b 12.5. The paper does not say whether the (12,1) spectrum in Fig. 4a is from the Fig. 1 device. The drawn fit, which lies well below the E22 data, is close to the plotted 12.5. Fig. 4f (same map as Fig. 1d) shows strong E11 at 1.54 eV. For (11,3) no E22 feature is visible in Fig. 4a, so its α of 11 is poorly constrained. The E11 values plotted for the no-electrode set do not match Fig. 4e (1.046 eV, plotted at 1.015).

**Literature.** The earlier chirality series without electrodes reports a strong EA resonance in (10,5) and none resolved in (12,1) [C-002], in line with the no-electrode points.

**Alternatives.** Device-to-device differences (interface gap, WSe2 coverage, strain); the two (12,1) samples differ in E11 by about 28 meV. α is a ratio and also moves when E22 changes.

**Standard practice.** P-4, P-7: fit procedure, uncertainties and number of devices are not given; each point appears to be one device.

**Strongest reading.** In these samples α differs between devices with and without electrodes, lower for two E11 values and higher for two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Fig. 4a,b; C-002
- **Would settle it:** Several devices per chirality, with fitted spectra and uncertainties, or the same device measured before and after adding a contact.
- **Summary:** Direction of change is visible; the size is uncertain and the comparison is between single different devices.

### D-02: (10,5) without electrodes is resonant

**Check.** Fig. 4c: E11 and the low-energy peak are both strongest at 1.64 eV excitation; this matches the (10,5) resonance reported without electrodes [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-002
- **Summary:** Matches the published resonant case.

### D-03: (10,5) with electrodes is type-I

**Check.** Fig. 4d shows E11 maxima at both 1.59 and 1.66 eV with a smaller EA/E22 ratio and no clear low-energy peak, on a much weaker signal (scale 80 against 1000 counts/s) with a broad background above 1.05 eV. Detuned type-I bands would give this; so would poor coupling between tube and flake or added nonradiative loss in this device. No band offset is measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Before-and-after measurement on one device, or an independent band-offset probe.
- **Summary:** Consistent with type-I, not specific to it.

### D-04: (12,1) without electrodes shows no A resonance

**Check.** Fig. 4e: the main peaks are resonant near 1.54 eV with no clear EA resonance, as reported for type-II (12,1) heterostructures [C-002][C-003]. Faint emission near 0.89-0.91 eV is visible at 1.65 eV excitation, so 'neither ... is observed' is slightly stronger than the map.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-002; C-003
- **Would settle it:** The PLE cut at the faint emission energy.
- **Summary:** Essentially as stated, apart from faint features at 1.65 eV.

### D-05: Contacts switch type-I and type-II

**Claim (verbatim).** "switching the band alignment between type-I and type-II" (Abstract)

**Internal evidence.** No device is shown switching between type-I and type-II. Fig. 4 and its caption give (10,5) resonant → type-I and (12,1) type-II → resonant. The text (p.5) says for (12,1) 'a transition from type-II to type-I band alignment, where resonant configuration is inferred'. The alignments are inferred from excitation spectra of different devices with and without electrodes.

**Literature.** The type-II assignment for (12,1) without electrodes agrees with earlier work on the same system [C-002][C-003].

**Alternatives.** Differences in interface quality, doping from transfer, or dielectric environment between separate devices (D-01).

**Standard practice.** P-3, P-7, P-11: a claim that contacts switch alignment needs one heterostructure with a controllable contact, or replicate devices, and an offset-sensitive probe.

**Strongest reading.** Devices with electrodes show excitation spectra that, read with the earlier alignment model, suggest a different valence-band offset from devices without: (12,1) from type-II toward resonance, (10,5) from resonance toward type-I.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; p.5; Fig. 4 caption; C-002
- **Would settle it:** One device per chirality measured before and after contacting, or a gate or potential series showing the alignment change.
- **Summary:** Inferred from different single devices; the figure shows type-II to resonant, not to type-I.

### D-06: Hole transfer raises CNT bands

**Claim (verbatim).** "the resulting charge imbalance between the two materials forms an interfacial dipole that modifies the local electrostatic potential, raising the CNT bands relative to those of the WSe2" (p.5)

**Internal evidence.** The paragraph says holes move from WSe2 into the CNT and that the resulting dipole raises the CNT bands. Holes entering the CNT leave it positively charged relative to WSe2. Electron energy is U = −eφ, so a higher potential φ on the CNT lowers its band energies relative to WSe2. The interfacial dipole of this process therefore moves the CNT bands down, opposite to the statement. The Fig. 4 insets need the CNT valence band to move up in both chiralities.

**Literature.** Standard electrostatics of band alignment; no outside source is needed.

**Alternatives.** A different mechanism could raise the CNT bands relative to WSe2, for example a Pt-WSe2 dipole that lowers the WSe2 bands more than the tube's (the tube also touches Pt). The paper does not argue this.

**Standard practice.** P-5: a band diagram with charge signs, or a self-consistent electrostatic calculation.

**Strongest reading.** Contacts may change the relative offset; the route given produces the opposite sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 4 insets
- **Would settle it:** An electrostatic calculation of the Pt/WSe2/CNT geometry.
- **Summary:** Hole transfer into the CNT lowers, not raises, its bands relative to WSe2.

### D-07: Effect reaches away from electrodes

**Check.** No distance from the laser spot to the electrode is given. Fig. 1b shows the flake lying on Pt on both sides of a narrow trench, so the measured region is probably within about a micrometre of metal. Lateral screening lengths in thin semiconductors make an effect there plausible, but it is not mapped.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; p.2
- **Would settle it:** α against distance from the contact.
- **Summary:** An effect on suspended regions near contacts; extent not measured.

### D-08: Exciton and trion transfer tuned by electrodes

**Claim (verbatim).** "we find that exciton and trion transfer can be enhanced or suppressed depending on the CNT chirality" (p.6, Conclusions)

**Internal evidence.** Exciton transfer: α changes (D-01). Trion transfer: only the two PLE examples, (10,5) with a low-energy peak without electrodes and none with, and (12,1) the reverse; no trion efficiency is defined or measured.

**Literature.** No outside source bears on this device set.

**Alternatives.** As D-01; for (12,1) the low-energy peak with electrodes may include the K sideband (A-03).

**Standard practice.** P-7: single devices.

**Strongest reading.** Exciton-transfer resonance strength differs with chirality between contacted and uncontacted devices; trion behaviour is shown in two examples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-f
- **Would settle it:** Trion-to-exciton efficiency across replicate devices with and without contacts.
- **Summary:** The trion part rests on two single-device examples.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
