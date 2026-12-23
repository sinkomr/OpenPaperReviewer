# Phase 3: Group G — Mechanism

### G-01: Spin Hall oscillations evolving with temperature

**Claim (verbatim).** "in non-collinear IrMn3, both the non-magnetic spin Hall effect (NMSHE) and the magnetic spin Hall effect (MSHE) exhibit oscillations as the triangularly ordered magnetic moments of IrMn3 evolve with temperature." (Abstract, p. 1)

**Internal evidence.** A ripple is seen at 300 K and not at 10 K with the same 0.1 mA (D-04); the 75 K sweeps used 0.05 mA. Presence at one temperature and absence at another does not show how either spin Hall effect evolves. The spin Hall effects themselves are never measured; only two-terminal or four-terminal resistance is. No data follow the IrMn3 moments with temperature.

**Literature.** The magnetic spin Hall effect is established in Mn3Sn, where it reverses with the magnetic order [C-005]; that work does not report oscillations.

**Alternatives.** As for F-05.

**Standard practice.** A temperature-evolution statement needs a temperature series (P-8).

**Strongest reading.** At 300 K the resistance of both stacks shows structure against field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, 6
- **Would settle it:** Ripple amplitude against temperature at fixed current on one device, with a measurement of the spin Hall response.
- **Summary:** No temperature series of oscillations exists and no spin Hall quantity is measured oscillating.

### G-02: Influence of the adjacent layer

**Claim (verbatim).** "These oscillations are strongly influenced by the magnetic properties at the interface between IrMn3 and the adjacent material." (Abstract, p. 1)

**Internal evidence.** Fig. 6 shows a regular ripple of about 0.15 Ω in one Py device and an irregular one of about 0.01 Ω in one Pt device. No magnetometry of the Pt interface is shown.

**Literature.** None.

**Alternatives.** The two devices differ in conductivity, AMR, resistance, noise and possibly run conditions. The difference cannot be assigned to interface magnetism.

**Standard practice.** Replicate devices and a control without IrMn3 (P-5, P-12).

**Strongest reading.** The R(H) structure at 300 K differs between the one Py stack and the one Pt stack shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. 2
- **Would settle it:** Several devices of each stack, IrMn3-free controls, and interface magnetometry of the Pt stack.
- **Summary:** The ripple differs between Py and Pt stacks; interface magnetism as the cause is not shown.

### G-03: MSHE for Py, NMSHE for Pt

**Claim (verbatim).** "When permalloy is used as the adjacent layer, the oscillating magnetoresistance is primarily driven by the magnetic spin Hall effect (MSHE), whereas in the case of platinum, the non-magnetic spin Hall effect (NMSHE) dominates." (Conclusion, p. 15)

**Internal evidence.** The assignment follows from which layer was deposited. No term is measured that is odd in the magnetic order, no layer thickness is varied and no spacer is used.

**Literature.** The MSHE is identified by its sign reversal with the magnetic order [C-005].

**Alternatives.** Either stack contains IrMn3, which has both kinds of response in principle [C-001, C-005]; the ripple may involve neither.

**Standard practice.** Separating contributions requires a symmetry operation or a control that removes one (P-18).

**Strongest reading.** The stacks differ in adjacent layer and in their 300 K R(H) structure.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6, pp. 12–14; C-005
- **Would settle it:** Reverse the IrMn3 magnetic order and the current and test which part of the signal changes sign; compare with Cu spacers and layer-thickness series.
- **Summary:** No measurement separates the two effects or shows that either causes the ripple.

### G-04: Sustained magnetization oscillations

**Claim (verbatim).** "Depending on the nature of the adjacent material, spin torques act at the interface either unidirectionally or bidirectionally, leading to sustained oscillations of the interfacial magnetization." (Conclusion, p. 15)

**Internal evidence.** Fig. 5 is a drawing. Fig. 6 is resistance against field. No current density, torque magnitude, damping, frequency or threshold appears. At up to 70 kOe the applied field exceeds the few-hundred-Oe loop fields by more than 100 times, yet the Py ripple keeps its size from 5 to 66 kOe.

**Literature.** In micromagnetic simulations, auto-oscillation thresholds rise with applied field [C-030]; electrical evidence in comparable work is a spectral line [C-032] or a current-driven fluctuation with size dependence and a critical current density below 2×10⁷ A/cm² [C-031].

**Alternatives.** As for F-05.

**Standard practice.** Dynamics are demonstrated, not inferred from a static sweep (P-17).

**Strongest reading.** The mechanism is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6; C-030; C-031; C-032
- **Would settle it:** Microwave spectroscopy or time-resolved detection with current dependence, plus a torque estimate with device dimensions.
- **Summary:** No dynamics are measured and no torque or threshold estimate is given.

### G-05: Origin in uncompensated surface spins

**Claim (verbatim).** "The oscillations detected here through anisotropic magnetoresistance (AMR) measurements in IrMn3/adjacent-material heterostructures originate from uncompensated Mn spins at the surface of the IrMn3 layer." (Results, p. 12)

**Internal evidence.** No sample without IrMn3 or with a decoupled interface was measured, and the ripple is not correlated with exchange bias. It is shown only at 300 K, where the loop shift is a few Oe or less.

**Literature.** Uncompensated Mn moments at Mn–Ir/ferromagnet interfaces are established by XMCD [C-033]; that does not connect them to this ripple.

**Alternatives.** A ripple independent of the sample would look the same.

**Standard practice.** Origin claims need a removal control (P-4).

**Strongest reading.** The origin is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6
- **Would settle it:** Stacks without IrMn3, with a spacer, and with reversed exchange-bias direction.
- **Summary:** No control removes IrMn3 or its interfacial spins.

### G-06: Anisotropy not dominant

**Check.** The inference assumes the ripple reports the spin-current polarization, which is not shown (F-05). Similarity across directions is also expected for a ripple that does not come from the sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** A measurement of the spin polarization direction against crystal axes.
- **Summary:** Similarity of an unexplained ripple across directions says nothing about spin polarization.

## Group G summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01, G-03
- Registry changes made in this phase: none
