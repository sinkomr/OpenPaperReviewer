# Phase 3: Group D, Optical and acoustic modelling

### D-01: Mean strain

**Check.** With strain in Mn3Sn about 2.1 times that in matched-impedance MgO (velocity ratio), a 6.4e-4 N-wave and d/s = 6.4 ps gives two pulses of width about 7 ps with amplitude close to Fig. 4a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the stated strain model.

### D-02: Absorption depth and resolution

**Check.** 525 nm/(4 pi x 3.0) = 13.9 nm, and delta/s about 3 ps, consistent with the simulated 3.7 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** delta = lambda/(4 pi k) = 13.9 nm.

### D-03: Peaks from parameter choice

**Claim (verbatim).** "by varying photoelastic parameters it is possible to get picosecond peaks in the photoelastic response. This conclusion does not depend on the exact mechanism of photoelasticity" (Analysis, p. 11)

**Internal evidence.** This review’s own transfer-matrix calculation (05_methods, topic 4) reproduces the shapes of Fig. 4c and 4d for the stated parameters.

**Literature.** None needed.

**Alternatives.** Not applicable to an existence statement.

**Standard practice.** Fig. S4 titles read n = 0.6+0.3i; with 0.3i this review finds rotation below 0.3 µrad (for the Fig. 4c parameters), so they should read 3i.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Independently reproduced with a transfer-matrix calculation.

### D-04: Anisotropy required

**Check.** At normal incidence an isotropic film gives identical rx and ry, so linear polarization is unchanged apart from magneto-optical terms, shown here to be weak (B-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from symmetry at normal incidence.

### D-05: Isotropic index excluded by sign

**Claim (verbatim).** "The attempt to find any combination of p13 and p23 for isotropic dielectric function ε0 (i.e. nx = ny) fails because of the opposite sign for ψ(t) when ϑ(t) shows picosecond peaks" (Analysis, p. 12)

**Internal evidence.** For nx = ny the signal is theta + i psi proportional to (p13 - p23) F(t), with F(t) one complex overlap integral, so the whole search is one phase angle. This review scanned it (s = 4.7 km/s, d = 30 nm, film on MgO). With the sign of psi that reproduces Figs. 4c-4f, no phase gives the measured pattern, as the paper says. With the opposite sign, which is what the Jones vector in S4.2 implies, phases of about 148-172 deg with |p13 - p23| near 0.06 give notched rotation and notch-free ellipticity with dips negative and plateaus positive, at nx = ny = 0.6+3.0i. The window is marginal: the rotation spike rises above zero only below about 160 deg, where the rotation plateau is small.

The convention: Methods states positive psi is counter-clockwise for an observer looking along -z. S4.2 writes E = (-theta + i psi, 1) exp(-i omega t) and calls psi > 0 counter-clockwise. Evaluating E at omega t = 0 and pi/2 gives (0,1) then (psi,0): clockwise for that observer.

**Literature.** None needed.

**Alternatives.** The experimental sign also depends on waveplate orientation and detector wiring; no calibration with a known ellipticity is reported.

**Standard practice.** Calibrate the sign of psi against rotation with a waveplate (P-3).

**Strongest reading.** Under one sign convention, the isotropic-index model cannot match both signals. The solutions found under the other are not fits: ellipticity/rotation is about 3.5-6 (peak to peak) against about 3 measured, and at 20 nm the notch needs about 136-152 deg, so one phase serves both films only near 148-152 deg. The paper's conclusion (p. 13) asks for anisotropy of the dielectric and/or photoelastic properties, which holds either way.

![Model sign test](../figures/model_sign_test.png)

*Review’s own calculation, not data from the paper: simulated rotation (left) and ellipticity (right) for the Fig. 4e parameters and for an isotropic index with the opposite ellipticity sign.*

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14, S4.2; 05_methods topics 2 and 4
- **Would settle it:** A calibration of the ellipticity sign relative to rotation with a known retarder, and a consistent statement of the convention used in data and code.
- **Summary:** The result flips with the sign convention of ellipticity, which the paper states inconsistently.

### D-06: Fit at 30 nm

**Claim (verbatim).** "Figure 4e demonstrates that the combination of photoelastic parameters (see the caption to Figure 4) that gives peaks for ϑ(t) in a 30-nm Mn3Sn layer, and the sign of ψ(t) agrees with the experiment." (Analysis, p. 12-13)

**Internal evidence.** The dotted rotation curve has the notched shape. The dotted ellipticity is much weaker than the data and lacks its broad plateau; this review obtains dips near 7 µrad and a plateau near 1 µrad, against about 20 (lead), 30 (trail) and 15 µrad measured (Fig. 2d), while rotation comes out near its measured size (11 µrad). Fig. 4e is in arbitrary units and appears to draw the measured rotation and ellipticity on different scales: in Fig. 2 ellipticity is about three times rotation, in the model about 0.5-0.6. nx = 0.6+3.7i lies outside the fitted 2.8-3.2. For film on MgO it gives Tx/Ty of about 0.52 (30 nm) and 0.64 (20 nm), where Table S1 has 1.06 and 1.05 (errors 1-8%). The paper states the index is out of range and calls the result semi-quantitative.

**Literature.** None needed.

**Alternatives.** Surface-localized photoelasticity, named by the paper; or an isotropic index (D-05).

**Standard practice.** Fit within measured constants and report parameter uncertainty (P-13, P-14). Changing phi_x by 0.03 pi changes the simulated ellipticity shape strongly.

**Strongest reading.** A hand-chosen parameter set reproduces the rotation shape and the dip signs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e, Table S1, p. 13
- **Would settle it:** A global fit to all four traces with n fixed by ellipsometry, with parameter intervals.
- **Summary:** Signs agree, but the fit misses the ellipticity and uses an index that conflicts with the measured transmittance.

### D-07: Two thicknesses

**Claim (verbatim).** "The existence of picosecond peaks in the experimental ϑ(t) and its absence in ψ(t) for the layers with two thicknesses are therefore qualitatively consistent with the simulations." (Analysis, p. 13; Fig. 4f)

**Internal evidence.** Both simulated rotation curves have narrow structure and both ellipticity curves do not; reproduced by this review (20 nm rotation shows a central spike). Peak widths, amplitudes and positions differ visibly at 20 nm.

**Literature.** None.

**Alternatives.** Other parameter sets, D-05.

**Standard practice.** As D-06.

**Strongest reading.** As written: a qualitative consistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, f
- **Summary:** The presence and absence of peaks match qualitatively.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06
- Registry changes made in this phase: none
