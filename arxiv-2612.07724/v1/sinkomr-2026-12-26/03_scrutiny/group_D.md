# Phase 3: Group D, Mechanism

### D-01: Instabilities cause saturation

**Claim (verbatim).** "fast quenches, where dynamical instabilities dominate, leading to saturation of the domain density" (Abstract; p.5)

**Check.** In a zero-temperature GP model, the Z=0 state after a fast ramp can only order through the linear instability of A-05, so the interpretation is the natural one. Fig. 3(c) shows it in simulation and the k* feature appears in experiment. Saturation when the ramp ends before the freeze-out time is established theory [C-004, C-002]. Not excluded for the experiment: that threshold or resolution sets the plateau level (B-04); this affects the level more than the existence of a plateau.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 3, 4; C-004
- **Summary:** Consistent with theory and simulation; plateau level not independently tested.

### D-02: Initial length 1/k* then coarsening

**Claim (verbatim).** "The domains initially form with a characteristic length scale given by 1/k∗, and then undergo a coarsening process." (p.3)

**Check.** Small structures grow first in Fig. 3(c), but no length is extracted as a function of time and compared with 1/k* (0.76 µm, or a half wavelength of 2.4 µm, at Ω=0 with Ωc/2π=750 Hz, a derivation of this review). Coarsening is indicated by the final spacings (about 4 µm simulated, 8 µm measured) being larger than that. De et al. observed coarsening after a related quench [C-005].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), p.3; C-005
- **Would settle it:** Time series of the dominant wavelength.
- **Summary:** Coarsening is plausible; the initial length is not measured.

### D-03: Coarsening mechanism

**Claim (verbatim).** "Simulations show that the main mechanism consists of two domains of the same sign merging into a larger one." (p.3)

**Check.** No simulation figure, count of merger events or other analysis is given for the mechanism. In one dimension domains of the same sign join when the domain between them vanishes, so the statement is plausible but not shown. [P-6]

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3
- **Would settle it:** A space-time plot with events identified and counted.
- **Summary:** Asserted without shown evidence.

### D-04: Energy balance verified

**Claim (verbatim).** "one deduces that Nf = Eexc/σ. Such a condition has been indeed verified in the numerical analysis." (p.4)

**Check.** Neither Eexc, σ, nor a comparison is shown. Estimate by this review: with Z = sin θ the Ω=0 wall energy is σ = nℏ sqrt(|κ|n/2m), and the excess energy of the uniform Z=0 state is |κ|n²/4 per length, so Eexc/(σL) = 1/(4ξs) = 0.46 µm⁻¹ with ξs = sqrt(ℏ/2mΩc) = 0.54 µm. The simulated plateau of 0.25 µm⁻¹ would hold only about 54 % of that energy. The estimate assumes uniform 1D density and the variational wall, and the simulation density is not stated. Also, in a conservative GP simulation energy released by coarsening goes into other excitations, so walls need not carry all of Eexc. [P-6]

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4, no data shown
- **Would settle it:** Eexc, σ and N_f from the simulation, with the energy left in other modes.
- **Summary:** The verification is not shown, and a simple estimate does not reproduce the balance.

### D-05: Final number set by energy balance

**Claim (verbatim).** "with a final number of domains mainly determined by energy balance constraints" (p.5, conclusion)

**Check.** Rests on D-04. The argument gives an upper bound on wall number, since walls cannot carry more than the excess energy; that the bound is reached is not shown. [P-6]

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: pp.4-5
- **Would settle it:** Same as D-04, across several ramp times and couplings.
- **Summary:** The conclusion depends on an unshown check.

### D-06: Crossover timescale

**Check.** 2π/Ωc = 1.33 ms; the experimental drop lies between about 1.3 and 2.4 ms and the simulated one between 0.8 and 2 ms. An order-of-magnitude agreement. Kou and Li treat the transverse Ising chain, a different model, with saturation set by the ramp endpoint [C-002]; Zeng et al. give the general criterion [C-004]. The endpoint was not varied, so the scaling with it is untested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002; C-004
- **Summary:** Crossover time is of the predicted order.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
