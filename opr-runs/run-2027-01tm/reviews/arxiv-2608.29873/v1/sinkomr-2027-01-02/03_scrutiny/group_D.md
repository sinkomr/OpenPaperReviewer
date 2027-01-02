# Group D: Field response, pairing calculation and topology

### D-01: topology as key control parameter

**Claim (verbatim).** "These results identify Fermi-surface topology as a key control parameter for chiral superconductivity in rhombohedral graphene." (Abstract)

**Internal evidence.** One device; one representative point per dome (Fig. 3e,f). The two points differ in topology and also in n (0.65 against 0.87e12), D (0.935 against 1.05 V/nm), normal-state resistance and, by the paper's own maps, distance from CQM′. Tc is nearly the same on both sides, so topology does not visibly control pairing strength; only the field response differs. No measurement varies topology with the other quantities held.

**Literature.** Calculations find that the annular side can change Tc and topology [C-002]; none cited shows the field contrast experimentally as a topology effect.

**Alternatives.** Different Fermi velocity and coherence length at the two points; a competing phase (CQM′, crystal) changing with B; the dome moving in (n, D).

**Strongest reading.** In one device, the dome assigned to the annular side loses superconductivity at a field about 2.5–3 times lower than the dome on the circular side, at similar Tc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; ED Fig. 9
- **Would settle it:** Bc/Tc mapped continuously across both domes, in more than one device, against independently measured Fermi-surface and mass data.
- **Summary:** A field contrast is shown; topology as its control is not isolated.

### D-02: orbital-moment mechanism for the contrast

**Claim (verbatim).** "CSC2, by contrast, develops from the AQM phase: the annular Fermi contour lies at momenta where the orbital magnetic moment is large and strongly momentum dependent, so B⊥ efficiently reshapes the underlying dispersion and depairs the condensate" (p.6)

**Internal evidence.** The calculation's orbital-Zeeman critical fields are 1.2 T (annular) and 8.0 T (circular) (ED Fig. 9c,f), both above the measured 0.48 and 1.27 T. At the measured fields the calculated annular Tc is still about 0.8 K of 1.03 K, and the calculated circular Tc at 1.27 T is above its zero-field value. So the mechanism as computed would not end superconductivity where the experiment does. The paper says the numbers should not be compared quantitatively because vortex effects are omitted.

**Alternatives.** Ordinary orbital (vortex) depairing, Bc2 = Φ0/(2πξ²). The measured fields correspond to ξ ≈ 16 nm (1.27 T) and 26 nm (0.48 T), about 1.3 and 2.4 times the interparticle spacing n^(-1/2) (12.4 and 10.7 nm). Since ξ ∝ vF/Δ and Tc is the same, a factor √2.65 ≈ 1.6 in Fermi velocity between the two points would give the whole contrast. The paper's own masses vary by more than that across this region, and an annulus has two velocities. Nothing in the paper excludes this (P-15).

**Authors' best reply.** p.6 says vortex and gradient effects are omitted and claims only the qualitative difference, with momentum-space geometry as "a natural origin". That supports a candidate mechanism in the model (D-03), not the stated cause of the measured contrast, which later conclusions rely on.

**Strongest reading.** The calculation shows that orbital-Zeeman effects are stronger for the annular state; it does not show they set the measured fields.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 9c,f; Fig. 3f; p.6
- **Would settle it:** coherence lengths from Bc(T) near Tc at both points, and a calculation including vortex depairing with measured-density inputs.
- **Summary:** Computed Zeeman fields exceed measured ones and vortex depairing is not excluded.

### D-03: what the pairing calculation finds

**Claim (verbatim).** "Our calculation finds comparable chiral pairing tendencies on the two parent Fermi surfaces while producing a much lower orbital-Zeeman pair-breaking scale and an additional finite-momentum pairing tendency for the annular state." (Abstract)

**Internal evidence.** ED Fig. 9 shows winding −1 for both, Tc 1.5 and about 1.0 K, Bc 8.0 and 1.2 T. But the points are n = 0.35e12, Δ = 115 meV and n = 1.20e12, Δ = 170 meV, not the measured domes (0.65 and 0.87e12), so they are not shown to be "the two parent Fermi surfaces". At n = 0.35e12, kF ≈ 0.21 nm⁻¹ lies well inside the region where Fig. 2i has m_SR near zero; at 0.65e12, kF ≈ 0.29 nm⁻¹ is at its edge. One εr and one gate distance; no convergence test (P-16). The text gives the annular Tc as about 0.9 K, ED Fig. 9c shows 1.03 K. The finite-Q gain is small: Tc(Q=0) ≈ 0.98 K against 1.02 K at the maxima (read from the colours of ED Fig. 9a, ±0.02 K). The circular Tc(B) is non-monotonic, rising to 1.75 K at 1.5 T, which is not discussed.

**Authors' best reply.** The ED Fig. 9 caption calls the points representative of the two topologies. The result does hold for those, but 0.35e12 lies below the CSC1 density range and 1.20e12 above that of CSC2 (Fig. 2a), so it is not shown for the parent surfaces of the domes.

**Literature.** Overscreened-Coulomb p-wave pairing in these bands is found elsewhere [C-002], [C-003].

**Strongest reading.** At the two chosen model points, both give winding −1 with Tc of order 1 K, and the annular one has a lower Zeeman field scale and a marginal preference for finite Q.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 9; p.6
- **Would settle it:** the same calculation at the measured (n, D), with εr and gate-distance sweeps and a mesh convergence test.
- **Summary:** Holds for two model points that are not the measured domes.

### D-04: three finite-momentum maxima

**Check.** ED Fig. 9a marks three C3-related maxima at 0.08 nm⁻¹. The gain over Q = 0 is about 4 % (see D-03) and no convergence test is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True of the plotted numbers, by a small margin.

### D-05: topologically distinct superconductors

**Claim (verbatim).** "This implies that CSC1 and CSC2 would be topologically distinct superconductors despite sharing the same order-parameter symmetry" (p.8)

**Internal evidence.** No Chern number is computed (P-17). The argument assumes a full gap with the same winding on the inner and outer contours. The computed gap phase (ED Fig. 9b) has vortices close to and around the inner contour, so its winding there cannot be taken from the outer one and cannot be read reliably from the figure. The state is also computed at finite Q. The sentence before says an even Chern number means "no protected zero-energy modes"; this is right for Majorana zero modes in vortices and for C = 0, though chiral edge modes would remain for a nonzero even C.

**Literature.** For an annulus with one winding on both contours, C = 0 [C-003]; Geier et al. find the annular state trivial [C-002].

**Strongest reading.** If both contours are fully gapped with equal winding, the annular state has C = 0 and the circular one C odd.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 9b; p.7-8; C-003
- **Would settle it:** BdG Chern numbers and minimum gaps computed for both solved order parameters.
- **Summary:** Conditional theory result, not established for the computed or measured states.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
