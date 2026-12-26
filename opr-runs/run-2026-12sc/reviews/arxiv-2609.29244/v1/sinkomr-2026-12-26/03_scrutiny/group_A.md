# Group A: Junctions, calibration and parameters

### A-01: STEM confirms structure and epitaxy

**Check.** Fig. 1(c) shows the layer sequence over several hundred nm and Fig. 4 shows lattice-resolved, coherent interfaces with dislocations. This is what the claim needs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** STEM images show the stated stack and epitaxial growth.

### A-02: T_C = 4.6 K

**Check.** Fig. 1(b) has a clear kink; the two-line fit of Fig. S2 gives 4.65 K. The measuring bias is given as ≈ 0.5 mV (Fig. 1 caption) and as 2 nA, "≈ 10 µV" (SM II); 2 nA × 52 kΩ ≈ 0.1 mV. This does not affect T_C at the quoted precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The kink and fit support 4.6 K.

### A-03: Field-plane calibration

**Claim (verbatim).** "we can construct the sample’s plane in which the magnetic field is applied for the experiments in this work" (SM III)

**Internal evidence.** Fig. S3(e,f) shows clear minima of G(0) with tilt angle, in 1° steps, and a 3.5° offset in one axis. The procedure is sound in principle. No residual angle uncertainty is given, no in-plane rotation check after correction is shown, and the field is 0.3 T in the caption but 1 T in the text (the G(0) level of ≈ 15.5 µS, against ≈ 10.7 µS at 0.5 T, favours 1 T).

**Literature.** V films in this group's earlier junctions had a perpendicular critical field 3.4 times smaller than the in-plane one, with an angular dependence following Tinkham's formula, which is linear in a small tilt [C-001].

**Alternatives.** A residual tilt δ gives an out-of-plane field μ0H sin δ |sin(φ − φ0)|. At 0.5 T, 1° is 8.7 mT. Fig. S8(b) gives a slope dG(0)/dH_OOP ≈ 0.071 µS/mT (0 to 50 mT), Fig. S3(f) ≈ 0.029 µS/mT (at 1 T). On G(0) ≈ 10.7 µS this is 2.4–6 % per degree, so the measured 9–11 % corresponds to δ ≈ 1.5–4.5°. This is an order-of-magnitude estimate: the slopes were measured at other in-plane fields.

**Standard practice.** P-3, P-14: the residual should be bounded and converted into a G(0) anisotropy, because the effect claimed is of the same size as that of a 2° tilt.

**Strongest reading.** Sharp minima in 1° steps (Fig. S3(e,f)) suggest the plane was located to about 1°. A residual that small would give at most part of the measured 9–11 %, but still a few per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM III, Fig. S3, Fig. S8; C-001
- **Would settle it:** an in-plane φ sweep repeated with the plane deliberately tilted by ±1° and ±2°, with the fitted residual tilt and its uncertainty.
- **Summary:** The calibration finds the plane only to an unstated precision, while a 1° error would change G(0) by 2–6 %.

### A-04: Spin polarization above 0.7–0.8

**Check.** [43] reports P between 0.7 and 0.8 for related junctions [C-007]; [42] reports p = 0.65 (300 K) and 0.68 (10 K), described as underestimates [C-006]. "Exceeding 0.7-0.8" is stronger than either; "about 0.7–0.8" is supported. The model uses 0.70.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-007
- **Would settle it:** a measured P for the junction studied.
- **Summary:** The cited works give about 0.7–0.8 or 0.68, not values exceeding that range.

### A-05: ΔG_N < 1 % shows parallel magnetizations

**Claim (verbatim).** "ΔGN, which does not exceed 1% at its maximum, indicating that the relative angle between the macrospins of the two F electrodes remains close to zero during the entire rotation" (pp. 2–3)

**Internal evidence.** The inset of Fig. S1(b) shows that the whole magnetoresistance between the antiparallel and parallel states has a full scale of about 1 %. A bound of 1 % on ΔG_N therefore does not by itself exclude large misalignment. Separately, the same inset saturates near 0.3 T along one direction, which does support parallel alignment at ≥ 0.5 T along that direction.

**Alternatives.** Non-collinearity at some angles; not excluded by ΔG_N alone.

**Standard practice.** P-5: MR saturation at several φ.

**Strongest reading.** The layers are probably close to parallel at ≥ 0.5 T, on the evidence of MR saturation rather than of ΔG_N.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. S1(b)
- **Would settle it:** ΔG_N compared with the full P–AP change, or MR loops at several in-plane angles.
- **Summary:** The 1 % bound is as large as the whole magnetoresistance; MR saturation is the better evidence.

### A-06: ξ = 36 ± 2 nm

**Check.** √(Φ0/(2π × 0.250 T)) = 36.3 nm, with ±20 mT giving ±1.5 nm. This is the Ginzburg–Landau length at 0.3 K of the film, obtained from the onset of saturation in Fig. S8(b), and is correctly computed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The value follows from the measured perpendicular critical field.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-06
- Registry changes made in this phase: none
