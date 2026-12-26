# Group F: Framework and significance

### F-01: a multiscale framework from plasma conditions to device functionality

**Claim (verbatim).** "we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx/Cu/SiOx-based systems." (Abstract, p. 2; Section IV, p. 18)

**Internal evidence.** The framework is a set of links. (1) I–V curves to seven classes (A-04, partly supported). (2) Classes to process variables: regime yields depend on r, P and t (Fig. 5; B-07 supported, B-09 without uncertainty). (3) Classes to an effective defect state, by hand-assigned parameter sets in a model (C-02, C-05; unsupported as an identification). (4) A plasma simulation at one condition that gives radial gradients (D-01, with an admitted ten-fold rate error, D-03) and an MD at one ion energy that is not the plasma-simulated one (D-06) with a composition onset near x ≈ 1.7 (D-09). (5) Joining (3) and (4) by the qualitative coincidence of an onset radius (E-01), and joining the defect state to Cu (C-07, unsupported). No link carries an uncertainty, nothing links composition or defect density to a measurement, and no part of the chain predicts a result that is then tested: for instance, the simulation is not run at the other power, O₂ fraction or deposition time to see whether the yield changes follow. The paper's opening says the problem is that "a predictive link between fabrication conditions and functional behavior remains elusive"; the work gives a descriptive, partly assigned, qualitative link, not a predictive one. What does stand is the empirical part: regime yields depend on position, power and time in a way that can be mapped (Fig. 5).

**Literature.** C-003 (abstract) shows a measured plasma-to-I–V correlation, with TEM, in another oxide; C-001 shares the seven-class description and the assigned parameters.

**Alternatives.** The yield maps may be explained by the radial dependence of other process steps (E-01).

**Standard practice.** P-6, P-12, P-13, P-14, P-33: a framework claim needs a tested prediction or an independent measurement at each interface (plasma, material state, device).

**Strongest reading.** The paper maps regime yields against process variables and sets next to the map a simulated plasma gradient and an MD result that agree qualitatively on where a change begins. It does not establish a quantitative or causal framework.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05, C-07, E-01
- **Basis:** paper: Sections II–IV; C-001; C-003
- **Would settle it:** a prediction from the forward chain for a new condition (for example 170 W, or a different O₂ fraction) tested against measured composition and yields.
- **Summary:** An empirical yield map and qualitative simulations are presented, but no link is quantified, measured at its interface or tested by a prediction.

### F-02: a probabilistic cascade

**Claim (verbatim).** "device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence." (Abstract, p. 2; Section III, p. 16; Section IV, p. 18)

**Internal evidence.** What is shown: at fixed r, P and t, devices fall into several classes (B-02), with class probabilities that vary with those variables (B-06). What is not shown: (i) that the spread is intrinsic and not due to local fabrication or protocol variability (B-03, Minor: adjacent devices differ, so wafer-level settings cannot explain it, but intrinsic randomness is not separated from etch, Cu-island or protocol effects); (ii) the three stages of the "cascade". Defect formation is simulated for the plasma step only at one condition (D-01, D-06) with no measured defects; "defect-state evolution" is the reconstructed ⟨n_VO⟩, which is derived from the yields (C-08); regime emergence is the SOM. The stages are not tested as a sequence, and a statement of "probabilistic" in the sense used (not a function of the process variables) would require showing that no deterministic function of the full recorded set of variables explains the classes; the paper marginalizes over five of its eight variables and omits others. Wafer-level differences at the same P and t (Fig. S2 a against c) are systematic differences between runs, which a mapping with more recorded variables could describe deterministically.

**Literature.** The paper's contribution would be the cascade, which none of the works cited for it is shown to test.

**Alternatives.** A deterministic mapping with more inputs; device-level stochasticity of the switching process itself, which is not the process-to-material cascade.

**Standard practice.** P-6, P-8, P-12, P-14.

**Strongest reading.** At nominally fixed P, t and position, devices are distributed over several regimes, with probabilities that depend on the process variables; whether the spread is intrinsic, and whether it arises through the stated cascade, is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, E-01
- **Basis:** paper: Fig. 5, Fig. S2, pp. 8–9, 20, 23
- **Would settle it:** a variance decomposition with all process variables (including Cu time and layer thicknesses) controlled, and a test of the "cascade" with measured intermediate states.
- **Summary:** The class probabilities depend on the process; the intrinsic randomness and the three-stage cascade are not shown.

### F-03: atomistic origin of the reconstructed landscape

**Claim (verbatim).** "Atomistic simulations reveal a stoichiometry-dependent transition between distinct material-response regimes, providing a physical origin for the reconstructed defect-state landscape." (Section IV, p. 18)

**Internal evidence.** The MD shows an onset of Si–Si bonds near x ≈ 1.7 ± 0.1 (D-09), and the plasma simulation gives x < 1.7 beyond about 25 mm at one condition (D-01). The reconstructed landscape, which rises from about 20–35 mm depending on power (C-09), is a transformation of the yields (C-08). The connection requires (a) x(r) to be right (D-03, a ten-fold Si-flux error), (b) the MD to represent the growing film at the energies of the plasma simulation (D-06; the MD uses a static slab bombarded at 35 eV with no deposition), (c) the MD vacancy density to be the reconstructed coordinate (D-08; the reconstructed value is explicitly not a direct concentration, and the MD V_O is one of three defect types and the least robust, D-12), (d) the two profiles to be matched in position and in magnitude, which the paper does not do. In the MD, V_O and Si–Si bonding depend on composition at least as much as on ion flux (Fig. 8a, b), while the plasma ion flux and energy fall towards the edge: the simulated ion bombardment decreases where the reconstructed defect density increases. So the origin the MD offers is composition, and composition is the least certain input (D-03). An atomistic transition that coincides in a qualitative sense with a feature of the map is consistent with the claim and does not demonstrate an origin.

**Literature.** The paper's [43] (C-017, record only; not opened) is cited for a composition-driven change near x ≈ 1.5 in a-SiOx.

**Alternatives.** Other origins of radial dependence (E-01).

**Standard practice.** P-13, P-14, P-31, P-32, P-33: a physical origin needs the simulated quantity to be compared quantitatively with a measured or independently derived one.

**Strongest reading.** MD of ion-bombarded ReaxFF a-SiOx shows Si–Si bonds and oxygen vacancies increasing below about x = 1.7, and a plasma simulation predicts such compositions at the wafer edge. The link to the reconstructed landscape is qualitative.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, D-08, E-01
- **Basis:** paper: Fig. 7, Fig. 8, Fig. 6b, pp. 12–15, 29–30
- **Would settle it:** x(r) measured on a wafer with a yield map, and MD n_VO at those compositions and energies compared with the reconstructed ⟨n_VO⟩(r) using one definition.
- **Summary:** The MD onset near x ≈ 1.7 and the simulated edge composition line up qualitatively; the composition is unmeasured and the vacancy measures are not the same quantity.

### F-04: a perspective shift and control of variability

**Claim (verbatim).** "These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability" (Abstract, p. 2; Section IV, p. 19)

**Internal evidence.** "Controlling" is not demonstrated: no process was changed to move the yields as predicted (E-08). The framework is partly qualitative (F-01), the defect state is a model parameter (C-05), and the probabilistic character is not isolated (F-02). What the work supports is the practical message that regime yields depend on wafer position, power and time (Fig. 5), which any process engineer can use as a map for placing devices, and that the variation across a wafer is large (the capacitive share falls from 28 % to 6 % between centre and edge at 125 W, 50 s).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-12, P-14.

**Strongest reading.** The paper provides a statistical description of how regime yields depend on three process variables and a hypothesis for the underlying mechanism.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01, F-02
- **Basis:** paper: pp. 18–19, Fig. 5
- **Would settle it:** a process change guided by the framework that shifts the regime yields as predicted.
- **Summary:** A statistical description is supported; a physically grounded framework for controlling variability is not demonstrated.

### F-05: the gap in the literature

**Check.** The statement that a causal multiscale pathway from plasma conditions to device function "remains largely unresolved" cites [12], [23] and [24]. [24] reports a correlation of plasma parameters with I–V characteristics in Nb/Al/Al₂O₃/NbOx/Au devices, with TEM and kinetic Monte Carlo (C-003, abstract), which is a partial link in another oxide; "largely unresolved" for SiOx/Cu is fair and hedged. The abstract of [24] was read; [12] and [23] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Prior work links parts of the chain in other systems; "largely unresolved" for this system is a fair reading.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: none
