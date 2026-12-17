# Group E: Simulations and mechanism

### E-01: Schrodinger-Poisson simulation including semiconductor, ferromagnetic insulator and superconductor

**Check.** SM Eqs. S1-S5 and Table I give the BdG Hamiltonian, the Poisson/Thomas-Fermi charge model and the material parameters; the method follows [30] (a self-consistent three-dimensional electrostatic model with surface charge in the Thomas-Fermi approximation, opened in this run [C-012]) and the Rashba formula follows [33] (one fitted Kane parameter, [C-013]). Not given: the strength of the surface disorder on the Al shell and the mesh and subband numbers (P-2). The parameter table is complete enough to repeat the calculation with the cited package.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The method follows [30] and [33] with its equations and parameters given; disorder strength is not.

### E-02: Calculated alpha: contrasting responses to the two gates

**Check.** Fig. 4(a) and Fig. S5(c): alpha rises with V_BG (about 7.1 to 8.5 meV nm between V_BG = -1.5 and -0.4 V at V_PG near -0.1 V) and rises as V_PG falls (8.5 to 10.3 meV nm between V_PG = -0.1 and -0.8 V at V_BG = -0.4 V), as stated (read +-0.5 meV nm). The map has a horizontal dark band near V_PG = -0.55 V across all V_BG, which looks like a subband threshold or numerical feature, so the trend with V_PG is not monotone across the whole range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(a) shows the stated signs for the two gates; a dark horizontal band is unexplained.

### E-03: Hybridization explains alpha versus V_BG

**Check.** The LDOS panels of Fig. 4(b-d) show the weight moving away from the Al corner as V_BG rises (b to c) and toward the InAs/EuS/Al corner as V_PG falls (c to d). The explanation for the plunger case, "stronger interfacial electric fields enhance alpha, despite the increased proximity to the Al shell", is asserted: the electric field or the hybridization is not plotted. The first part (states moving into InAs, reduced hybridization) is consistent with the figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b-d)
- **Would settle it:** The calculated local field and Al weight for the three points of Fig. 4.
- **Summary:** LDOS supports the back-gate account; the plunger-gate field explanation is not shown.

### E-04: Simulated alpha follows the measured gate-dependent phase response

**Claim (verbatim).** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response" (Abstract 5)

**Internal evidence.** Device 1: measured delta-phi_0 rises with V_BG (about 0.5 pi to 2.1 pi) and with falling V_PG (about 0.2 pi); simulated alpha rises with V_BG and with falling V_PG (Fig. 4a, Fig. S5c), so the signs agree for both gates, and the contrast between the two gate geometries (decreasing V_BG suppresses, decreasing V_PG enhances) is reproduced. The paper limits the comparison itself: "the calculated gate-voltage scales are not intended to match experiment quantitatively" (p. 4), and the SM adds "The calculations are therefore intended to capture qualitative trends rather than reproduce the experimental gate-voltage scales quantitatively" (SM p. 12). The simulated windows (V_BG from -1.5 to 0 V, V_PG from -1 to 0 V) do not overlap the measured ones and no voltage mapping is given, so magnitudes cannot be compared and the claim does not ask for it. (The first draft of this review argued from magnitudes: an alpha change of about 20 percent per gate, which the toy-model exponent of about 3.4 turns into a factor of about 2, against measured changes of about +300 and +10 percent. That argument depends on the unknown voltage mapping and is dropped as a ground for this claim; the passages quoted above answer it.) For device 2 the plunger-gate trend is opposite and is not simulated (C-07), but the Fig. 4 caption confines the calculation to "the main device". The calculation also changes h_ex opposite to the data (SM Fig. S5a) and Delta (Fig. S5b); that bears on what the correspondence shows (E-05), not on whether alpha follows the measured direction of change. **Literature.** [33] [C-013] is the source of the Rashba formula; no comparison of a calculated and a measured phi_0 is offered. **Alternatives.** Any quantity that depends monotonically on V_BG and V_PG with the same signs (carrier density, hybridization, Delta, transparency) would also follow two sign trends; this limits the inference drawn from the agreement (E-05), not the agreement itself. **Standard practice.** A calculation for each device's orientation with a voltage mapping, and a comparison of the calculated and measured phi_0 itself (P-28), is what would make the correspondence quantitative; the paper says it is not.

**Strongest reading.** The simulated alpha changes in the same direction as the measured phase excursion for both gates in device 1, qualitatively, as the paper states. This is what the claim says, read with the paper's own qualification.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4(a), SM Fig. S5(c), p. 4, SM p. 12; C-013
- **Summary:** Signs agree for both gates in device 1; the paper limits the comparison to qualitative trends.

### E-05: Electrostatically controlled spin-orbit coupling plays a central role

**Claim (verbatim).** "suggesting its central role in the electrostatic control of the anomalous Josephson phase" (Abstract 5)

**Internal evidence.** The support is the sign correspondence of E-04 and the toy-model trend that phi_0 grows with alpha and width (E-07). The toy model needs a y component of the exchange field (E-09), not measured; the model's phi_0 is about 0.12 pi at alpha = 25 meV nm and, read from Fig. 7(c) for W = 100 nm, about 0.001-0.004 pi (log-axis reading, about a factor of 1.5) at alpha = 7.1-10.3 meV nm, the range of Fig. 4, against measured excursions of 0.5-2.1 pi: the model is some two to three orders of magnitude below the measured size (P-11). The model's Zeeman energy (0.1 meV) is comparable with the simulated h_ex of 0.08-0.1 meV (SM Fig. S5), so the gap is not an artefact of an unusually small exchange field, although the toy model's other parameters are a representative choice. The simulated exchange field moves the other way (Fig. S5a) and the gap too; the toy model shows a large dependence on mu_S - mu_N (0.12 pi to 0.02 pi, E-08), i.e. a dependence on lead and junction carrier densities that the gates also change.

**Literature.** For an applied field along the wire, single-channel theory [C-001] gives no anomalous phase; the paper's source for the transverse component [C-003] places it in the multidomain state near coercivity, while the largest measured phase is at the saturated plateaus (above about 40 mT), where a single-domain axial magnetisation, as in related wires [C-008], would have no transverse component. The paper does not reconcile these.

**Alternatives.** Hybridization and carrier-density changes of the exchange field and gap, transparency and harmonic content [C-004], and (B-06) non-phi_0 contributions to the shift.

**Standard practice.** A discriminating test would be to compare the calculated phi_0 itself, or to show the dependence on the field direction relative to the spin-orbit axis (P-25).

**Strongest reading.** In device 1, the simulated alpha varies in the same direction as the phase excursion with both gates, which is compatible with a role for spin-orbit coupling alongside other gate-dependent quantities; it does not isolate spin-orbit coupling, nor does it show that it is central. The wording "suggesting" is a hedge that the data support only in this weakened form.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Figs. 3, 4, 7(c); SM Fig. S5; End Matter C; C-001; C-003; C-008
- **Would settle it:** A calculation of phi_0 itself for the device geometry reproducing the measured magnitude and signs, plus an axial-field-angle dependence and the transverse EuS component (measured).
- **Summary:** Sign agreement with alpha is shown; the model's phi_0 is orders of magnitude small and its required component is unmeasured.

### E-06: Exchange component along the spin-orbit axis gives an anomalous phase [14]

**Check.** [14] [C-001]: spin-orbit coupling plus a Zeeman field along the spin-orbit (quantization) axis gives an anomalous Josephson current "even at phi = 0"; the electron and hole spin-dependent phase shifts are the mechanism it describes. The sentence is as stated in the source. (For a field perpendicular to the spin-orbit axis, in a single channel, the source finds no phi_0; this is the reason E-09 is needed.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [14] states the mechanism as cited.

### E-07: Anomalous phase increases with spin-orbit coupling and width

**Check.** Fig. 7(c): |phi_0|/pi rises monotonically with alpha for each of five widths and increases with W at fixed alpha, on a log axis (about 4e-4 at alpha = 5 to about 0.1 at alpha = 25 meV nm for W = 100 nm). The SM gives the parameters and the Matsubara formulation. The curves are as stated. Note the small absolute values at the alpha of Fig. 4 (E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7(c) shows |phi_0| increasing with alpha and W.

### E-08: Sensitivity to the electronic structure of the leads

**Check.** The text states phi_0 changes from about -0.12 pi to -0.02 pi when mu_S = mu_N; the figure shows only mu_S = 10 meV, so the second number is stated, not plotted. It is a model result; the claim that this is "consistent with the gate-tuned lead simulations in Fig. 4" is a qualitative link (gating changes the leads' electronic structure), not a quantitative one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated model result; the link to Fig. 4 is qualitative.

### E-09: A transverse exchange component could arise from noncollinear EuS magnetisation

**Check.** The statement is hedged ("could"). [43] [C-009] reports position-dependent, reconfigurable EuS texture in full-shell wires, and [44] [C-003] uses a transverse component from a multidomain state near coercivity. Not shown: a transverse component in this device. [35] [C-008] reports magnetisation along the wire axis in related single-domain wires. The statement is possible and supported as a possibility; its use for the saturated plateaus is addressed in E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Noncollinear EuS textures are reported by [43]; none is shown in this device.

### E-10: Orbital effects of stray fields may contribute

**Check.** [35] [C-008] characterises the EuS stray field and finds it minor inside the wire ("only minor stray field penetrates the NWs"); [48] [C-007] shows an orbital (Meissner) route to a phase shift for an applied in-plane field. The statement is hedged and both sources are about an effect of related kind; neither shows stray-field orbital effects contributing to a phase shift in such wires. [35] points the other way on size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Would settle it:** A measurement or estimate of the stray flux through the loop and of the orbital phase in the shells.
- **Summary:** The sources support an orbital route in general, not stray-field-driven phase in these wires.

## Group E summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05 (F)
- Registry changes made in this phase: none
