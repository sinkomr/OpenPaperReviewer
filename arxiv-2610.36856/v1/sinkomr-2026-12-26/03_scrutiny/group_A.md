# Group A: Device characteristics

### A-01: Monotonic Ic(B)

**Claim (verbatim).** "The NbN-3D-NBJ exhibits a nearly monotonic relationship between its critical current and external magnetic fields, enabling direct spatial mapping of magnetic field distributions" (Introduction, pp. 2–3; Abstract)

**Internal evidence.** Fig. 1d shows Ic(Bz) with a central maximum and side lobes on both polarities, so Ic is not monotonic in Bz. In the Fig. 1e inset (Ib = 35 µA) V(Bz) has its minimum at Bz ≈ −0.019 ± 0.005 T, not at zero, and is flat beyond |Bz| ≈ 0.07–0.1 T. A single-valued field read-out exists only between those points: from the minimum up to about +0.06 T, a margin of about 19 mT on the negative side. Vortex images (0 to +7 mT) lie inside it. Fig. 4 is taken at −10 mT and reports −17.5 to −30 mT, which straddles the minimum if probe 2 behaves like probe 1.

**Literature.** Cuevas and Bergeret find monotonic decay of Ic only in the narrow-junction limit [C-003]; the paper itself says the NBJ is only 'approaching this crossover' (p. 4).

**Alternatives.** A different V(B) curve for probe 2 could move the extremum; the paper only says its behaviour was similar (p. 6).

**Standard practice.** The operating field and branch of V(B) should be stated for every image (P-14).

**Strongest reading.** Ic is monotonic on one side of a peak located near −19 mT (probe 1); field mapping works by that branch for small positive fields.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d and Fig. 1e inset; C-003
- **Would settle it:** Publish V(B) of both probes and mark the operating point and field range of each image.
- **Summary:** Ic(B) peaks near −19 mT with side lobes; monotonic only on one branch.

### A-02: Superconducting up to 1 T

**Claim (verbatim).** "The relatively high critical field of NbN material enables the 3D NBJ made of NbN to maintain the superconducting state under applied magnetic fields up to 1 T." (Results, p. 3; Discuss, p. 6)

**Internal evidence.** Fig. 1d extends to ±0.8 T, where a zero-voltage region is still visible. Nothing is shown at 1 T; p. 6 says 'exceeding 1 T'.

**Literature.** Ref. 36 concerns NbN films and could not be opened [C-009]; film critical fields would not by themselves show the junction's state.

**Alternatives.** None needed for the 0.8 T statement.

**Standard practice.** A sweep to the stated field (P-7).

**Strongest reading.** The junction stays superconducting to at least 0.8 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** Show V(Ib) at 1 T or above.
- **Summary:** Data stop at 0.8 T.

### A-03: 3D structure and CPR nonlinearity

**Claim (verbatim).** "The 3D structure of the NBJ improved the non-linearity of its current-phase relation27-29." (Results, p. 3)

**Internal evidence.** No current-phase relation is measured here.

**Literature.** Vijay et al. report enhanced nonlinearity with 3D banks in Al nanobridges [C-002]; Wang et al. describe geometry-dependent CPR skewness in 3D Nb NBJs [C-007].

**Alternatives.** None.

**Standard practice.** A citation is adequate.

**Strongest reading.** Established for Al and Nb 3D bridges; assumed for NbN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-007
- **Summary:** Cited works support it for Al and Nb bridges.

### A-04: Offset Fraunhofer fit

**Claim (verbatim).** "the magnetic field dependence of the junction critical current Ic can be roughly fitted by the dashed curves in Figure 1d, which is calculated by the Fraunhofer diffraction pattern of a single Josephson junction in the field" (Results, p. 4)

**Internal evidence.** The central lobe and the minima near ±0.32 T follow the dashed curve roughly. The formula adds an offset I0 whose value is not given (about 23 µA from Fig. 1d), so the modulation is about 35 % of Ic-max rather than complete.

**Literature.** The offset form is not the textbook Fraunhofer pattern.

**Alternatives.** A skewed current-phase relation or non-uniform current would give a similar curve.

**Standard practice.** I0 and fit method should be stated (P-6).

**Strongest reading.** A rough empirical description with an unstated offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d, formula p. 4
- **Would settle it:** State I0 and fit residuals.
- **Summary:** Fit needs an unstated offset.

### A-05: Approach to narrow-junction crossover

**Claim (verbatim).** "In Figure 1d, the significantly diminished amplitude of the side peaks suggests that the NBJ dimension is approaching this crossover regime." (Results, p. 4)

**Internal evidence.** Side lobes are weak relative to the central lobe. The wording is hedged.

**Literature.** The crossover to monotonic decay with decreasing width is described for diffusive SNS junctions [C-003], a different junction type.

**Alternatives.** A non-ideal current-phase relation or inhomogeneous current also suppresses side lobes; nothing excludes these.

**Standard practice.** A width series would be needed to show a crossover.

**Strongest reading.** Side lobes are weak; why is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-003
- **Would settle it:** Ic(B) for several bridge widths.
- **Summary:** One junction cannot show a crossover trend.

### A-06: Transfer coefficient 33 mV/T

**Claim (verbatim).** "At a fixed bias current of Ib = 35 µA, VNBJ exhibits an asymmetric dependence on Bz with derivative ∂VNBJ/∂Bz = 33 mV/T at zero field (inset of Figure 1e), making it suitable for magnetometry applications." (Results, p. 4)

**Internal evidence.** The inset does not give 33 mV/T. Curve pixels extracted from the embedded figure give V = 0.21, 0.30 (marker), 0.45, 0.96 and 1.36 mV at Bz = −0.01, 0, 0.01, 0.03 and 0.05 T. The slope is about 11–19 mV/T around zero field and about 26 mV/T on the steepest part of the flank. A 33 mV/T slope would rise 0.33 mV in 0.01 T.

**Literature.** No outside value is needed.

**Alternatives.** A finer sweep than the plotted curve could give a different local slope; no such sweep is shown, and the text cites the inset.

**Standard practice.** The measured slope at the operating point, with its sweep and uncertainty (P-2).

**Strongest reading.** The slope at zero field is non-zero and of order 10–25 mV/T, enough for magnetometry; the value 33 mV/T is not what the cited plot shows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e inset
- **Would settle it:** Show the sweep from which 33 mV/T was taken.
- **Summary:** The cited inset gives about 11–19 mV/T at zero field, at most 26 anywhere.

### A-07: Noise levels

**Claim (verbatim).** "The corresponding magnetic noise levels were 100 nT/Hz1/2 and 2.4 µT/Hz1/2, respectively." (Results, p. 4; Abstract)

**Internal evidence.** 3.3 nV/Hz^1/2 ÷ 0.033 V/T = 100 nT/Hz^1/2 and 80 ÷ 0.033 = 2.42 µT/Hz^1/2, so the arithmetic and voltage spectra agree with Fig. 1e. Both field values rest on the 33 mV/T slope, which the inset does not show (A-06): with 13 mV/T they would be about 250 nT and 6 µT/Hz^1/2, with 26 mV/T about 130 nT and 3.1 µT/Hz^1/2. The 100 nT figure is the white floor above about 300 Hz (about 0.8 µT/Hz^1/2 at 1 Hz) and includes the preamplifier's 2 nV/Hz^1/2.

**Literature.** None needed.

**Alternatives.** Pickup in the shielded measurement would only raise the number.

**Standard practice.** Noise under imaging conditions is given (2.4 µT) (P-15).

**Strongest reading.** The voltage noise levels, 3.3 and 80 nV/Hz^1/2, hold; the field-equivalent levels hold only if the unshown 33 mV/T slope does.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: Fig. 1e and inset, p. 4
- **Would settle it:** The measured transfer slope at the noise-measurement bias point.
- **Summary:** Voltage noise is shown; the field values rest on a slope the inset does not reproduce.

### A-08: Extrinsic noise and its cause

**Claim (verbatim).** "The extrinsic noise is currently about one order of magnitude higher than the intrinsic noise of the NBJ tip. In the scanning system, the room-temperature preamplifier is located far from the tip, and environmental radio-frequency noise couples into the wiring" (Results, p. 4)

**Internal evidence.** 2.4 µT ÷ 100 nT = 24, not about 10. The radio-frequency coupling is asserted; the Discuss section also lists vibration.

**Literature.** None.

**Alternatives.** Mechanical vibration, ground loops or low-frequency pickup.

**Standard practice.** A test that isolates the source would be needed.

**Strongest reading.** In-system noise is 24 times the shielded floor; its cause is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e, pp. 4 and 7
- **Would settle it:** Noise spectra with the scanner off and on, and with filtering.
- **Summary:** Ratio is 24; cause not tested.

### A-09: Absolute field measurement

**Claim (verbatim).** "The nearly monotonic dependence of the junction’s critical current on the applied magnetic field allows for absolute magnetic field measurement through a simple voltage readout." (Discuss, p. 6; Conclusion, p. 8)

**Internal evidence.** The plotted fields do not reproduce the applied field. Fig. 4d: applied −10 mT, plotted values −30 to −17.5 mT; the reviewer's mean over the panel is −23.1 mT. The area average of the screening field of a periodic strip array is zero, so the mean should equal the applied field. Fig. 3a: the zero-field background is about 0.5 mT, and images after cooling in 1, 3 and 7 mT have colour ranges 0.8–2.8, 1.2–2.9 and 3.7–5.4 mT, so their averages do not follow the applied field one to one. No V-to-B conversion, offset handling or calibration uncertainty is described.

**Literature.** None needed: the comparison is internal.

**Alternatives.** Trapped flux, magnet offset, a drifted bias point, or flux focusing by superconducting structures near the wires could make the local field differ from −10 mT. None is measured or mentioned for these data, and offsets from the first three would mean the read-out is not absolute. Below about −19 mT the probe-1 curve also gives two fields for one voltage.

**Standard practice.** A calibration against the applied field at the operating point (P-3). Not marked headline: the title and abstract depend on field mapping, not on absolute values.

**Strongest reading.** The read-out gives field contrast on a scale that has not been verified; absolute values are not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d and caption; Fig. 3a
- **Would settle it:** Plot V-derived B against applied field with the probe retracted, for both probes.
- **Summary:** Fig. 4d reads about −23 mT at an applied −10 mT.

### A-10: Operating envelope

**Claim (verbatim).** "the NbN NBJ tip can operate at cryogenic temperatures below 9 K and under out-of-plane magnetic fields up to 0.32 T" (Discuss, p. 6)

**Internal evidence.** All data are at 2 K; no temperature dependence is shown. Imaging is at |B| ≤ 10 mT. At 35 µA V(Bz) is flat beyond about 0.1 T (Fig. 1e inset), but Fig. 1d shows Ic still changing with field up to just below 0.32 T, so a lower bias would respond there.

**Literature.** None.

**Alternatives.** Noise and stability at high field and higher temperature are unknown.

**Standard practice.** Transfer function and noise at the claimed field and temperature (P-7).

**Strongest reading.** At 2 K the junction responds to field up to about 0.3 T (Fig. 1d); imaging is shown only to 10 mT and nothing near 9 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d, Fig. 1e inset; Methods p. 9
- **Would settle it:** V(B), noise and an image at high field and near 9 K.
- **Summary:** Field response to about 0.3 T is plotted at 2 K; no data near 9 K.

### A-11: Batch compatibility

**Claim (verbatim).** "The fabrication process of 3D NBJs is scalable and compatible with batch production." (Discuss, p. 6)

**Internal evidence.** The steps are wafer processes, with electron-beam lithography; no yield or device count is given.

**Literature.** The fabrication follows refs 28–29 [C-008].

**Alternatives.** None.

**Standard practice.** Yield statistics (P-10).

**Strongest reading.** The process uses wafer-level steps; scalability is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 8; C-008
- **Would settle it:** Yield and spread of r and Ic over a wafer.
- **Summary:** No yield data.

## Group A summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-10
- Registry changes made in this phase: none
