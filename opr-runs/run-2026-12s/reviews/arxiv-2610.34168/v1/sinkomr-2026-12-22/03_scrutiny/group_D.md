# Group D

### D-01: geometric formula

**Check.** Recomputed: with n = (sin ts sin p0, -sin ts cos p0, cos ts) and B = (cos tf cos p, cos tf sin p, sin tf), n.B = sin tf cos ts - cos tf sin ts sin(p - p0), which is Eq. (1). With tf = 0 it reduces to a single-angle projection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The derivation is correct.

### D-02: two crossings when sample tilt exceeds field tilt

**Check.** theta = 0 requires sin(phi - phi0) = tan(th_f)/tan(th_s), which has two solutions when th_f < th_s. Equal R at both follows for any R(|theta|).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (1).

### D-03: 90 degree phase assigned to mounting

**Check.** phi0 is a free mounting parameter in Eq. (1), so a shift of the pattern is allowed; phi0 is not measured or reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Allowed by the model's free mounting phase.

### D-04: asymmetry needs more than misalignment

**Check.** Under Eq. (1) both dips sit at theta = 0, so R(theta) alone gives equal depths. Temperature drift during a sweep, which is not reported (P-20), would be a further possible cause; the claim only excludes pure misalignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (1) forces equal dip values.

### D-05: added term labelled intrinsic

**Claim (verbatim).** "To account for this asymmetry, we include in our model an intrinsic in-plane magnetoresistance term Rin-plane(φ) with a general N-fold symmetry form" (III, p. 8; Eq. (2))

**Internal evidence.** Fig. 4(b) is an assumed cos 2phi term of 0.18 ohm peak to peak added to reproduce the 25 K asymmetry. Its form is chosen, and it is not fixed by an independent measurement.

**Literature.** Li et al. found an isotropic in-plane critical field in FeSe/STO [C-001]. A study of CsV3Sb5 reports a transport twofold anisotropy that rotates with the current (abstract read) [C-009].

**Alternatives.** Lorentz-force vortex motion, normal-state anisotropic magnetoresistance, or thermal drift. Nothing in the paper excludes them.

**Standard practice.** Current-direction switching (P-17).

**Strongest reading.** A twofold contribution that Eq. (1) does not generate is needed; whether it is intrinsic to the film is not shown. The paper states that its mechanism is not understood.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Fig. 4(b), p. 9; C-009
- **Would settle it:** Repeat with the current rotated by 90 deg on the same film.
- **Summary:** A non-misalignment twofold term is needed, but its intrinsic origin is not tested.

### D-06: R(theta) taken from the measured curves

**Claim (verbatim).** "the R(θ) term can be estimated using the measured R(θ) curves (Fig. S4 in SM [30])." (III, p. 9)

**Internal evidence.** I digitized Fig. S4(a) at 600 dpi and compared it with Fig. 4(a)/S4(b). With th_f = 0.34 and th_s = 0.52 deg, theta runs from 0 to 0.86 deg, so misalignment can move R by at most dR = R(0.83 deg) - R(0). T(K): dR from S4(a) vs observed R(phi) swing (ohm): 10: 0.59 vs 0.24; 17: 16 vs 13; 19: 12 vs 14.5; 20: 8 vs 14; 25: 0.11 vs about 0.31 (the non-twofold part of Fig. 4d). Levels differ too: R(theta = 0) is 27 ohm at 17 K, 71 at 19 K, 98 at 20 K and 183.3 at 25 K, while the whole R(phi) curve spans 10-23, 35-50, 56-70 and 161.3-161.9 ohm. The paper says the in-plane term sets the level at theta = 0 (pp. 8-9), so Rc can absorb a level offset, but not an amplitude ratio (observed/dR) that runs from 0.4 to about 3: the largest theta needed on S4(a) to give the observed swing is about 0.43, 0.69, 1.06, 1.54 and 1.5 deg at 10, 17, 19, 20 and 25 K, against 0.86 deg from the quoted angles. Multiplying R(theta)/R(0) onto the in-plane level instead gives still smaller swings at 17-25 K (about 4.5 ohm at 20 K).

**Literature.** No outside source involved.

**Alternatives.** R(theta) may come from another cooldown, mounting or aged state (compare A-05), or may have been rescaled or shifted in temperature before use. None of this is stated.

**Standard practice.** Both curves from one mounting and cooldown, with any rescaling stated (P-21, P-2, P-12).

**Strongest reading.** Some V-shaped R(theta) of roughly the right size can reproduce the shapes; the curves as shown, with the quoted angles, do not give the plotted amplitudes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a),(b); Fig. 4; p. 9
- **Would settle it:** Release of the R(theta) arrays and fit script, or a plot of R(theta(phi)) computed from Fig. S4(a) over the data.
- **Summary:** The R(theta) curves shown, with the quoted angles, give swings and levels that disagree with the R(phi) data and fits.

### D-07: excellent agreement of simulation and data

**Claim (verbatim).** "our simulated R(φ) curves show excellent agreement with the experimental R(φ) curves of sample 4 measured at various temperatures [Fig. 4(a)]." (III, p. 9)

**Internal evidence.** The lines in Fig. 4(a) overlay the sample 4 points closely at 10-25 K. Their construction cannot be reproduced from Fig. S4(a) (D-06). The stand-alone 25 K simulation of Fig. 4(d) also differs slightly from the line in Fig. 4(a) (about 161.50 vs 161.57 ohm at 0 deg). The 25 K data in Fig. 4(a) also sit about 0.05 ohm above the same sweep in Fig. S4(b), without explanation. Only th_f and th_s are reported; phi0, A, phi1, Rc and any per-temperature choices are not.

**Literature.** No outside source involved.

**Alternatives.** With an unstated R(theta) shape or scale per temperature plus a twofold term, many mirror-like curves can be matched, so overlap alone does not test the model.

**Standard practice.** Parameter table, residuals and the input R(theta) (P-2, P-3, P-8).

**Strongest reading.** The drawn curves follow the data, and Eq. (1) gives the right dip positions and symmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. S4(a)
- **Would settle it:** A parameter table and a forward calculation from the measured R(theta).
- **Summary:** The curves overlap the data, but the inputs that produce them are not those shown, so the agreement does not test the model.

### D-08: fitted tilt angles

**Claim (verbatim).** "The best fits yield θfield = 0.34° and θsample = 0.52°, consistent with the case θsample > θfield" (III, p. 9)

**Internal evidence.** One pair of angles, without uncertainty. Recomputed: theta max = 0.86 deg, secondary maximum 0.18 deg (Fig. 4c shows 0.83 and 0.15). The dip positions near 45 and 300-315 deg fix the ratio: zeros require sin(phi - phi0) = th_f/th_s = 0.65. The absolute scale can only come from the R(theta) input, which does not match the data (D-06).

**Literature.** No outside source involved.

**Alternatives.** Larger or smaller angles with a rescaled R(theta) give the same line shape.

**Standard practice.** Uncertainties and an independent alignment measurement (P-3, P-18) [C-008].

**Strongest reading.** th_f/th_s is about 0.65, so th_s > th_f.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 4(a),(c); Fig. S4(a)
- **Would settle it:** Two-axis mapping of the same mounting.
- **Summary:** The ratio and th_s > th_f are supported by dip positions; the absolute values carry no uncertainty and depend on an inconsistent R(theta) input.

### D-09: twofold amplitude vanishes at low temperature

**Claim (verbatim).** "the fitted amplitude of the twofold in-plane anisotropy is vanishingly small when T ≤ 20 K." (III, p. 9)

**Internal evidence.** No fitted amplitudes are given at any temperature. The equal dips at 10-20 K (Fig. 4a) show that any twofold part is small compared with the misalignment swing. A term the size of the 25 K one (0.09 ohm amplitude) would be invisible on a 14 ohm swing at 20 K.

**Literature.** No outside source involved.

**Alternatives.** A temperature-independent small term would look the same at 17-20 K.

**Standard practice.** Report A(T) with uncertainty (P-3).

**Strongest reading.** The twofold term is small relative to the misalignment signal at T <= 20 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 4(a)
- **Would settle it:** A table of A(T) with uncertainties.
- **Summary:** Small relative to the dominant signal; no amplitudes are reported to show it vanishes.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
