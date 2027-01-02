# Scrutiny, group B: YVS quantum oscillations

### B-01: Three YVS frequencies

**Check.** The 50, 166 and 8794 T peaks are clear in Fig. 2(b) and its inset. No frequency uncertainties are quoted. Rosenberg et al. report 40 T (seen only at tilted field) and 8.72 kT in the preprint read [C-002], consistent in scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); C-002
- **Summary:** Peaks are clear; no uncertainties are given.

### B-02: A large orbit of 8.8 kT in YVS

**Claim (verbatim).** "In YVS, our high-field data reveal a large electron pocket with a quantum oscillation frequency of 8.8 kT" (Abstract; Fig. 2(a,b))

**Internal evidence.** The oscillation is visible in the unprocessed f_TDO above about 60 T (Fig. 2(a) inset), appears as a single FFT peak at 8794 T, and the fan diagram of Fig. S5(d) gives 8945 T (1.7% higher; the paper does not comment).

**Literature.** Rosenberg et al. reported 8740 T at 0 degrees by torque to 41.5 T [C-002, preprint].

**Alternatives.** A background or filtering artefact is excluded by the oscillation being visible in the raw trace. Electron character rests on DFT, not on a measurement here.

**Standard practice.** Raw data, spectrum and independent earlier observation are present (P-5). (P-2, P-4, P-5)

**Strongest reading.** A large orbit of about 8.8 kT exists in YVS; its electron character follows the DFT assignment.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), S5(d); C-002
- **Summary:** Visible in raw data and fan diagram; agrees with earlier torque data.

### B-03: Heavy mass of 2.8 m0

**Claim (verbatim).** "and a heavy effective mass of 2.8 m0 (m0 is the free-electron mass)" (Abstract; p.6; Fig. 2(c); Table I)

**Internal evidence.** p.6 defines the effective field as 1/<B> = (1/Bmin + 1/Bmax)/2; for the 40-85 T window of Fig. 2(c) this is 54.4 T. The green curve drawn in Fig. 2(c), digitized from the embedded image, is an exact LK form with X/T = 1.007 per K (rms 0.006 of the normalized amplitude). Since X = 14.69 (m*/m0) T/B, this is m* = 1.007 x 54.4 / 14.69 = 3.73 m0, or m* = 2.78 only if B = 40.6 T, the lower end of the window. An LK fit with free amplitude to the four plotted points gives about 3.7 (the 2.9 and 4.2 K points alone, about 3.1); 2.78 at 54.4 T predicts 0.61 and 0.33 where 0.41 and 0.20 are plotted. A second digitization in Phase 7 gave the same result and recovers the quoted alpha, beta, alpha' and beta' masses within 7%.

**Literature.** Rosenberg et al. found 3.3 m_e for this orbit [C-002, preprint], closer to the recomputed value than to 2.8 (effective field of that fit not checked).

**Alternatives.** A different effective-field convention would explain the number: B = Bmin reproduces 2.78. That convention is not the one stated, and it biases the mass low, because amplitude damped by a Dingle factor is weighted towards the high-field end of the window. Digitization error cannot produce a 34% shift (control curves agree within 7%).

**Standard practice.** An LK mass needs a stated effective field consistent with the fit, a narrow or justified window, and an uncertainty (P-8, P-2). (P-2, P-6, P-8)

**Strongest reading.** The gamma orbit is heavy. This narrower statement holds; the value 2.8 m0 does not: the paper's curve and field definition give about 3.7 m0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(c) curve and inset table; p.6 definition of <B>; C-002
- **Would settle it:** Refit the gamma amplitudes with the stated effective field (or state the field actually used) and give the fit uncertainty; publish the FFT amplitudes.
- **Summary:** The orbit is heavy, but 2.8 fits the plotted curve only at 40 T; the stated window gives about 3.7.

### B-04: Large pocket covers ~67% of the Brillouin zone

**Claim (verbatim).** "This large pocket occupies approximately 67% of the Brillouin zone (BZ) area." (Abstract; p.7; conclusion)

**Internal evidence.** Orbit area S = 2 pi e F / hbar = 2 pi (1.602e-19 C)(8794 T)/(1.0546e-34 J s) = 8.39e19 m^-2. Hexagonal BZ area = 8 pi^2/(sqrt(3) a^2) with a = 5.5241e-10 m: 1.494e20 m^-2. Ratio 0.562. Equivalently the whole zone corresponds to 15.65 kT, and 67% would need 10.5 kT. The calculated 9486 T orbit, to which p.7 attaches the 67%, gives 0.606; the unshifted 9746 T gives 0.623.

**Literature.** Rosenberg et al. quote about 70% for their 8.72 kT orbit [C-002, preprint]; the same arithmetic does not give that either.

**Alternatives.** A different lattice constant would need a = 6.0 A. A different definition of the area (for example a projection over kz) is not stated, and the abstract attaches the figure to the measured pocket.

**Standard practice.** Recomputable numbers should agree with their inputs (P-6). (P-6)

**Strongest reading.** The narrower statement that holds: the 8.8 kT orbit is a large pocket enclosing more than half (56%) of the hexagonal zone cross-section. The figure 67% is wrong.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract; Fig. 2(b) frequency 8794 T; Table 2 a = 5.52410 A
- **Would settle it:** State the area used; the Onsager relation with the paper's own a gives 56% (61% for the DFT orbit).
- **Summary:** The pocket is large, but the paper's own frequency and lattice constant give 56%, not 67%.

### B-05: alpha and beta masses

**Check.** Digitized curves give 0.36 and 0.41 at the harmonic-mean field 25.5 T, within 7% of the quoted 0.34 and 0.39. No uncertainties are given, and the 15-85 T window is wide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6, Fig. 2(c)
- **Summary:** Drawn fits reproduce the quoted masses at the stated field to within 7%.

### B-06: Why the large heavy orbit is seen

**Claim (verbatim).** "a substantial enhancement of A0 arises when the curvature of the Fermi surface becomes small as happens near kz ~ 0 in YVS, thereby enabling the detection" (p.8)

**Internal evidence.** The argument uses the 1/sqrt(d2S/dk2) factor, but no S(kz) curve, curvature value or amplitude estimate is shown; Fig. 3(a) is a perspective rendering.

**Literature.** Rosenberg et al. describe the orbit as two-dimensional-like from its angle dependence, with some kz splitting [C-002].

**Alternatives.** The absence of the 5.6 kT neck could also follow from its Dingle factor or from the DFT geometry being inexact.

**Standard practice.** The claim needs the quantity it invokes. (P-3, P-5)

**Strongest reading.** A nearly flat section at kz = 0 is a plausible reason for the large amplitude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8
- **Would settle it:** Plot S(kz) of the DFT sheet and compare the curvature factor with that of the unseen 5.6 kT neck.
- **Summary:** No S(kz) or curvature is shown or compared.

### B-07: Breakdown triangle orbit is about 2 kT

**Check.** Triangle with circumradius half a zone side has area 1/8 of the hexagon; 15.65 kT / 8 = 1.96 kT. The paper concludes, with due caution, that this may not explain the 1.2 and 1.4 kT peaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.12
- **Summary:** Area ratio and frequency recompute.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
