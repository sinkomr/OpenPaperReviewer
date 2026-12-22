# Scrutiny: group C

### C-01: Symmetry-allowed potential

**Check.** In D2h, Q_IR^2 is Ag for any one-dimensional IR representation, and Q_IR Q_R E is Ag when E has the polarization of Q_IR. The model keeps one IR and one Raman mode and no Q_IR^2 term in the probe polarizability (see C-07 and C-08). The geometry in crystal axes is not stated, so the selection rules for the measured configuration cannot be checked (P-21).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The three terms are allowed for a suitable field component; they are a minimal choice, not a complete one.

### C-02: Raman damping from single-pulse lifetime

**Claim (verbatim).** "We set the normalized Raman-mode damping constant to γR = 0.005 to match the phonon lifetime extracted in the single pulse measurements." (Sec. IV)

**Internal evidence.** No lifetime appears anywhere. With the paper's definition, amplitude decay time = 1/(gamma*2*pi*f) = 1/(0.005*7.23 ps^-1) = 28 ps, a power linewidth of 2*gamma*f = 0.012 THz. The A line in Fig. 2c is about 0.05 THz wide, which gives gamma about 0.02 or less (the finite scan window can broaden it).

**Literature.** Frenzel et al. obtain 1.7(4) ps and 1.5(1) ps for the two MAPbBr3 lines at 80 K [C-002].

**Alternatives.** A time-domain fit over a longer record than shown could give 28 ps.

**Standard practice.** Show the fit (P-4).

**Strongest reading.** The value is an input of unverified origin. It affects simulated peak heights, not positions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Sec. IV; C-002
- **Would settle it:** Report the fitted lifetimes and fit window.
- **Summary:** No lifetime is reported, and the line widths visible point to a much larger damping.

### C-03: Results insensitive to IR damping

**Claim (verbatim).** "We emphasize that the results presented below remain valid under variations of γIR within an order of magnitude" (Sec. IV, App. A)

**Internal evidence.** Fig. 5 covers 0.001 to 0.01. The paper's own App. A says the B feature grows as gamma_IR falls. The reviewer's re-simulation (05_methods, Topic 3) gives B/A2 = 1.21, 0.94, 0.79, 0.56, 0.37 for gamma_IR = 0.001, 0.006, 0.01, 0.02, 0.04. The 0.68 THz eps2 peak in Fig. 2c is about 0.055 THz wide, so gamma = width/(2f) = 0.04.

**The paper's own account.** App. A says that B grows as gamma_IR falls and A1, A2 as it rises, and Fig. 5 shows all three features over 0.001 to 0.01, one order of magnitude. Within that range the claim holds for which peaks appear. In the re-simulation B falls to 0.37 of A2 at 0.04, close to the data (about half of A2), and is hardly distinct from the neighbouring ridge by 0.06.

**Literature.** Ref. 18 was reached only as an abstract [C-005], so its damping value is unchecked.

**Alternatives.** The replotted eps2 curve may be broadened or from another temperature.

**Standard practice.** Take damping from data at the measurement temperature (P-4, P-20).

**Strongest reading.** The positions of the peaks do not depend on gamma_IR over 0.001 to 0.04; their relative heights do.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. 2c
- **Would settle it:** Fit gamma_IR from the eps2 data at 80 K and rerun; report peak-height ratios against gamma_IR.
- **Summary:** The three peaks persist over the tested range; B's height does not stay fixed, and the plotted resonance suggests damping above that range.

### C-04: Phonon-mediated rather than purely photonic

**Claim (verbatim).** "reveals that the dominant pathway is phonon-mediated rather than purely photonic." / "The purely photonic TPA mechanism can be readily excluded" (Abstract; Sec. IV)

**Internal evidence.** The TPA simulation gives a continuous line at omega_t = omega_R; the data show discrete A1 and A2. That comparison is sound for a drive c*E^2 built from the free-space waveform measured in ZnTe.

**Literature.** A preprint sharing authors with this paper finds that propagation in birefringent twinned LaAlO3 produces spurious features in 2D TKE and can mimic anharmonic coupling [C-006]. Frenzel et al. treat MAPbBr3 as absorbing, dispersive and, when orthorhombic, birefringent; they also see the single-pulse 1.15 THz oscillation in a 400 nm film, which argues against propagation as the origin of that line but does not test the 2D peaks [C-002].

**Alternatives.** Inside the crystal the field is filtered and rings at IR resonances, including 0.68 THz; an electronic drive by that field need not give a smooth line. Nothing in the paper excludes it. Sample thickness is not given.

**Standard practice.** Model the internal field (P-18).

**Strongest reading.** An instantaneous two-photon drive by the incident pulse, with no propagation effects, does not reproduce the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Sec. III; Sec. IV; C-006; C-002
- **Would settle it:** Simulate TPA with the field inside the crystal (measured dielectric function, thickness, birefringence), or measure the 2D response of a much thinner crystal.
- **Summary:** Instantaneous TPA with the incident waveform fails, but propagation in the crystal is not considered.

### C-05: IRS captures all three peaks, IRRS misses B

**Claim (verbatim).** "While the combined photo-phononic IRRS mechanism reproduces peaks A1 and A2, it fails to account for peak B. In contrast, the purely phononic IRS, despite being off-resonant, successfully captures all three peaks." (Sec. IV)

**Internal evidence.** For one Raman mode the statement about positions is right, and the reviewer's re-simulation agrees. Heights disagree: in Fig. 3c the IRS panel has B as the strongest peak, while in the data B is much the weakest (about half of A1 or less, judged by colour).

The height mismatch depends on the damping used: with gamma_IR near 0.04 the simulated B is weak, as measured (05_methods).

**Literature.** A second twist mode near 1.36 to 1.41 THz is reported [C-001, C-002].

**Alternatives.** IRRS with a second Raman mode Q_B: its difference-delay peak lies at (f_B - f_IR, f_B) = (0.68, 1.36), the same point as (f_IR, f_B). The re-simulation with coupling 0.35 times that of the 1.15 THz mode gives A1 : A2 : B = 0.74 : 1.00 : 0.41 (05_methods).

**Standard practice.** Compare heights and test the obvious second mode (P-19, P-20).

**Strongest reading.** A single-Raman-mode IRRS model does not produce peak B.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-001; C-002
- **Would settle it:** Fit peak heights with a and b both free and with a second Raman mode at 1.36 THz.
- **Summary:** IRS matches positions but, at the damping used, not heights; IRRS fails only if no second Raman mode exists.

### C-06: 1.15 THz mode arises from anharmonic coupling, not from the field

**Claim (verbatim).** "the commonly observed 1.15 THz Raman-active Ag mode is not excited directly by the THz electric field. Instead, it emerges through cubic anharmonic coupling" (Abstract; Sec. V.A)

**Internal evidence.** The 1.15 THz features are A1 and A2. Sec. IV states that IRRS reproduces both and that IRS and IRRS share their origin there. The IRRS drive is b*Q_IR*E: the THz field enters directly and no lattice anharmonicity is needed. The only discriminator offered is peak B at 1.36 THz, which is a different frequency and is open to another reading (C-05, C-07). The data therefore do not choose a over b for the 1.15 THz mode. Both models do involve the 0.68 THz IR mode, and neither instantaneous two-photon drive by the incident pulse gives the discrete A1 and A2 (Fig. 3c).

**Literature.** Khalsa et al. find, for SrTiO3, IRRS larger than ionic Raman scattering by orders of magnitude, and say generality needs further study [C-004]. Frenzel et al. left the pathway open and favoured a photonic one [C-002].

**Alternatives.** IRRS; electronic drive by the internal field (C-04).

**Standard practice.** An observable that separates a from b (P-19). Not provided.

**Strongest reading.** The two-pulse response of the 1.15 THz mode involves the 0.68 THz IR mode, by IRS or IRRS, and is not instantaneous two-photon excitation by the incident pulse. That the field does not act directly, and that the coupling is lattice anharmonicity, are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Sec. IV; Fig. 3c; C-004
- **Would settle it:** Tune or narrow the pump so that IRS and IRRS have different resonance conditions, or fit a and b jointly with a second Raman mode included.
- **Summary:** Involvement of the 0.68 THz mode is supported; anharmonic coupling without direct field action is not, since IRRS reproduces the same peaks.

### C-07: 1.36 THz feature as a two-phonon response

**Claim (verbatim).** "a satellite feature at 1.36 THz is identified as a two-phonon Raman response of the same infrared-active mode." (Abstract)

**Internal evidence.** The argument is 1.36 = 2 x 0.68 plus an IRS simulation. The simulation contains no two-phonon Raman process in the usual sense (polarizability quadratic in Q_IR): the signal is Q_R only (Eq. 4), and peak B is the 1.15 THz oscillator forced off resonance at 0.68 x 2. The simulated B is the strongest peak; the measured one the weakest.

**Literature.** Raman tables give a twist mode at 47 cm^-1 (1.41 THz) in orthorhombic MAPbBr3 [C-001]; strong modes below 50 cm^-1 appear at 80 K [C-003]; the earlier TKE study lists 1.39 THz [C-002]. None of these involves a THz-driven IR mode for the Raman lines.

**Alternatives.** A first-order Raman mode excited like the 1.15 THz mode (IRRS or TPA); it also explains the single-pulse line. The IR resonance at 1.36 THz in Fig. 2c, driven directly, is a further candidate not discussed.

**Standard practice.** Exclude one-phonon lines first (P-17); follow temperature or isotope dependence (P-9).

**Strongest reading.** A 1.36 THz feature exists; its frequency is compatible with 2 x 0.68 THz and also with a known Raman mode.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-001; C-002; C-003; paper: Fig. 3c; Sec. III
- **Would settle it:** Temperature and polarization dependence of the 1.36 THz line against 2 x f(0.68 mode), or a pump filtered to remove 0.68 THz.
- **Summary:** A known octahedral-twist Raman mode sits at this frequency and is not excluded.

### C-08: Strong quadratic coupling observed

**Claim (verbatim).** "The observation of strong quadratic coupling involving the infrared-active phonon" (Abstract)

**Internal evidence.** a is a free phenomenological constant with no value, and M and Z* are set to 1, so strength cannot be stated. Sec. I describes coupling between IR phonons and electronic polarizability, but the model's coupling is phonon to phonon (a*Q_IR^2*Q_R) and the signal is Q_R (Eq. 4).

**Literature.** A direct two-phonon Kerr response has been reported elsewhere [C-007]; it is not the model used here.

**Alternatives.** As for C-07 [C-001].

**Standard practice.** A magnitude with units (P-8).

**Strongest reading.** If peak B were 2 x f_IR, some nonzero quadratic coupling would be implied, of unknown size.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: Eqs. 1-4; Sec. I; C-001
- **Would settle it:** Extract the coupling constant in physical units from calibrated fields and compare with other materials.
- **Summary:** No coupling strength is extracted and the feature it rests on is not identified.

### C-09: IRS reduces to IRRS off resonance

**Claim (verbatim).** "in the non-resonant regime, the IR-active mode undergoes a forced oscillation driven by the external field" (Sec. IV)

**Internal evidence.** Q_IR follows E only far below the resonance. The 0.68 THz mode is within the pump spectrum (Fig. 2c), so during the pulse it is driven at resonance and lags E. The shared peak positions of the two models are nevertheless found numerically.

**Literature.** None cited for the reduction.

**Alternatives.** Not applicable.

**Standard practice.** State the validity condition.

**Strongest reading.** During pump overlap both drives give similar A1 and A2 peaks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; Fig. 2c; App. B.3
- **Would settle it:** State the frequency range in which Q_IR is proportional to E and compare with the pump.
- **Summary:** The IR mode lies inside the pump band, so calling it non-resonant needs justification.

### C-10: Analytic peak positions

**Check.** The cross term of (sin w t + sin w(t+tau))^2 is cos(w tau) - cos(2wt + w tau), which gives (w_IR, w_R) and (w_IR, 2 w_IR). The positions agree with the re-simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The frequencies follow from the product of two delayed sinusoids.

### C-11: Appendix B algebra

**Claim (verbatim).** "integrating the general driven oscillator equation from Eq. (B1) with the driving term in Eq. (B6), we obtain the nonlinear Raman signal" (App. B)

**Internal evidence.** Solving Q'' + wR^2 Q = (a A^2/M)[cos(phi) - cos(2 wI t + phi)], phi = wI tau, with Q(0) = Q'(0) = 0 gives free terms -(wI/wR^2)[cos(wR t + phi)/(2wI - wR) + cos(wR t - phi)/(2wI + wR)]. Eq. B7 has twice these, so its Q(0) is not zero. In A_IR the two Gaussians should be added (a cosine pulse transforms to their sum); the paper subtracts them. Other steps (B1, B5, B6, B8) check.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** The solution has the stated frequencies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. B3, B4, B6, B7
- **Would settle it:** Correct the two expressions.
- **Summary:** Two prefactor or sign errors; peak positions are unaffected.

### C-12: A1 at the difference frequency

**Check.** The delta-pulse drive gives cos(wR t + (wR - wIR) tau) and cos(wR t + (wR + wIR) tau); the first is A1 at 0.47 THz. The second (1.83 THz) is outside the plotted range and suppressed by the finite pump bandwidth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. B8, which the reviewer rederived.

### C-13: Lower IR damping enhances peak B

**Check.** Fig. 5 shows B growing relative to A as gamma_IR falls in the IRS row only; the re-simulation gives the same trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in Fig. 5 and reproduced by the reviewer's re-simulation.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-07, C-08
- Registry changes made in this phase: none
