# Group C: Anomalous phase versus axial field

### C-01: pattern shifts with axial field

**Check.** Fig. 2a (40 mT) and 2b (-25 mT) show the oscillation maxima and minima at different H⊥ positions, visible by eye against the common axis and the dashed fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 2a,b
- **Summary:** The shifts of the interference pattern are visible in Fig. 2a,b.

### C-02: continuous evolution between saturated values

**Claim (verbatim).** "As the axial field is reversed, the phase offset evolves continuously between opposite saturated values [Fig. 2(c)]" (p. 2; Fig. 2c)

**Internal evidence.** Fig. 2c: φ0 for two sweep directions, about 26-28 points per sweep (Phase 7 count; Phase 3 said 35-40). From my 300 dpi measurement, φ0 goes from +1.3π (at -40 mT) to -1.3π to -1.5π (at +40 mT), steps of about 5 mT, without jumps. The plateaus at |H∥| ≳ 40 mT are flat to within about 0.1π. Recomputed: φ0(-40 mT) - φ0(40 mT) ≈ 2.55π-2.7π (±0.1π) from Fig. 2c, against ≈2π in the text and 2.14π in Fig. 3 at the same stated gates (Q-1).

**Literature.** C-005 reports an abrupt switch within a different, narrower window.

**Alternatives.** Continuity could be smoothed by a coarse sampling or by a fit; but the sampling is fine against the transition width and the transition (about 40 mT wide) is not a point-wise jump. Cross-talk would add a linear tilt; it is not visible (see A-04).

**Standard practice.** Fits with error bars and the raw maps at several fields would be normal; the paper shows two raw maps (P-10, P-11).

**Strongest reading.** The extracted offset evolves smoothly (no jumps at the 5 mT sampling) between two saturated values separated by about 2.6π. The text's '≈2π' and Fig. 3's 2.14π differ from this by about 0.5π.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 2c
- **Summary:** Fig. 2c shows a smooth hysteretic curve between saturated plateaus; its excursion reads larger than in Fig. 3.

### C-03: remanent branches at zero field

**Claim (verbatim).** "The evolution is hysteretic, with distinct phase branches persisting at zero applied field, revealing a remanent phase bias." (p. 2; Fig. 2c)

**Internal evidence.** Fig. 2c: at H∥ = 0 the two sweep branches differ by about 0.75π-0.8π (±0.1π; Phase 7 re-measurement of the marker positions at H∥ = 0 gives about +0.37π and -0.41π; the Phase 3 reading of 0.5π-0.6π was low); this difference is far larger than the scatter of the points (about 0.03π). Fig. 5 (programmed excursions) and SM Fig. S2a (device 2) show the same effect. Hysteresis between sweep directions at the same field cannot come from a linear field cross-talk.

**Literature.** C-005: both 0 and π can be realised at zero field by demagnetising; C-001: zero-field state depends on demagnetisation history.

**Alternatives.** A drift in time between the two sweeps would mimic hysteresis; the opposite sweep ordering and the many points argue against it, but no repeat sweeps are shown.

**Standard practice.** Repeating the sweeps and showing reproducibility would be normal (P-20).

**Strongest reading.** Two distinct, reproducible-looking branches exist at zero applied field; their phase difference is about three quarters of a π.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 2c
- **Summary:** Branch separation at zero field is well above the point scatter and appears in a second device.

### C-04: anomalous phase shift identification

**Claim (verbatim).** "we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps" (Abstract; p. 1; Fig. 2c)

**Internal evidence.** Fig. 2 shows the interference pattern of an asymmetric interferometer shifted continuously and hysteretically along H⊥ by the axial field. The hysteresis requires the magnetic target wire, since the reference has no EuS. A continuous variation over about 2.6π takes generic values (not only 0 and π), so it is an anomalous phase rather than a 0-π switch, up to the arbitrary offset. Device 2 (SM Fig. S2a) and the zero-field diode (Fig. 6) point the same way. Not shown: the reference alone versus H∥, the stray-field flux through the loop, the cross-talk angle's uncertainty, the ratio and harmonic content.

**Literature.** C-003 and C-008 use the same logic (relative φ0 from SQUID oscillations); C-006: EuS stray flux is picked up at the wire ends and 'only minor stray field penetrates the NWs'. My estimate: Ms ≈ 1.2e6 A/m, a 2 nm × ~150 nm EuS section gives a pole strength of about 4e-10 A m, a field of about 10-40 µT at 1-2 µm and a flux through the 4.5 µm² loop of at most about 5e-17 to 2e-16 Wb (10-40 µT × 4.5e-12 m²), or about 0.02-0.09 Φ0 even if the whole field were perpendicular to the loop; the observed shift is 1.3 Φ0 (Phase 7 recomputed this line: the Phase 3 text gave 1e-17 Wb and 0.01-0.05 Φ0, an arithmetic slip that leaves the conclusion unchanged).

**Alternatives.** Alternatives: (1) residual cross-talk flux, limited by the flat plateaus; (2) EuS stray flux, small by the estimate above (geometry of the tip relative to the loop not given); (3) reference-junction phase changing with H∥, excluded for the hysteretic part by the absence of magnetism there but not for the reversible part; (4) CPR harmonics distorting the fit, which would change magnitude, not existence; (5) vortex trapping, which gives jumps, not smooth curves.

**Standard practice.** A careful φ0 measurement shows a baseline without the target (P-24) and calibrates the field cross-talk (P-26); the paper does not show either, but the data internally constrain both.

**Strongest reading.** The paper establishes a continuous, hysteretic phase shift of the target junction relative to the reference junction as read from the interference pattern; that it is an intrinsic φ0 of the target junction follows from the design and the stated checks, without a reference-only control.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 1, Fig. 2c
- **Summary:** Hysteretic, continuous interferometer phase shift tied to the magnetic wire; main alternatives are bounded, not measured.

### C-05: contrast with 0-π switching of [41]

**Check.** [41] (C-005, full text) reports an abrupt π-0 switch within a narrow superconducting window near -21 mT in its devices; Fig. 2c shows a continuous curve in a wider window (about ±110 mT, Fig. 1). The statement of contrast is accurate for the cited result; the devices differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-005
- **Summary:** [41] reports abrupt switching in its own devices; Fig. 2c is continuous in this device.

### C-06: device 2 reproduces the hysteresis

**Claim (verbatim).** "Device 2 exhibits a continuous, hysteretic evolution of φ0 under axial magnetic-field sweeps" (SM p. 10; Fig. S2a)

**Internal evidence.** SM Fig. S2a: φ0 versus H∥ for two sweep directions from about +0.7π (-60 mT) to about -0.5π (+40 mT); the branches stay separated at zero field. The curves have visible kinks and no error bars; δφ0 is about 1.1π, about half of device 1's.

**Literature.** no cited source

**Alternatives.** The same alternatives as C-04 apply and are likewise not tested.

**Standard practice.** A second device is the usual minimum for replication (P-20).

**Strongest reading.** A second device shows a continuous hysteretic phase evolution with about half the excursion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM p. 10; Fig. S2a
- **Summary:** A second device shows hysteretic continuous evolution with a smaller excursion.

## Group C summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, E-01, H-01, H-02
- Registry changes made in this phase: none
