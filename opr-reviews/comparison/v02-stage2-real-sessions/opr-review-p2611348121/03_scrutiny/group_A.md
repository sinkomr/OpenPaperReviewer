# Group A: Experimental inputs and simulation framework

### A-01: Simulation of "the exact device"

**Claim (verbatim).** "We simulated the exact device used in recent experimental characterization of a single TLF [15] using self-consistent Schrodinger-Poisson simulations." (p. 2)

**Internal evidence.** The stack (8 nm well, 50 nm spacer, 2 nm cap, 15 nm alumina) and the tuning are listed; no simulated quantity is compared with a measured property of the device other than the six inputs. A natural check is missing: the simulation could be asked to reproduce the measured plunger lever arm (0.053 eV/V) or the sensing-dot charging behaviour.

**Literature.** [15] (C-001, full text) agrees on the 8, 2 and 15 nm layers; the 50 nm spacer is not stated there (the well is "approximately 50 nm beneath the surface", consistent with 2 + 50 nm). Two points differ. [15] gives the tuning as "0 (1) electron in dot 3 (4)", while the paper says 1 electron under P3 and 0 under P4: mirrored, if dot n is the dot under Pn. The 18-electron sensing-dot occupancy is not in [15]. [15]'s Fig. 1a is an SEM of a device "nominally identical", so the gate geometry in the simulation is that of a nominally identical device.

**Alternatives.** The mirrored occupancy may be a labelling difference; the paper does not say, and does not test how much the result depends on which of the two dots is occupied.

**Strongest reading.** A Schrödinger-Poisson model of a nominally identical device with the layer stack of [15]; "exact" overstates this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1a; C-001
- **Would settle it:** state the dot numbering, and compare the simulated plunger lever arm and sensing-dot peak spacing with the measured ones
- **Summary:** stack matches [15]; geometry is of a nominally identical device and the P3/P4 occupancy is mirrored relative to [15]

### A-02: Plunger-gate lever arm 0.053 eV/V

**Claim (verbatim).** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V." (p. 3)

**Check.** The value has no uncertainty and no citation of its own. [15] (C-001) describes the calibration (peak heated to 500 mK, thermally broadened line shape fitted assuming Te = T_MC) but prints no value or uncertainty for α in the text I read; the Zenodo data record cited by [15] was not opened. The value is plausible for a sensing dot (10.6 µeV from 200 µV, which agrees with "a few to about 10 µeV" in [15]). The conversion in the paper, ΔVg,eq = Δµ/(e αP), has an extra factor e if α is in eV/V (Q-15, cosmetic). α enters the simulation matching one-for-one in Δµ, so its uncertainty matters for the position (see D-01).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3; C-001
- **Would settle it:** the calibration data (Zenodo record of [15]) and an uncertainty on α
- **Summary:** the value is plausible but is not traceable to a printed value or uncertainty

### A-03: The five detuning lever arms

**Claim (verbatim).** "The detuning lever arms for P, T2, T1, S and SS2 are measured to be … µeV/mV respectively (95% confidence interval bounds)[15]." (p. 3)

**Check.** Every value and interval equals Table I of the Supplement of [15] (C-001, PDF p. 37) once its [low, high] bounds are converted to offsets from the best fit (P −5.6 [−6.0, −5.0]; T2 1.33 [1.15, 1.60]; T1 0.24 [−0.36, 1.09]; S −0.03 [−0.46, 0.72]; SS 0.005 [−0.047, 0.053]), same units and level. Differences: [15] calls the gate SS, not SS2. Its "95 %" is the χ² threshold of a joint 12-parameter fit, which is model-conditional (β fixed at 3, a fitted heating lever arm per dataset), and the intervals are not independent. S, T1 and SS include zero. The main-text rate fit in [15] fixes S = 1.2 and T1 = −0.8, outside its own Table I intervals. So the numbers are transcribed correctly; their meaning is narrower than "measured" suggests.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** numbers and level match Table I of [15]; the intervals are model-conditional and three include zero

### A-04: Extraction of the lever arm from rates

**Claim (verbatim).** "From this relation, ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset provided the detuning lever arm" (p. 3)

**Check.** [15] (C-001) does not infer ε at each voltage and fit a line. It fits ln(Γ10/Γ01) = −ΔE/k_BT jointly across all datasets, with ΔE = sqrt(ε² + t_c²), ε = λ·(V − V0) over five gates, a fitted model temperature T_TLF (heating law with β fixed, a heating lever arm κ per dataset) and the tunnel coupling t_c = 1.30 [0.00, 2.90] µeV. The qualifier "for small values of detuning" is not in [15]. Sign mapping of ε to a physical site is undefined in [15], and none is given in the paper, which affects the sign of the matched lever arms. The numbers in A-03 are [15]'s own, so the description is looser than the procedure, not wrong in result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** describe the joint fit and state the sign convention linking ε to the simulated site displacement
- **Summary:** the procedure in [15] is a joint model fit with fitted temperature, not a per-voltage ε and a linear fit

### A-05: Monopole moving between two locations

**Claim (verbatim).** "While the change in charge configurations may not physically correspond to a single charge moving, the calculated multipole moment of the changing charge configuration is approximated to that of a monopole moving between two locations, consistent with the treatment adopted in similar prior work [16, 17]." (p. 2)

**Check.** [16] (C-003, full text) models each TLF as a single point charge moving between two sites, so that part of the sentence holds. [17] (C-006, full text) measures projected dipole moments of TLSs in a SiNx film and equates a dipole with a tunnelling charge over a distance, but does not treat a monopole moving between simulated positions. The approximation itself is standard and hedged by the paper's own wording; at 6 to 10 nm depth, displacements of 0.1 to 1 nm are small, so a dipole approximation is reasonable. The citation backs it by [16] alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-003; C-006
- **Would settle it:** cite [16] alone, or a source that models a hopping charge
- **Summary:** [16] uses the same two-site charge model; [17] gives only the dipole-as-tunnelling-charge equivalence

### A-06: Meshing and interpolation keep accuracy

**Claim (verbatim).** "On the simulation side, locally adaptive meshing and interpolation of the smoothly varying simulated observables enabled an efficient search over TLF configurations while maintaining the numerical accuracy required (Appendix C)" (p. 2)

**Check.** Mesh-refinement tests change the sensing-dot chemical potential by 3 % and the excluded potential by 0.1 % at one plane (App. B). No interpolation error, and no value for "the numerical accuracy required", is stated; the required accuracy depends on the quantities that fix the 1 nm width (see D-01, Q-3). Smoothness of the observables is asserted in App. C, but the measured SS2 lever arm is consistent with zero (0.005 ± 0.05 µeV/mV, p. 3) at the P/SS2 edge where the result lies (Fig. 2d), so the simulated SS2 lever arm is near zero there and, if it crosses zero (the hypothesis under D-01, not established), relative errors would be largest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B, App. C; Fig. 2d
- **Would settle it:** a convergence test of the final region with respect to grid spacing and interpolation order
- **Summary:** mesh error is quantified at one plane; interpolation error and the numerical accuracy required are not

### A-07: Dipole range "consistent with what has been measured"

**Claim (verbatim).** "the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]." (p. 2)

**Check.** [18] (C-005, full text) measures the projection p_z of TLSs in resonator capacitors of evaporated polycrystalline and oxidised amorphous alumina: values 0.1 to 3.3 eÅ (0.5 to 16 D), means 0.5 to 1 eÅ. The paper's range 1 to 10 eÅ is covered by [18] only up to about 3.3 eÅ; [17] (C-006) reports at most 1.7 eÅ in SiNx. The paper's result, 3 to 4 eÅ, sits at or above the top of the measured range. The search range is an input, so a wider range does no harm to the search; the claim that all of it is consistent with measurement is what fails.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-005; C-006
- **Would settle it:** a dipole-moment source for ALD alumina in Si-based devices, or restating the range as a search range
- **Summary:** measured TLS dipoles in alumina reach about 3.3 eÅ, not 10 eÅ

## Group A summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03 (D-01, D-03)
- Registry changes made in this phase: none
