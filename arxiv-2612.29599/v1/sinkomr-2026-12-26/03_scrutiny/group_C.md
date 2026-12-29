# Group C: Subthreshold observations

### C-01: Temperature dependence of SS

**Claim (verbatim).** "The SS continuously improves as temperature is reduced, reaching a minimum of approximately 35 mV/dec, but remains clearly above the thermal limit at cryogenic temperatures." (p. 6, Fig. 3a)

**Internal evidence.** Fig. 3a labels one device at about 35 mV/dec. Fig. 3b means for 1.2 nm are about 43 (70 K), 40 (30 K), 41 (16 K) and 42 mV/dec (8 K): flat within error, not continuously improving. SS stays far above 1.4-1.6 mV/dec at 7-8 K.

**Literature.** Saturation is well known [C-001, C-002].

**Alternatives.** None needed.

**Standard practice.** Quote the mean with spread.

**Strongest reading.** SS improves down to about 70 K, then saturates far above the thermal limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Per-device SS(T) data.
- **Summary:** For 1.2 nm devices the mean SS stops improving below about 70 K (about 40-43 mV/dec); 35 mV/dec is one device.

### C-02: SS saturation

**Claim (verbatim).** "Nonetheless, a finite SS floor persists for both EOTs at low temperature (i.e., SS saturates at cryogenic temperatures)." (p. 6, Fig. 3b; abstract)

**Internal evidence.** Fig. 3b: at 8 K SS is about 42 (1.2 nm) and 66 mV/dec (2.4 nm) against 1.6 mV/dec thermal. The 1.2 nm set is flat from 70 to 8 K. The 2.4 nm set is still falling (91 to 66 mV/dec), so it has a floor above thermal but has flattened less clearly. Error bars are standard deviations over more than five devices.

**Literature.** Matches cryogenic SS saturation in other FETs [C-001, C-002].

**Alternatives.** The cause is open (D-03); the observation does not depend on it. Leakage is not a factor at the currents shown.

**Standard practice.** Device statistics given (P-11).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3b shows SS far above the thermal value at 8 K for both stacks, with more than five devices each.

### C-03: Effect of EOT on SS

**Check.** Fig. 3b: SS falls at all temperatures on thinning. Average slopes over 8-300 K are 0.30 mV/dec/K (2.4 nm) and 0.14 mV/dec/K (1.2 nm), against 0.198 thermal: |deviation| 0.10 versus 0.06, on either side. The 1.2 nm dependence is flat at low T, further from thermal in shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3b
- **Would settle it:** Slopes fitted over the thermally scaling range.
- **Summary:** Magnitude clearly moves toward the limit; the average slope goes from steeper than thermal to shallower, so 'closer' in temperature dependence is marginal.

### C-04: Apparent trap density

**Check.** Recomputed for 1.2 nm, C_ox/q = 1.80e13 cm-2 V-1: D = (C_ox/q)(SS/SS_th - 1). At 300 K (83 mV/dec): 7.1e12; at 8 K (42 mV/dec, SS_th = 1.59): 4.6e14. Fig. 3c shows about 6.5e12 and 4.2e14. With nearly constant SS this scales as 1/T. That the thermal formula fails here agrees with [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A saturated SS divided by kT must give about 1/T; recomputed values match Fig. 3c.

### C-05: Reproducible cryogenic features

**Claim (verbatim).** "their reproducibly repeated over repeated measurements of the same device indicate that these are not introduced by measurement noise" (p. 10, Fig. 5b,c; abstract 'reproducible spectral features that emerge only at cryogenic temperatures')

**Internal evidence.** Fig. 5c: peaks near 1e-12, 4e-11, 3e-10, 4e-9, 2.4e-8 and 5e-8 A repeat across 20 sweeps; 300 K curves lack them. Fig. 3d shows a kink at 8 K and 70 K in a second device. Demonstrated on the devices shown; 'emerge only' rests on the temperatures plotted.

**Literature.** None needed.

**Alternatives.** Random noise is excluded by repetition. Fixed causes (contacts, channel disorder, instrument range changes) also repeat: see C-07. The peaks do not sit only at decade boundaries, which argues against range switching.

**Standard practice.** Derivative method and smoothing are not described (P-7); a second thermal cycle would be good to have.

**Strongest reading.** SS has sweep-to-sweep reproducible structure at 7 K that is absent at 300 K in the device shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Twenty sweeps overlay at 7 K with the same SS peaks, while the 300 K curves are smooth.

### C-06: Device-to-device variation

**Check.** The main figures show different features in the devices of Fig. 3d, 4f and 5 (which also differ in EOT, L or V_ds). The wider set is said to be in Supplementary Fig. S5, which was not available. Variation alone would also follow from mesoscopic disorder or contacts.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Supplementary Fig. S5 with SS vs I_d for many devices.
- **Summary:** Only two or three devices with features are visible, and the device set is in a supplement that was not supplied.

### C-07: Features attributed to defects

**Claim (verbatim).** "At 7 K, distinct defect features are resolved" (abstract)

**Internal evidence.** The data show reproducible SS peaks. A model with hand-placed Gaussian states reproduces a peak qualitatively (Fig. 4f). The extraction assigns every departure of SS from a smooth reference to trapped charge, by construction (p. 10), so Fig. 5d is not independent evidence that the features are charge states. No measurement separates the two.

**Literature.** Beckers et al. [C-010] model cryogenic inflections with localized states, which supports plausibility. Zhao et al. [C-003] resolve sulfur-vacancy states by DLTS, an independent method not used here.

**Alternatives.** (i) Transport through localized or percolative channel states, resonances or Coulomb blockade, which give reproducible structure in I_d(V_g) at 7 K without extra electrostatic charge. (ii) Schottky-contact injection changing with V_g. A reply from the paper is that the Fig. 5 channel is wide (W = 5 µm, L = 500 nm), which makes single resonances or Coulomb blockade less likely; percolation paths and contacts are still not excluded. Neither is excluded: no V_ds dependence on one device, no length series of the features, no magnetic-field or four-probe test. Fig. 4f (V_ds = 1.0 V, L = 100 nm) and Fig. 5 (0.1 V, 500 nm) are different conditions, not a controlled comparison.

**Standard practice.** An independent method (C-V, conductance, DLTS, noise) or a bias/length control (P-5, P-6, P-8, P-13).

**Strongest reading.** At 7 K the subthreshold characteristic has reproducible structure that is compatible with localized states near E_C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4f, Fig. 5; C-003
- **Would settle it:** Features measured versus V_ds, length and temperature on one device, or four-probe and C-V on the same stack.
- **Summary:** Reproducible features are shown and a localized-state model can reproduce one; contact and mesoscopic-transport origins are not tested.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-07
- Registry changes made in this phase: none
