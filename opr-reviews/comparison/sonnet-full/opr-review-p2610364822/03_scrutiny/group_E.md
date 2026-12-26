# Phase 3: Scrutiny, Group E: Interpretation and headline claims

Claims with two-digit ids (C-05) are claims; three-digit ids (C-003) are citations in `citations.json`. Checklist items P-n are in `01_checklist_and_references.md`.

### E-01: Oscillations are quantum interference between coupled grains

**Claim (verbatim).** "small oscillations of period ΔH≈24 Oe, attributed to quantum interference between coupled grains" (Abstract; Sec. III; Final remarks)

**Internal evidence.** The interpretation depends on the oscillations being observed (C-06), which is not shown. Two incompatible readings are used. Eq. 45 has sin γ_s/γ_s with γ_s ∝ R/λ_c (sample size over a Josephson penetration depth), so its oscillations come from the sample dimension; Eqs. 57-62 read the same period as one flux quantum through a grain-scale area. The first, with ζ ≈ 0.065 read as the constant in sin(ζH), gives a period of 97 Oe for H in oersted (D-06); the second is a single-area argument for a three-dimensional network of randomly oriented junctions in which loops of many areas should average out the pattern. The exponent was changed from 1/2 to 2 to make oscillations more visible.

**Literature.** The model [23] (C-003, C-005) predicts a central peak with a decay set by the coherent penetration depth, and the experiment in a 3D assembly reproduced the peak; the abstracts do not describe periodic oscillations. Rosenblatt 1974 (C-006, abstract) says that Josephson-coupled granular systems "possess peculiar quantum interference properties", so interference is expected in principle; what is missing here is its demonstration. The paper cites no source in which grain-scale periodic oscillations are seen in a random 3D network.

**Alternatives.** Measurement noise at the criterion; flux jumps and thermal instabilities in a 0.1-0.2 A strip; sweep-step aliasing; magnet hysteresis; Ic suppression by self-field; geometric resonances of vortex entry in the strip.

**Standard practice.** A periodic signal needs a period, amplitude, repeatability across sweeps and samples, a change of period with orientation or sample size, and a power spectrum (P-47, P-51). (checklist: P-8, P-12, P-13, P-47, P-51)

**Strongest reading.** The paper offers an interpretation of a feature that is not shown, through two inconsistent models.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: p. 32 and Eq. 45 vs Eqs. 57-62; paper: D-06 recomputation; C-003
- **Would settle it:** The Ic(H) data on at least two samples with varied orientation, with the period and its dependence on sample size or grain size.

### E-02: The fit follows the data

**Claim (verbatim).** "The adjustment performed through equation 55 satisfactorily follows the behavior of our experimental measures." (Sec. III (after Eq. 54))

**Internal evidence.** The comparison is in the missing figure. The text refers to Eq. 55 (exponent 2), Eq. 54 (exponent 1/2) and Eq. 45 (an expression with "= 0.82" inserted) as the fit. Eq. 55 is not Eq. 45 with a different exponent in a theory sense; it is a change to a formula that is derived for a particular exponent. No fit quality, residuals or parameter values are shown.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Data, fit, residuals and fit parameters with uncertainties (P-42, P-43). (checklist: P-41, P-42, P-43, P-10)

**Strongest reading.** No judgement is possible.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: p. 32, figure "Ref. [XX]" absent
- **Would settle it:** The figure with data, both curves, residuals and the parameters.

### E-03: Flux gradients destroy phase coherence at high field

**Claim (verbatim).** "At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase θ of the order parameter ψ = |ψ|eiθ, suppressing the oscillations." (Abstract; Sec. III; Conclusion)

**Internal evidence.** No measurement of the phase is made. The statement that the oscillations "tend to disappear completely" at Hc2J is in the missing figure. In the Rosenblatt picture the coherent state is lost when the field penetrates the sample (the Josephson penetration depth), a description of the average current, which is not evidence about the randomisation of individual phases. At fields above Hc1 = 400 Oe the Nb grains also admit vortices (B-05), which changes the junction critical currents by a different route.

**Literature.** [23] (C-003, abstract) treats the coherent penetration depth and phase ordering; Rosenblatt 1974 (C-006) treats phase fluctuations and a transition to a coherent state; neither is a test of this statement for the paper's samples.

**Alternatives.** Ic falls below the 0.1 µV criterion limit; vortex entry into the grains; heating; a different regime of Ic(H) governed by Nb vortex pinning.

**Standard practice.** Ic(H) beyond 200 Oe with a reduced criterion, and a temperature dependence of the field scale (P-8). (checklist: P-8, P-13, P-51)

**Strongest reading.** Oscillations are said to vanish near 200 Oe; the mechanism proposed is not tested.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Sec. III, no data at higher fields beyond the absent figure; C-003; C-006
- **Would settle it:** Ic(H) out to several kOe, the oscillation amplitude against T, and a comparison with a sample lacking weak links.

### E-04: Effective-medium description supports a 3D Josephson array

**Claim (verbatim).** "Magnetic and transport results are correlated and described by an effective-medium theory for superconducting grains in a normal matrix under magnetic field and current, supporting a three-dimensional Josephson junction array in a Cu matrix." (Abstract; Sec. III; Final remarks)

**Internal evidence.** The magnetization data (Figs. 1-13) support a two-step, field-dependent shielding of a granular sample (B-01, B-04). The quantitative model is not tested: the fit is not shown (E-02), its parameters are inconsistent (D-06), and the correlation of inductive and transport measurements is the Hc2J field coinciding with the end of oscillations, which are not shown. [44] (Lawrence-Doniach, a layered-superconductor paper) is cited for the array Hamiltonian of Eq. 27, which is the standard XY form. The uniform 3D array geometry rests on microstructure data that are absent and inconsistent (A-06, A-07).

**Literature.** [23] (C-003) provides the model for powder compacts in epoxy; the Cu matrix here is a normal metal and the grains are micrometric, so the junction type and the coupling mechanism (SNS proximity versus point contacts) are different from the system for which the model was built.

**Alternatives.** A granular system with a distribution of couplings and a percolative current path, with no requirement that it be a regular array.

**Standard practice.** A model that predicts a measured quantity beyond the fit parameters, tested on more than one sample (P-13, P-14). (checklist: P-13, P-8, P-12, P-14)

**Strongest reading.** The samples behave as granular superconductors with weak intergranular coupling, as the two-step shielding indicates. A quantitative effective-medium description and a regular 3D array are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06, E-01, E-02
- **Basis:** paper: Figs. 1-6; paper: D-06 and E-02 findings; C-003
- **Would settle it:** The Ic(H) data with the fit and parameters, and the microstructure data.

### E-05: Investigation of quantum fluctuation properties

**Claim (verbatim).** "We investigate the superconducting behavior, phase coherence and quantum fluctuation properties of three-dimensional arrays of nanometric Nb Josephson junctions" (Title; Abstract; Conclusion)

**Internal evidence.** No measurement or analysis is directed at quantum fluctuations. A study of quantum phase fluctuations in a junction array would report a charging energy E_C against E_J, a low-temperature saturation or reentrance of the resistance, a field- or disorder-tuned superconductor-insulator transition, or a quantum critical scaling. None appears; the only energy estimate (Eqs. 31-37) is thermal (D-05). The paper also notes that grains are far larger than λ and that charging effects are not relevant (Sec. III), which argues against a quantum regime.

**Literature.** Rosenblatt 1974 (C-006, abstract) treats phase fluctuations in granular Josephson systems through a transition from a paracoherent to a coherent state at a temperature T0 below Tc; nothing in the abstract concerns quantum fluctuations.

**Alternatives.** Not applicable: the claim concerns what was investigated.

**Standard practice.** A measurement of a quantity sensitive to quantum fluctuations (P-14). (checklist: P-14, P-12, P-13)

**Strongest reading.** Phase coherence and its temperature and field dependence are investigated; quantum fluctuation properties are not.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III (grains much larger than λ; no charging energy); paper: Eqs. 31-37 (thermal estimate only)
- **Would settle it:** A measurement or analysis involving E_C or a low-temperature resistance saturation, or removal of the term from the title.

### E-06: Oscillations are unprecedented

**Check.** No literature search or comparison is given. The cited group of [23] studied critical current versus field in 3D assemblies of Josephson-coupled grains (C-003, C-004, C-005, abstracts); the 1974 abstract (C-006) says such systems "possess peculiar quantum interference properties". Whether oscillations of the type claimed were reported in those or other systems was not settled from abstracts. The claim also needs the oscillations to be established (C-06).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: no literature comparison in Sec. II.III or III; C-004; C-005; C-006
- **Would settle it:** A literature comparison with Rosenblatt's 3D granular and Pannetier network data.

### E-07: Explained without any change or adjustment

**Check.** The paper itself changes the exponent from 1/2 to 2 so that the oscillations of current appear in greater amplitude, chooses H_1 = 15 Oe from a loop at 4 K, sets R to half the strip width and fixes the ratio R/λ at 1.5 by assumption. These are adjustments.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III text before and after Eq. 55; paper: Eqs. 46-52
- **Would settle it:** Report which parameters are fitted and which are fixed.

### E-08: Reentrant effect typical of 2D Josephson networks

**Check.** No reference is given and no reentrant behaviour (chi' or Tc re-entering at low field) is shown in the data. The abstract of [21] (C-002) reports commensurability structure in Tc(H) of wire networks and a broader chi(T) transition than the resistive one; it does not mention reentrance.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, no citation; C-002
- **Would settle it:** A citation with the observation in a Josephson network, and chi' data showing the effect in these samples.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
