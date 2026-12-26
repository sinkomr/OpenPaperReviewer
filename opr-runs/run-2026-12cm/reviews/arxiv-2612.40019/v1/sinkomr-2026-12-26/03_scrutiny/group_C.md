# Phase 3: Group C

### C-01: Floquet-Schrieffer-Wolff characterization

**Claim (verbatim).** "We fully characterize these novel features beyond the rotating wave approximation with a Floquet-Schrieffer-Wolff transformation" (abstract; Sec. V)

**Internal evidence.** Closed forms are given for shifts, couplings and susceptibility corrections of several lines and four three-level crossings. No figure or table compares them with the Lindblad simulation or with data, apart from effective g-factors computed from them (Fig. 11). Validity limits in drive and detuning are not stated. Reviewer checks: the shift of Eq. (54) reproduces the measured 25 to 30 dBm movement of f2,2 at 15 MHz with one drive parameter (see A-03); at 17.2 MHz, close to A1, the same two-level condition has no solution on the measured branch, so the three-level form is needed there. The (2,0) susceptibility terms follow by differentiating Eq. (44) (C-03).

**Literature.** The Floquet and Schrieffer-Wolff methods are standard [81]-[83]; not opened here, and no verdict rests on them.

**Alternatives.** A perturbative expression can be algebraically right and numerically inaccurate near poles such as B̃0 = ħω, which lie close to the data at 17.2 MHz.

**Standard practice.** P-16: overlay of analytic positions and Rabi frequencies on numerics or data.

**Strongest reading.** Analytic effective Hamiltonians are derived for the main multiphoton lines; their accuracy is not demonstrated in the paper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. III, App. A; Table II
- **Would settle it:** Analytic shifts and Rabi frequencies plotted over Floquet numerics and the measured Bres against power.
- **Summary:** Derived, but not tested against numerics or data in the paper.

### C-02: Vanishing under circular polarization

**Check.** In the rotating-wave picture of Figs. 5-7, processes needing both a co- and a counter-rotating photon vanish for purely circular drive. It follows from the model; it is worded as an expectation and was not measured (see F-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (36)-(39)
- **Summary:** A selection rule of the model, worded as expectation.

### C-03: Drive-modified susceptibilities

**Check.** Differentiating δ2,0 of Eq. (44) with respect to D and B̃0 reproduces the brackets of Eqs. (47) and (49), with their signs and prefactors. The claim is about the effective Hamiltonian and was not tested experimentally.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (44), (47), (49)
- **Summary:** Spot check of the derivatives agrees.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
