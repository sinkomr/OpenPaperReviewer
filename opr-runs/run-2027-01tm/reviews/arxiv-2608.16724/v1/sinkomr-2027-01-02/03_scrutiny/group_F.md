# Phase 3: Group F: Mean-field model

### F-01: Anisotropy cancels by symmetry

**Claim (verbatim).** "Attempts were made to add other terms such as single-ion anisotropy, but the parent symmetry of the crystal structure would cancel out effects of such anisotropy." (IV, p. 6)

**Internal evidence.** No derivation. Eu is on 4c (mirror site m) in Pnma. A mirror normal to b permits K_bb and an ac-plane tensor with K_ac ≠ 0, whose principal axes are related by symmetry between sites and need not cancel for a non-collinear or antiferromagnetic arrangement (symmetry argument, not a calculation of its size). Eu2+ is L = 0, so the term may be weak, which is a different reason from symmetry.

**Literature.** Wilde's minimal model for this compound includes single-ion anisotropy [C-001].

**Alternatives.** The term may be negligible in magnitude.

**Standard practice.** Show the symmetry analysis (P-13).

**Strongest reading.** Anisotropy was not included in the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: IV p. 6; C-001
- **Would settle it:** Write the allowed anisotropy tensor for the Eu 4c site and show that it cancels, or include it in the fit.
- **Summary:** Eu sits on a mirror site where anisotropy is symmetry-allowed; no cancellation is shown.

### F-02: Staggered fields give canted state

**Claim (verbatim).** "The staggered-field terms in the Hamiltonian are essential for reproducing the experimentally determined canted ground state." (IV, p. 8)

**Internal evidence.** Derivation: exchange is isotropic (SO(3) invariant) and, with σ_i = τ_i as Eq. (3) defines them, the field terms are −Σ σ_i h·Ŝ_i with one vector h = h_a a + h_b b. The energy is then unchanged by rotating all spins about h (zero applied field). The components perpendicular to h, which include the c component, can be rotated into the ab plane at no cost. Direct minimization with assumed S = 7/2, g = 2 and two neighbours per bond type confirms equal energies (−7.541898 meV per four spins) under rotation by 0-180 degrees. The experimental-like state in that family has an ac angle of 32 degrees and bc angle of 22 degrees (model) against 38 and 16 (2 K). I tried all sign patterns of σ and τ and none reproduced both angles. The nearest alternative, which the words 'between and across the Mn layers' might intend (σ alternating layer by layer, τ = + + − −), lifts the degeneracy and gives an ac angle of 34 degrees, but a bc angle below 1 degree.

**Literature.** No outside source needed.

**Alternatives.** The authors' code may use different σ, τ or an unstated term.

**Standard practice.** State the ground-state manifold (P-13).

**Strongest reading.** The model admits a state close to the refined structure (within about 6 degrees) with suitable parameters; it does not select it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Eq. (3), Table I
- **Would settle it:** State the degeneracy, or add the term that fixes the canting plane; list the solver and starting configuration.
- **Summary:** The fields are needed, but as written they leave the canting plane free: the refined structure is one of a continuum of equal-energy states.

### F-03: Parameters and exchange estimate

**Claim (verbatim).** "We present a mean-field model which describes key features of the magnetic behavior and allows us to estimate the dominant Eu–Eu and Eu–Mn exchange interactions" (Abstract, p. 1)

**Internal evidence.** Check: with my assumption of two neighbours per Eu and S = 7/2, the saturation field is 2·2·|J1|·S/(gµB) ≈ 18 T, matching the data, and Figs. 11 a and b are reproduced. A different neighbour count rescales J1. In this model the canting θ away from the net field direction h = (h_a, h_b) obeys cos θ = |h|/(2 J2 z2 S²): J2 = 0.0015, 0.002, 0.0025 meV (the rounding range of the quoted value) give ac angles of about 0, 32 and 48 degrees. J2 is quoted to one figure. The estimate is therefore of J1 to order of magnitude and of h/J2 ratios.

**Literature.** No outside source needed.

**Alternatives.** Anisotropy (F-01) could replace part of h.

**Standard practice.** Parameter uncertainties (P-2).

**Strongest reading.** The dominant AFM exchange is of order 0.15 meV; the Eu–Mn terms are effective fields whose values depend on the model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, IV p. 7
- **Would settle it:** State S, g, neighbour counts and the fit procedure, and give uncertainties and a sensitivity table for Table I.
- **Summary:** J1 follows from the saturation field given unstated neighbour counts; J2, h_a, h_b have no uncertainty and the angles are very sensitive to J2.

### F-04: J1 dominates

**Check.** Dominant in energy; J2 is nevertheless what sets the canting angle (F-03). 

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The saturation field sets an AFM scale far larger than J2, h_a and h_b in this model.

### F-05: Interactions and topology

**Claim (verbatim).** "exchange interactions responsible for the coupling between magnetism and electronic topology." (Abstract, p. 1)

**Internal evidence.** Only zero-field resistivity is measured. Treated as a framing clause, not a headline result: the estimate of the interactions (F-03) is assessed separately.

**Literature.** No outside source needed.

**Alternatives.** The coupling may involve other interactions.

**Standard practice.** Evidence in proportion (P-6).

**Strongest reading.** These interactions act on magnetic order, which other work links to transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: abstract; whole text
- **Would settle it:** Transport or spectroscopy linking the fitted interactions to band topology, or drop the clause.
- **Summary:** The paper contains no measurement or calculation of electronic topology.

### F-06: H∥c spin flop in model

**Claim (verbatim).** "The model successfully captures the spin-flop transition for H ∥ c at µ0 H = 0.5 T with a cusp in the magnetization curve." (IV, p. 8)

**Internal evidence.** Not marked headline: neither the title nor the abstract depends on this sentence of the conclusions. Follows from F-02: at zero field the canting plane is free, so an infinitesimal H ∥ c turns it to the orientation of highest susceptibility, with no critical field. Minimization at T = 0 gives M/H = 0.388 µB/T at 0.05, 0.3 and 1.0 T and no maximum. A finite-field cusp is what one would get if the solver followed the higher-energy branch that keeps a c component at zero field. The same code reproduces the paper's H ∥ a maximum near 2 T and its sharp drop near 17.6 T. Zero-field dM/dH relative to the plateau, read from Fig. 11 at 300 dpi, is 0.30 (a), 0.95 (b), 0.74 (c); the calculation gives 0.32 and 0.96 for a and b. For c the global minimum gives 1.00, while the branch with its c component held along the field gives 0.73 (cos² θ), matching the figure; that branch lies higher in energy at every H > 0 tested below its collapse. So Fig. 11's H ∥ c curve is what a solver started on that branch would give.

**Literature.** No outside source needed.

**Alternatives.** The authors' implementation may contain a term not in Eq. (2); then the published Hamiltonian is incomplete. Another assignment of τ (+ + − −) does give an H ∥ c flop, but near 0.05 T, without b canting, and with a low-field H ∥ a slope unlike Fig. 11.

**Standard practice.** P-13.

**Strongest reading.** The figure shows a cusp; the stated Hamiltonian's ground state does not produce it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Eq. (3), Table I, Fig. 11
- **Would settle it:** Release the code and starting state; check whether the H ∥ c branch is the global minimum by restarting from random configurations at each field.
- **Summary:** The global minimum of the stated Hamiltonian has no transition for H ∥ c: dM/dH is constant from zero field.

### F-07: H∥a in model

**Claim (verbatim).** "For H ∥ a, the experimental magnetization shows a linear increase up to the spin-flop transition at 1.5 T, Fig 7(a), and the model gives a similar albeit smoother curve." (IV, p. 8)

**Internal evidence.** Fig. 2b χ_a(2 K) = 0.21 emu/(mol Oe) ≈ 0.38 µB/T; model slope at zero field 0.12 µB/T. The measured order χ_c < χ_a is reversed in the model.

**Literature.** No outside source needed.

**Alternatives.** None that changes the reading.

**Standard practice.** Adequate for the claim.

**Strongest reading.** Both show an S-shaped rise near 1-2 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 7
- **Would settle it:** Overlay model and data on one axis.
- **Summary:** Qualitatively similar, but the model's low-field slope along a is about a third of the measured one.

### F-08: H∥b discrepancy

**Check.** Stated limitation. 

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7 shows the discrepancy as described.

### F-09: Hc2 from pair alignment

**Claim (verbatim).** "It is likely, therefore, that the Hc2 for H ∥ c corresponds to a similar spin alignment just before saturation." (IV, p. 8)

**Internal evidence.** In Fig. 11 the H ∥ a dM/dH drops to zero at the step, so no further magnetization is gained above it. Minimization gives M = 6.84 of 7 µB at 17.6 T. The data have two separate features (Hc2 16.4 T, Hsat 18.5 T at 0.5 K). The Fig. 11 caption places the step at 15.5 T; the curve and my calculation place it near 17.5 T. The paper's own model shows no Hc2 for H ∥ c and the conclusion lists the origin as open.

**Literature.** No outside source needed.

**Alternatives.** Other terms (anisotropy, biquadratic exchange) could produce an intermediate phase.

**Standard practice.** Compare like field directions.

**Strongest reading.** The origin of Hc2 is unknown, as the conclusion itself says (V p. 9: the model does not account for it; open question 2).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11, Fig. 9b
- **Would settle it:** High-field H ∥ a magnetization, and a model that gives Hc2 for H ∥ c.
- **Summary:** The simulated H ∥ a step is saturation itself, for another field direction with no high-field data; the measured Hc2 lies below saturation.

### F-10: DM interaction allowed

**Check.** Hedged as a possible origin; only the symmetry statement is judged. 

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both ions are on y = 1/4 sites, and Pnma inversion centres lie at y = 0 or 1/2, so no Eu–Mn bond midpoint is an inversion centre.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-06
- Registry changes made in this phase: none
