# Group D: transient

### D-01: model captures dynamics in four formulations

**Claim (verbatim).** "Across four PDMS formulations, the model captures both oscillatory and overdamped inertial cavitation dynamics" (Introduction, p. 2)

**Internal evidence.** Fits are shown for one 10:1 and one 17.5:1 event (Figs. 1H, 2F) and one unnamed event (SI Fig. 7). None for 12:1 or 25:1, and no residuals for any of the 12. Integrating SI Eqs. 29-42 with Table 2's 10:1 means and Rc = 515, Req = 668 µm gives a first peak of 715 µm at 35 µs (data about 725 at 33), so the 10:1 case is reproduced. The 17.5:1 case can be reproduced with values inside the Table 2 scatter (D-02).

**Literature.** Bruning et al. fitted a viscoelastic Rayleigh-Plesset model (through its oscillation frequency) to the same kind of 10:1 transient [C-001].

**Alternatives.** A four-parameter fit per event can follow a single damped or overdamped rise without the model being right.

**Standard practice.** P-5, P-15, P-18.

**Strongest reading.** The model reproduces the shown oscillatory 10:1 and overdamped 17.5:1 events; Table 2 lists parameters for all four formulations, but no fit or residual is shown for 12:1 or 25:1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1H, 2F; SI Eqs. 29-42; Table 2
- **Would settle it:** All 12 histories, fitted curves, per-event parameters and code.
- **Summary:** Fits are shown and can be reproduced for 10:1 and 17.5:1; no fit or residual is shown for 12:1 or 25:1.

### D-02: 17.5:1 fit

**Claim (verbatim).** "The coupled bubble-dynamics and finite-deformation viscoelastic model captures the rapid expansion and subsequent relaxation observed in 17.5:1 PDMS" (Results, p. 6; Fig. 2F)

**Internal evidence.** Fig. 2F shows the fitted curve following the data, within about 50 µm in the first 50 µs and about 15 µm low late on. Integrating SI Eqs. 29-45 with Rc = 27 µm, Req = 577 µm and Table 2's mean branches does not reproduce it: the model is about 200 µm ahead at 5 to 10 µs. A quick refit by the reviewer to 12 points read from Fig. 2F, with each value capped near the largest that the Table 2 mean and SD allow among three events (G1 12, G2 35 MPa; µ1 3.2, µ2 10.3 Pa·s), reaches a root-mean-square misfit of about 39 µm; the paper's curve, read the same way, about 27 µm. Without the cap the misfit is about 34 µm.

**Literature.** None needed.

**Alternatives.** The mean of three very different events need not describe any one of them; per-event parameters are not published.

**Standard practice.** P-5, P-18.

**Strongest reading.** The stated model can follow this event. That says nothing about whether its parameters are unique (D-04) or its pressure closure physical (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F; SI Eqs. 29-45; Table 2
- **Summary:** The plotted fit follows the data, and the stated model can do so with values within the tabulated scatter; per-event parameters are not published.

### D-03: pressure closure

**Claim (verbatim).** "we adopt an effective isothermal pressure–volume relation to close the transient cavity-dynamics equations" (SI Sec. 2.5)

**Internal evidence.** pb R³ = const referred to the final radius (Eqs. 40-42) gives pb(0) = p∞(Req/Rc)³: 0.22 MPa for the Fig. 1 event, about 1 GPa for the Fig. 2 event, where water vapour at 80 °C saturates near 47 kPa. The neo-Hookean term is larger still there, about 10 GPa. In a quick refit of the Fig. 2F event with the cavity pressure held at 47 kPa, the fitted viscosities fell by about 45% and the misfit grew, so the closure affects the parameters.

**Literature.** Mancia et al. treat the initial and nucleation conditions as a leading source of model uncertainty in inertial-cavitation rheometry [C-012].

**Alternatives.** A vapour-dominated cavity with little gas would keep the pressure below p∞ at all radii, leaving elasticity to drive the expansion. Keeping enough gas to make the final radius stress-free would still give hundreds of MPa at nucleation, so the choice of reference state matters as much.

**Standard practice.** P-11, P-18. The paper calls the closure phenomenological and says it may introduce uncertainty; it then reports parameters and broadband moduli from it without testing another closure.

**Strongest reading.** A mild approximation when Req/Rc is near 1.3; unphysical for creased, strongly collapsed cavities.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. 40-42; Fig. 2D
- **Would settle it:** Refit with a vapour-plus-gas pressure and report the change in G1, G2, µ1, µ2.
- **Summary:** The closure implies about 1 GPa of gas at nucleation in the compliant example, and changing it changes the fitted viscosities.

### D-04: identification of two fast branches

**Claim (verbatim).** "The viscoelastic parameters for two branches, (G1 , µ1 ) and (G2 , µ2 ), are identified by fitting the transient cavity-radius histories obtained from high-rate EIC experiments" (Results, p. 8; Table 2)

**Internal evidence.** Table 2 relaxation times τ = µ/G: 10:1 11.7 and 9.5 µs; 12:1 6 and 18 µs; 17.5:1 0.30 and 0.34 µs; 25:1 0.37 and 4 µs. Frames are 10 µs apart. A Maxwell branch with τ far below the observation time acts as a dashpot: its stress is µ times the rate, and G barely enters. At ω = 10^5 rad/s and τ = 0.3 µs, ωτ = 0.03. The 10:1 pair has nearly equal τ, so it is close to a single branch. Scatter is of the order of the value (17.5:1 G1 4.43±6.53, G2 16.6±15.7; 25:1 G1 14.9±15.0 MPa). In the reviewer's refits of the Fig. 2F event, G2 = 100 MPa and G2 = 1 kPa (with other values readjusted) fit almost equally well (misfit 34 and 36 µm).

**Literature.** None needed.

**Alternatives.** The large compliant-formulation moduli can be fitting artefacts of the closure (D-03) and of an unconstrained direction in parameter space.

**Standard practice.** P-7, P-8, P-17. No bounds, starting values, profile likelihood or synthetic-data test.

**Strongest reading.** Effective viscosities of a few Pa·s at 10^4 to 10^5 s^-1, and a stiffness near 10^5 rad/s for the stiffer formulations; not two resolved relaxation processes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Table 2; SI Sec. 5; SI Eqs. 40-42
- **Would settle it:** Profile-likelihood or posterior intervals for each event, and a one-branch fit for comparison.
- **Summary:** Sub-microsecond branches cannot be resolved at 10 microsecond sampling, and the 10:1 pair is nearly degenerate.

### D-05: generalized Maxwell against Kelvin-Voigt

**Check.** SI Fig. 7 shows a visibly better match for the two-branch model in one event, with more free parameters; the paper says it does not establish uniqueness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in the one event shown, with the paper's own caveat.

### D-06: damping not from one property

**Check.** Damping in a Rayleigh-Plesset model depends on inertia, elasticity, viscosity and driving together; the cautious statement follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A correct caution about attributing damping to one property.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04
- Registry changes made in this phase: none
