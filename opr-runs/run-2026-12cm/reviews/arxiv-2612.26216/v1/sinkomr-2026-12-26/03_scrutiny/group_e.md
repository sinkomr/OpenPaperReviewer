# Phase 3: Group E, Raman and strain

### E-01: mode label

**Claim (verbatim).** "a sharp peak around 241.6 cm−1 is visible, corresponding to the E1A mode of the MoSe2" (Sec. 3.5, Fig. 5a)

**Internal evidence.** Fig. 5a shows the peak; no mode near 290 cm^-1 is evident.

**Literature.** [C-003] gives A1g at 240.5 cm^-1 for monolayer MoSe2; [C-004] A1g near 242 and E12g near 287–290 cm^-1 for 9-layer MBE films; [C-002] computes A′1 near 240 and E′ near 290 cm^-1.

**Alternatives.** None.

**Standard practice.** Assign modes from symmetry and literature.

**Strongest reading.** The peak is the MoSe2 A′1 mode.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004; C-002
- **Would settle it:** Polarization-resolved Raman.
- **Summary:** The line near 241 cm^-1 in monolayer MoSe2 is the out-of-plane A′1 (A1g) mode; the in-plane E′ mode is near 287–290 cm^-1.

### E-02: strain in ZnSe

**Claim (verbatim).** "This signal originates from the ZnSe barrier and corresponds to the 251 cm−1 line [23], which indicates the strain present inside the barrier material." (Sec. 3.5, Fig. 5a)

**Internal evidence.** The black-trace maximum reads 254±2 cm^-1 and its width is tens of cm^-1; a 3–6 cm^-1 offset is not established as strain.

**Literature.** [C-016] studies ZnSe under pressure; its abstract does not give the 251 cm^-1 value.

**Alternatives.** Disorder or small grains, Mg intermixing, fitting of an asymmetric band.

**Standard practice.** Unstrained ZnSe reference measured on the same instrument and a peak fit.

**Strongest reading.** The band is consistent with ZnSe-like LO phonons from the cap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-016
- **Would settle it:** Fit and reference spectrum; XRD strain.
- **Summary:** The broad band's maximum reads about 254 cm^-1, not 257, and no fit, unstrained reference or alloy alternative is given.

### E-03: monolayer persists under cap

**Check.** The line is present under the cap at the same position within 0.3 cm^-1. As 'another indication' this holds for the MoSe2 lattice; it does not quantify defects, and linewidths are not compared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5b
- **Summary:** The MoSe2 A′1 line survives under the cap at nearly the same position.

### E-04: position unchanged

**Check.** Values read from Fig. 5b (12 and 19 points): difference of means −0.19 cm^-1, standard error 0.09, permutation p ≈ 0.06. Spots are not independent samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** The distributions overlap; this review's permutation test on read values gives p ≈ 0.06.

### E-05: mean Raman shifts

**Claim (verbatim).** "The mean Raman shift of E1A for bare and capped MoSe2 is calculated to be 241.6 cm−1 and 241.34 cm−1, respectively." (Sec. 3.5; Fig. 5 caption)

**Internal evidence.** The mean cross of the bare box in Fig. 5b lies near 241.53 and the 12 read points average 241.54; 241.6 matches the median line. The shift is then about 0.19–0.2 cm^-1, not 0.26. Capped 241.34–241.36 agrees.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Quote means with standard errors.

**Strongest reading.** Bare mean about 241.54, capped about 241.34 cm^-1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** The tabulated Raman values.
- **Summary:** The plotted bare mean marker and points give about 241.54, not 241.6 (the median is about 241.62).

### E-06: Raman verifies strain

**Claim (verbatim).** "Raman spectroscopy to verify the strain on the 2D/3D junction." (Abstract; Sec. 4)

**Internal evidence.** The observed difference is about 0.2 cm^-1 with scatter of 0.23–0.26 cm^-1 (standard deviation) and no calibration or instrument uncertainty.

**Literature.** The A′1 mode is nonlinearly strain dependent in theory [C-002]: about 7 cm^-1 per % below 1 % (as [C-003] reads it), then nearly pinned. An experiment on biaxial strain gives 3.35 cm^-1 per % [C-003].

**Alternatives.** Doping, dielectric environment or laser heating can also move the A′1 line.

**Standard practice.** Track the E′ mode, or both modes, with a calibration line.

**Strongest reading.** Raman shows no large change of the MoSe2 lattice vibration under the cap; strain is bounded only loosely, at roughly 0.1 % order.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-002; C-003
- **Would settle it:** E′ and A′1 positions with Si-referenced calibration on the same flakes before and after capping.
- **Summary:** The data bound any A′1 shift to a few tenths of a cm^-1 but, uncalibrated and with a mode whose strain coefficient differs between theory and experiment, do not measure the strain.

### E-07: strain and exciton shift estimate

**Claim (verbatim).** "Assuming the relation between the line shift and the applied strain being 10 cm−1 per 1% [30], this would result in a tensile strain of around 2.6×10−2 %." (Sec. 4)

**Internal evidence.** 0.26/10 = 0.026 % reproduces the arithmetic. The next sentences take [31–33] to give 27–42 meV to higher energy per 1 % and obtain +1.1 meV.

**Literature.** [C-002] gives the ~10 cm^-1 softening below 1 % for E′ and a smaller one for A′1 (about 7 cm^-1 per % as [C-003] reads it, which would give 0.037 %). [C-003] measures 3.35 cm^-1/% for A1g (biaxial) with 103 meV/% exciton redshift. [C-001] measures −27±2 meV/% (uniaxial): a redshift. So the implied shift is negative: from about −0.7 meV (uniaxial figures) to about −8 meV if all of 0.26 cm^-1 is biaxial strain (0.078 %×103).

**Alternatives.** The 0.2 cm^-1 may not be strain at all.

**Standard practice.** Use the coefficient of the measured mode and the correct sign.

**Strongest reading.** Any tensile strain would redshift the excitons; it cannot produce the blueshifts; the strain is of order 0.03–0.08 % if the whole shift is strain, and the implied exciton shift (−0.7 to −8 meV) is uncertain by an order of magnitude.

**Defence pass.** Sec. 4 already concludes that the estimated shift is "too low to fully explain" the difference but "cannot be fully neglected", and the conclusions list strain as one of three possible causes. Both statements survive the corrected coefficient and sign, so the severity is Minor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-003
- **Would settle it:** Recompute with A′1 coefficients, or measure E′.
- **Summary:** The 10 cm^-1/% of [30] is for the in-plane E′ mode, not the measured A′1 line, and tensile strain lowers the exciton energy, not raises it.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
