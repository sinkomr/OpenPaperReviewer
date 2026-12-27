# Group D: Stray-field measurement

### D-01: No stray field resolved

**Claim (verbatim).** "No pump-induced magnetic stray field was resolved within an experimental uncertainty of better than 1 µT, corresponding to a Faraday rotation of 10 nrad for the specific detector thickness considered here" (p. 8)

**Internal evidence.** Fig. 4b (16 points, -2.3 to +3.7 ps, 40 mJ/cm2): every point lies within about two error bars of zero (error bars about +/-0.25 to 0.3 microtesla, about 3 to 4 nrad; A-04). The largest point is +0.5 to 0.6 microtesla at +0.9 ps, about 2 sigma of its own bar, as expected once in 16 points; the time-averaged mean is near +0.04 microtesla. The grey band is +/-0.8 microtesla, i.e. 8.4 nrad at 10.5 nrad per microtesla (A-03), about 3 sigma of a single point on the Phase 7 reading of the bars (2 sigma on the first reading of +/-0.4 microtesla); its confidence level is not stated, and the "10 nrad" in the text is the 10.5 nrad per microtesla of A-03. The scatter (about 0.26 microtesla rms) is no larger than the error bars. There is an expected structure: S8.2 predicts a signal peaking about 0.5 ps after the magnetization peak and then a negative lobe; the paper does not fit this template to the data, which would give a bound tighter than a single-point band. The pump was circular with fluence ~40 mJ/cm2, at which the rotation in SiC has not saturated but rises sublinearly (about 3 urad at 35 mJ/cm2, Fig. S9.1; B-06); the half-difference between helicities rejects helicity-even backgrounds. The stack uses the 35 um SiC chosen from two tried thicknesses (S6.2), with no discussion of the 15 um result's selection.

**Literature.** Ref. 19 (C-004) shows ps-resolved GaP detection of field steps of about 0.2 mT, not at 0.5 microtesla; here the sensitivity rests on S3.2 and S7 (P-24).

**Alternatives.** A true signal cancelled by an opposite-sign artifact (e.g., a pump-induced birefringence in GaP of opposite helicity dependence; excluded only by the unshown linear control, A-02); a signal outside the probed window, area or time; a detector insensitive in this stack (no positive control with this stack).

**Standard practice.** A null needs a measured sensitivity (done by calibration and noise statistics), a control for leakage (reported, A-02), and ideally a positive control in the same geometry (absent; P-6, P-24).

**Strongest reading.** In this stack, at 40 mJ/cm2, the helicity-odd rotation in the GaP is zero within about +/-0.3 microtesla per point (about 3 to 5 nrad), and the band of +/-0.8 microtesla (8.4 nrad at 10.5 nrad per microtesla) contains all points. The geometry for converting it to a magnetization is judged in D-02 and E-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b p. 7; S3.2 p. 21; S7 p. 27-28
- **Summary:** All 16 points are consistent with zero at about 3 to 5 nrad each; no positive control in this stack.

### D-02: Geometry of the stack: GaP 60 um thick, 5 um from the SiC

**Claim (verbatim).** "A ~60 µm thick GaP (100) detector was placed 5 µm above a 35 µm thick 6H-SiC crystal." (p. 8; also S8, p. 29)

**Internal evidence.** The simulated geometry is stated, but its fit to the real device is not shown. S6.1 (p. 26) describes a wedged GaP "50 µm thick on the thin edge, with a 1.5 degrees wedge angle", lifted on the thick side by "a ~70 µm thick spacer", "so that the front and the back surfaces of GaP are not parallel to the SiC surface"; Fig. S6.1a shows the wedge rising away from the SiC. Over a millimetre-sized window, 1.5 degrees changes the gap by about 26 um per mm. The paper does not say where the probe spot sits on the wedge or how the 5 um gap and the local thickness were measured. The in-situ calibration of the same detector (A-03) implies a double-pass length of 87 um, about 44 um per pass, not 60 um (the 60 um is only in the main text; 50 um is the thin edge).

**Sensitivity.** My quasi-static calculation (Gaussian magnetization of 1/e2 radius 40 um, depth 0.5 um, detector averaged over 60 um starting 40 um above the layer, probe 40 um in diameter on axis; see E-02 for the method) gives the detector field for 2 mT of: 0.93 microtesla at a gap of 5 um, 0.66 at 15, 0.48 at 25, 0.27 at 45 and 0.14 at 75 um. A gap of 25 um instead of 5 um doubles the bound; 45 um multiplies it by 3.4. The uncertainty of this model is about 20 % (profile, retardation neglected).

**Literature.** Ref. 19 (C-004) places the GaP "in close contact" with the source; no wedge-position information is given for this stack.

**Alternatives.** The probe sat near the thin edge where the gap is small. Fig. S6.1a (p. 26) shows the thin edge of the wedge resting close to the SiC, which supports a small gap at the edge, but it has no scale and the probe position is not given; at 1.5 degrees the gap grows by 26 um per mm, so 5 um holds only within about 0.2 mm of the contact edge and 25 um at 1 mm.

**Standard practice.** The distance between detector and source should be measured at the probe position and its uncertainty carried into the bound (P-4, P-26).

**Strongest reading.** The simulated geometry (5 um, 60 um) is the best case; the real gap at the probe position is not documented and can only make the bound looser.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S6.1 p. 26; Fig. S6.1a p. 26; Fig. S7.1 p. 27
- **Would settle it:** The measured gap and GaP thickness at the position of the probe (an interferometric or imaging measurement) and the bound recalculated with them.
- **Summary:** The 5 um gap is assumed for a wedged GaP lifted by 70 um; the bound scales with it.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
