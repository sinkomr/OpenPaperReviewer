# Group E: Simulation

### E-01: Simulation captures Fig. 1e

**Claim (verbatim).** "Figure 4c captures the measured evolution of the photocurrent ratio with driving field" (§5 p.12; Fig. 4c)

**Internal evidence.** Both show a negative window and a decay to about 2. Simulated sign changes are at 0.08 and 0.16 against ≈0.28 and ≈0.40 measured (factors 3.5 and 2.5), and extremes are −14/+17 against −7/+5. No parameters, fit or rescaling are stated.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-17.

**Strongest reading.** The model produces a negative window at intermediate field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 1e
- **Would settle it:** One overlay with stated parameters and field scaling.
- **Summary:** Qualitative similarity only; fields differ by factors of 2.5–3.5.

### E-02: Zero-crossings where channels compensate

**Claim (verbatim).** "The two zero-crossings mark compensation points (vertical dashed lines) at which interband and intraband rectified currents become comparable in magnitude (Fig. 4d), causing the net ratio signal to vanish before changing sign" (§5 p.12; Fig. 4c,d)

**Internal evidence.** In Fig. 4d the interband and intraband curves cross at both dashed lines: the τ = 0 pair near 0.08 and the τ = −6 ps pair near 0.16. At the first line the ratio passes through zero. At the second it does not vanish: it jumps from about −14 to +17, a pole, because the separated-pulse current in the denominator is what compensates.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-12.

**Strongest reading.** Both sign changes are compensation points: of the overlap current at the first and of the separated-pulse current at the second.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** State which delay compensates at each line and plot signed currents.
- **Summary:** Channels compensate at both lines, but the ratio diverges rather than vanishes at the second.

### E-03: Intraband dominates at high field

**Claim (verbatim).** "whereas at higher fields the intraband channel dominates the rectification current channel and restores an in-phase response" (§5 p.12; Fig. 4d)

**Internal evidence.** In Fig. 4d the intraband integrals exceed the interband ones by more than a factor of 10 near full field. This is a statement about the model; its equations are in the missing supplement.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Holds within the model as plotted.

### E-04: Simulated odd harmonics mirror experiment

**Claim (verbatim).** "The simulated evaluation from Fig. 4h to Fig. 4e therefore mirrors the experimental trend in Fig. 2 from a broader low-field response to a pronounced odd-order high-harmonic-generation-like spectral pattern at strong driving" (§5 p.14; Fig. 4e–h)

**Internal evidence.** Insets show bumps near odd multiples up to about 4 THz (7ω0) on a log scale; they do not address the orders up to 13 claimed for the data, and the low-field inset is also structured.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** The model gives broad odd-order structure at strong drive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e–h
- **Would settle it:** Simulated and measured spectra on the same axes.
- **Summary:** Agreement is qualitative and only up to about the 7th order.

### E-05: Theory explains gate tuning

**Claim (verbatim).** "Increasing carrier density suppresses interband excitation through Pauli blocking and shifts the crossover to higher field, while increasing the displacement-field-induced gap raises the effective threshold for multiphoton interband processes" (§5 p.14)

**Internal evidence.** Fig. 4 has one doping and one gap; no simulated gate dependence is shown, and the text does not say the supplement has one.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-17.

**Strongest reading.** A plausible qualitative expectation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Simulations at the two dopings and two D values of Fig. 3d,e.
- **Summary:** No gate-dependent simulation is shown.

### E-06: Simulations show ballistic transport underpins functionality

**Claim (verbatim).** "Quantum-kinetic simulations map these lightwave-controlled electron trajectories, revealing that sub-THz-cycle ballistic transport underpins gate- and THz-field-driven functionality" (Abstract)

**Internal evidence.** The simulations reproduce a field-driven sign change qualitatively. They show no trajectories, no gate dependence, and no scattering comparison that would test ballistic transport.

**Literature.** McGouran and Dignam [C-006] model THz nonlinear response of biased BLG, the framework used.

**Alternatives.** Hot-carrier thermodynamic models [C-003] give field and gate dependence without ballistic transport.

**Standard practice.** P-17.

**Strongest reading.** A two-band model can give field-dependent interband and intraband competition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §5, Fig. 4
- **Would settle it:** Gate-dependent simulations with relaxation times stated and varied.
- **Summary:** Simulations support a field-dependent mechanism qualitatively, not gate functionality or ballisticity.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
