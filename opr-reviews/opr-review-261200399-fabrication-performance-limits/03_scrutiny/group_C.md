# Group C: Low-frequency (1/f) flux noise

Passages re-read: p. 3 col. 2; Fig. 3 viewed at 110 dpi and Fig. 3(c) at 250 dpi. References read for this group: refs 4, 29, 30 (full text), 31, 32 (abstract); see `04_references/`.

### C-01: Noise enhancement at sensitive points means input flux noise

**Claim (verbatim).** "The large enhancement in noise at the magnetically sensitive points is consistent with the bulk of the noise arising from input flux noise." (p. 3)

**Internal evidence.** Fig. 3(a): in the current state the output noise is ~0.03 nA Hz−1/2 at 1 Hz and ~0.01 nA Hz−1/2 near 10 Hz, while at the three working points it is ~0.15–0.35 nA Hz−1/2 at 1 Hz, five to ten times higher, so amplifier and readout noise are excluded as the main contribution. This is a sound control (P-7, P-24). It does not separate input flux noise from critical-current (Ic) fluctuations, which also produce noise only in the voltage state. In Fig. 3(b), the input-referred spectra at the three working points differ by up to ~1.7× at 1 Hz (≈0.6 to ≈1.0 µΦ0 Hz−1/2); pure input flux noise referred through the right transfer function would collapse onto one curve, so some working-point-dependent contribution remains.

**Literature.** Separating flux from Ic noise by comparing working points with different flux and current responsivity is standard SQUID practice (P-44; benchmark not opened in this run, unverified judgement).

**Alternatives.** (i) Ic 1/f noise: not excluded. (ii) Field noise of the magnet supply at 9–53 mT: would add input flux noise and is not distinguished from intrinsic noise; it can only make the intrinsic noise lower than quoted. (iii) Temperature fluctuations of the tip changing Ic: not excluded.

**Strongest reading.** The low-frequency noise at the working points comes from the sensor, not the readout chain; that it is input flux noise rather than Ic noise is consistent with the data but not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b)
- **Would settle it:** the input-referred spectrum at a working point with near-zero ∂It/∂Φ but finite ∂It/∂Iin (e.g. at Φ = nΦ0), or a fit of the output noise at many working points to flux and Ic noise terms.

### C-02: 1 Hz flux noise of 500–600 nΦ0 Hz−1/2

**Claim (verbatim).** "Notably, we find a flux noise of 500–600 nΦ0 Hz−1/2 at 1 Hz" (Abstract, sentence 5)

**Internal evidence.** Fig. 3(c) plots two values: ~0.50 µΦ0 Hz−1/2 (160 nm) and ~0.60 µΦ0 Hz−1/2 (340 nm). The text gives, for the 340 nm sensor, "S_Φ^1/2(1 Hz) = 600–1000 nΦ0 Hz−1/2", and Fig. 3(b) shows ≈0.6 (9 mT), ≈0.7 (53 mT) and ≈1.0 (32 mT) µΦ0 Hz−1/2 at 1 Hz. So the abstract quotes the best working point of each sensor; across working points the 340 nm sensor reaches 1 µΦ0 Hz−1/2. Not stated: the measurement temperature, the averaging, how the 1 Hz value was extracted (single bin or fit), and any uncertainty; at 1 Hz the spectra in Fig. 3(b) fluctuate by tens of percent. Only one spectrum set (340 nm) is shown; the 160 nm value appears only as a point in Fig. 3(c). Two sensors is a small sample for a headline value (P-17, P-31).

**Literature.** Ref 4 [C-001] reported "very low 1/f noise of the order of 0.5 µΦ0/Hz1/2 at 1 Hz" for small Pb nSOTs at 4.2 K, so the value is not beyond established limits for nSOTs (P-13).

**Alternatives.** Working-point selection (C-01) lowers the quoted value; field-supply noise would raise it. The transfer function at 1 Hz equals its dc value (steady state), so no frequency-calibration issue arises here.

**Standard practice.** Report the range over working points and sensors, the temperature, and an uncertainty (P-3, P-21, P-31).

**Strongest reading.** At their best working points, two In nSOTs (160 and 340 nm) show ~0.5 and ~0.6 µΦ0 Hz−1/2 at 1 Hz at an unstated temperature; across working points the 340 nm sensor shows 0.6–1.0 µΦ0 Hz−1/2.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c), p. 3 col. 2; C-001
- **Would settle it:** 1 Hz values with uncertainties for all working points and both sensors (ideally more sensors), at a stated temperature.

### C-03: "Several times better" than planar SQUIDs

**Claim (verbatim).** "Notably, we find a flux noise of 500–600 nΦ0 Hz−1/2 at 1 Hz, several times better than in literature studies of planar SQUIDs." (Abstract, sentence 5)

**Internal evidence.** Fig. 3(c) plots Sendelbach 2008 (~3.5), Bylander 2011 (~2.1), Zakosarenko 2024 (~1.6) and Anton 2013 (~0.9 µΦ0 Hz−1/2). Against 0.5–0.6 µΦ0 Hz−1/2 the ratios are 5.8–7, 3.5–4.2, 2.7–3.2 and 1.5–1.8. "Several times" holds for three of the four; for Anton 2013 the improvement is below a factor of 2, and the 340 nm sensor's other working points (up to 1.0 µΦ0 Hz−1/2, C-02) overlap it. The text also states a "universal" bound of 1–4 µΦ0 Hz−1/2 (C-04), yet plots Anton below 1. No temperatures are given for Fig. 3, nor for the literature points.

**Literature.** Sendelbach [C-003]: "3 µΦ0/Hz1/2 at 1 Hz", 30–500 mK; consistent with the plotted point. Bylander [C-006] is a persistent-current flux qubit, not a planar dc SQUID, and its 1.7 µΦ0 is an equivalent 1/f amplitude inferred from dephasing at MHz, not a 1 Hz measurement. Anton [C-004, abstract]: spectra pivot with temperature and the integrated noise rises with temperature, so 1 Hz values at different temperatures are not like-for-like. Zakosarenko [C-005, abstract]: Nb SQUIDs at 4.2 K, 1 Hz noise ~40× the white level and barely dependent on washer width or area. Ref 4 [C-001], an earlier nSOT, already reported ~0.5 µΦ0 Hz−1/2 at 1 Hz; it is not in Fig. 3(c), and the paper's framing ("Notably"; "significantly reduced quasi-dc 1/f noise") does not mention it.

**Alternatives.** Differences in temperature, material (In vs Nb/Al) and measurement method between this work and the comparators could account for part of the difference; none is controlled.

**Standard practice.** P-36, P-45: comparisons across laboratories should match temperature and quantity (measured 1 Hz value vs inferred amplitude) and state the spread.

**Strongest reading.** The two nSOTs' best 1 Hz flux noise is lower than all four plotted literature values, by 1.5–7×, with temperature and method not matched; similar 1/f levels had been reported for Pb nSOTs (ref 4).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), p. 3 col. 2; C-001; C-003; C-006; C-004
- **Would settle it:** 1 Hz values measured at stated temperatures matching the comparators (or temperature-dependent data), with ref 4 included in Fig. 3(c).

### C-04: "Universal" bound of 1–4 µΦ0 Hz−1/2 in dc SQUIDs (refs 29–32)

**Claim (verbatim).** "previous work has found an apparently “universal” bound of 1–4 µΦ0 Hz1/2 at a frequency of 1 Hz across a range of dc SQUID geometries29–32 as well as in phase qubits35–37." (p. 3)

**Internal evidence.** The paper's own Fig. 3(c) shows ref 31 (Anton 2013) at ~0.9 µΦ0 Hz−1/2, outside the stated range. The unit "Hz1/2" should read Hz−1/2 (Cosmetic).

**Literature.** Ref 29 [C-003] supports it (3 µΦ0 Hz−1/2 at 1 Hz; calls the noise "universal"). Ref 30 [C-006] is a flux qubit, not a dc SQUID geometry. Refs 31, 32 [C-004, C-005] were reached only as abstracts, which give no absolute 1 Hz values. Refs 35–37 were not opened beyond their records (unverified).

**Alternatives.** Not applicable.

**Strongest reading.** Earlier dc SQUIDs and flux-sensitive qubits typically show ~1–4 µΦ0 Hz−1/2 at 1 Hz; one cited device class is a flux qubit, and one plotted value lies just below 1.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); C-003; C-006
- **Would settle it:** listing each reference's device type, temperature and 1 Hz value in a table, and correcting the range or the plotted value.

### C-05: Improvement inconsistent with uniformly distributed spins in the loop

**Claim (verbatim).** "the improvement is inconsistent with a simple picture34 in which low frequency noise arises from uniformly distributed fluctuating spins within the SQUID loop" (p. 3)

**Internal evidence.** No calculation is given of what the "simple picture" predicts for an nSOT relative to a planar SQUID, so the inconsistency cannot be checked. Two sensors of 160 and 340 nm give similar 1 Hz noise (0.5 and 0.6), which is a weak test of any scaling.

**Literature.** Ref 34 (Faoro and Ioffe 2008) was not opened in this run; its record title concerns the microscopic origin of flux noise, and the attribution of a "uniformly distributed spins within the loop" picture to it could not be checked. Anton 2013 [C-004, abstract] found the noise roughly independent of SQUID outer dimension and incompatible with independent surface-spin reversal; Zakosarenko 2024 [C-005, abstract] found 1 Hz noise barely dependent on washer width or area.

**Alternatives.** Standard surface-spin scaling predicts flux noise that grows with loop radius over wire width; whether the nSOT's small radius-to-width ratio predicts the observed improvement is not examined.

**Strongest reading.** The paper asserts an inconsistency without stating the prediction it is inconsistent with.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 col. 2 (no model calculation)
- **Would settle it:** the predicted 1 Hz flux noise of the cited model for the nSOT and planar geometries, compared with Fig. 3(c).

### C-06: Noise from the superconductor surface; improvement from nSOT geometry

**Claim (verbatim).** "It thus seems likely that the dominant contributors to the low frequency flux noise are indeed on the superconductor surface, and that the improvement we observe arises from the distinct nSOT geometry in which junction and loop surface area are both minimized." (p. 3)

**Internal evidence.** Hedged ("seems likely"). It rests on C-05 and on two sensors. Geometry, material (In), temperature and readout all differ from the comparators at once, so geometry is not isolated. No variation of junction or loop surface area was made.

**Literature.** That ref 4 [C-001] found similar 1 Hz levels in Pb nSOTs is consistent with geometry mattering more than material, but it is not a test. Anton 2013 [C-004, abstract] and Zakosarenko 2024 [C-005, abstract] report weak dependence on outer dimension/area in planar SQUIDs, which sits uneasily with a pure area explanation.

**Alternatives.** Material (In surface chemistry), temperature, and working-point selection (C-02) are not excluded.

**Strongest reading.** A plausible hypothesis for future testing; the data do not discriminate it from alternatives.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 col. 2, Fig. 3(c)
- **Would settle it:** 1 Hz flux noise for nSOTs of one material over a wide range of diameters and film widths at fixed temperature.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
