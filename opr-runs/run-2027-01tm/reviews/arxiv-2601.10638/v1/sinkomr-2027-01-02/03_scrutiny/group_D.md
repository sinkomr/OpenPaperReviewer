# Phase 3: Group D: Model, sign of the impedance and mechanism

### D-01: model sign map

**Claim (verbatim).** "a Im ρxx of positive sign appears when Ωint approaches the order of Ωext , while Im ρxx takes negative values for a wide range of f /Ωext when Ωint /Ωext ≪ 1." (p. 6, Fig. 3a)

**Internal evidence.** Deposited numerics [C-012] (alpha = 0.1, beta = 0.05): at the smallest current (6.9e4, j/j_th = 0.008 in Fig. 3a) the inductance is positive-Im at the lowest computed f/Omega_ext = 0.008 for all 430 ratios; e.g. at Omega_int/Omega_ext = 1e-3 Im is positive up to f/Omega_ext = 0.3. Linearising Eqs. (11,12,9) gives Im proportional to Omega_ext(K - omega^2) + small terms, K = (1+alpha^2) Omega_int Omega_ext, with the overall sign taken as in Eq. (18), so negative sign needs omega^2 > K, i.e. f/Omega_ext above about sqrt(ratio). The deposited small-current numerics change sign at a higher value, f/Omega ~ sqrt(ratio)/alpha on the file's axis (0.32 at ratio 1e-3, against 0.03 from the equations), and their tilt-free response rolls off near f/Omega = 1 rather than alpha = 0.1. This is what would be seen if that axis were in units of alpha Omega_ext (reviewer inference; the file header says omega/Omega_p). The column is labelled -L; its sign agrees with the colours of Fig. 3a and with Eq. (18) at high frequency. At larger currents (tilt depinned) negative Im extends to low f for small ratios.

**Literature.** [C-010], for spiral magnets, also finds that the sign depends on the ratio of pinning frequencies and on frequency.

**Alternatives.** Not applicable. The sentence is qualified by 'a wide range of f/Omega_ext' and preceded by 'depends on the current density'; as a description of the computed window it largely holds, but it does not reach the measurement's f/Omega_ext.

**Standard practice.** State the frequency and current conditions with the ratio. (P-12)

**Strongest reading.** Negative Im occurs for Omega_int small compared with omega^2/Omega_ext, or for currents above the tilt depinning threshold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Eqs. (9,11,12); C-012
- **Would settle it:** State j/j_th, f/Omega_ext and Omega_int/Omega_ext appropriate to the experiment and evaluate the model there.
- **Summary:** Small-current numerics give positive Im at the lowest frequencies for every pinning ratio; negative needs omega^2 above about Omega_int Omega_ext (file axis: sqrt(ratio)/alpha) or large current.

### D-02: role of friction

**Claim (verbatim).** "The experimental observation of a negative Im ρxx of DWs over a wide range of parameters, in combination with our numerical calculations, thus heralds an important role of friction in DW dynamics" (pp. 6-7)

**Internal evidence.** The drive is about 17 Hz, so f is tiny compared with any plausible Omega_ext. In linear response negative Im then needs Omega_int below omega^2/Omega_ext. Estimate (reviewer, order of magnitude): dipolar Bloch-Neel anisotropy gives a tilt frequency near gamma mu0 Ms N/2, about 1e9 to 1e10 s^-1 for Ms about 1e5 A/m (from 0.7 muB/Nd, Fig. 2d) and N of order 0.1-1; the model omits it. A depinned tilt (j above j_th) would remove the condition, but j_th for the device is not estimated.

**Literature.** Negative apparent inductance is not a signature of dissipation by itself: it also arises from circuit capacitance [C-003] or heating [C-004].

**Alternatives.** As in B-04; model-independent Cole-Cole evidence (B-06) was not seen. The published caption of Extended Data Fig. 4 reports a negative sign at all explored frequencies and currents [C-011]; that shows the observation, not that the model is in the regime that gives it. The Discussion names weak DM or dipolar interactions as a condition (p. 9), without showing that NdAlSi meets it.

**Standard practice.** Sign, size and frequency dependence matched with one parameter set (P-12). (P-12)

**Strongest reading.** If tilt pinning is negligible or the tilt is depinned, the model gives the observed sign with friction setting the response.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6-7, Eqs. (7,11,12); C-003; C-004; C-012
- **Would settle it:** Determine j/j_th and the tilt anisotropy of the walls; measure Im(f).
- **Summary:** The sign is compatible with a friction-dominated wall only if intrinsic tilt pinning is negligible; that is assumed, not measured.

### D-03: Eq. (2) limit

**Check.** Eliminating phi from Eqs. (11,12) reproduces Eq. (2) exactly; the stiffness (1+alpha^2) Omega_int Omega_ext vanishes as Omega_int goes to zero. The friction coefficient then is alpha Omega_ext. 'Kinetic energy' refers to the inertial term.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2,11,12)
- **Summary:** Eq. (2) follows from Eqs. (11,12) and its stiffness term vanishes with Omega_int.

### D-04: sliding versus tilting

**Claim (verbatim).** "Spin dynamics simulations reveal that domain wall sliding dominates over spin tilting" (Abstract)

**Internal evidence.** From Eqs. (11,12) with Omega_int to 0: X = nu(1+alpha beta)/(1+alpha^2)/(i omega + alpha Omega_ext), and phi/X is of order Omega_ext/(i omega), much larger than 1 at low f. In Eq. (9) the emf is d(phi)/dt - beta dX/dt, so it is carried mainly by the tilt. The Discussion itself says the tilt 'acquires a large oscillation amplitude'.

**Literature.** No source needed.

**Alternatives.** The ratio Omega_int/Omega_ext is chosen to obtain the observed sign; simulations do not determine it.

**Standard practice.** State in what sense 'dominates' is meant and show amplitudes. (P-12)

**Strongest reading.** For Omega_int much smaller than Omega_ext, the restoring energy is set by the sliding coordinate (the tilt is nearly free).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (9,11,12); p. 9
- **Would settle it:** Plot X, phi and the two emf terms at the experimental parameters.
- **Summary:** Sliding dominates only as the pinning-energy scale, which is an input; the emf comes mainly from the tilt rate and the tilt amplitude is larger.

### D-05: phase delay

**Check.** Eqs. (9,11,12) give Im from the lag of X and phi behind the drive; this is standard response theory and holds for the model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (9,11,12)
- **Summary:** An out-of-phase emf in this model comes only from the phase lag of the coordinates.

### D-06: Eq. (10)

**Claim (verbatim).** "Finally, the first harmonic response of the imaginary impedance Im ρxx = Im V 1f /lja.c. in the limit of Ωint ≪ Ωext , is obtained as" (Methods, Eq. (10))

**Internal evidence.** At f to 0 the linear term of Eq. (10) goes as 1/(alpha Omega_ext), Eq. (18) as 1/(alpha^2 Omega_ext). Linearising Eqs. (9,11,12) gives Im proportional to -omega (1+alpha beta)^2/(1+alpha^2) Omega_ext/(omega^2 + alpha^2 Omega_ext^2), which agrees with Eq. (18) in form and size. (Taken literally, with V as the measured voltage, the minus sign of Eq. (9) gives the opposite overall sign; the sign convention is not stated.) The nonlinear term scales as Omega^-4 where dimensions (and Eq. (19)) require Omega^-3. Fig. 3a uses numerics, so conclusions do not depend on Eq. (10).

**Literature.** No source needed.

**Alternatives.** A redefinition of Omega_ext could absorb part of the linear discrepancy but not the dimensions.

**Standard practice.** Check limits. (P-13)

**Strongest reading.** The correct linear result is the expression above.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (10,11,12,18,19)
- **Would settle it:** Corrected Eq. (10).
- **Summary:** Eq. (10) disagrees with Eq. (18) and with linearised Eqs. (11,12), and its nonlinear term has inconsistent dimensions.

### D-07: nearly degenerate walls

**Claim (verbatim).** "NdAlSi, where Néel and Bloch DWs are nearly degenerate and the spin rotation plane at the DW can easily tilt [27, 28]." (p. 4)

**Internal evidence.** This premise justifies Omega_int much smaller than Omega_ext, on which the sign explanation rests.

**Literature.** [C-001] reports bulk order and no Neel/Bloch wall energies. [C-002] finds the DM interaction weak, which favours a small Omega_int from DMI, but does not treat walls.

**Alternatives.** Dipolar and crystalline in-plane anisotropy also set the tilt stiffness.

**Standard practice.** Micromagnetic estimate or imaging of wall type. (P-12)

**Strongest reading.** DMI in NdAlSi is probably weak [C-002].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; C-001; C-002
- **Would settle it:** Wall-energy calculation including dipolar terms, or wall-type imaging.
- **Summary:** Neither cited work studies domain walls; weak DMI in one of them does not bound the dipolar wall anisotropy.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06
- Registry changes made in this phase: none
