## Group F: Current modulation

### F-01: symmetric, peaked G(j)

**Claim (verbatim).** "G[001] under applied bias current density (j) displays pronounced symmetric behavior with respect to current polarity in both the Au/Bi89Sb11 and Au/Bi87Sb13 samples." (pp. 12-13)

**Internal evidence.** Fig. 6 is an oblique stack whose axis applies only to the front curve; the other curves' zeros are not given. Taking each curve's zero at the midpoint of its sampled range (my assumption), most curves have a minimum near zero and two peaks at matched |j|. The 114 K curve for x = 13% sits on a strong slope and is not symmetric. The modulation is about 1.3% for x = 11% (comparable to the quoted ~1% uncertainty) and 4.7% for x = 13% at 83 K. Error bars appear on a few points; no repeated sweep or sweep order is reported.

**Literature.** Bias-voltage modulation of interfacial conductance in metal-insulator-semiconductor junctions is reported [C-010]; that is a different mechanism and junction.

**Alternatives.** Drift during a sequential sweep, or current-dependent contact or alignment effects. The flat high-temperature and x = 3% sweeps (F-10) argue against a general instrumental cause.

**Standard practice.** Repeated, interleaved sweeps and a plain 2D plot (P-8, P-9).

**Strongest reading.** Below about 110 K, single sweeps show a percent-level peaked dependence on current, roughly even in j.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** randomised repeated sweeps on a second sample, plotted on common axes with error bars on all points.
- **Summary:** A peaked, mostly even response is visible; reproducibility is not shown and one curve departs.

### F-02: reversible modulation

**Claim (verbatim).** "this conduction can be reversibly modulated by electrical current injection" (Abstract)

**Internal evidence.** Fig. 6 shows G against j. There is no cycling, return-to-zero-current check, hysteresis loop or statement of sweep order.

**Literature.** Not needed.

**Alternatives.** Irreversible drift cannot be excluded from one pass.

**Standard practice.** On-off cycling (P-6, P-9).

**Strongest reading.** G depends on the applied current at low temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, p. 13
- **Would settle it:** repeated switching between two currents with G recorded each time.
- **Summary:** Current dependence is shown; reversibility is not.

### F-03: peak moves with temperature

**Claim (verbatim).** "the peak current density shifts systematically toward lower values with increasing T." (p. 13)

**Internal evidence.** With the zero assumption of F-01 the x = 11% peaks are near 2.7, 2.0, 0.7 and 0.7 kA/m2 (80 to 103 K), +/-0.3. For x = 13%: 3.2 (83 K), about 1.5 (93 K), 2.0 (105 K), and 1.1 to 2.2 (114 K).

**Literature.** Not needed.

**Alternatives.** Point spacing (about 0.6 kA/m2) and an unknown zero limit the reading.

**Standard practice.** P-2.

**Strongest reading.** Peaks sit at smaller current above about 90 K than near 80 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** tabulated peak positions with uncertainties.
- **Summary:** A downward trend, not strictly systematic in x = 13%.

### F-04: qV across the interface

**Claim (verbatim).** "The applied bias current induces a non-equilibrium electrochemical potential difference of approximately qV across the interface" (p. 13)

**Internal evidence.** V is measured from a contact on top of the Au to a contact on the side of the crystal (p. 21, Fig. S6), so it includes bulk, spreading and contact drops. The resulting 25 mohm (Figs. 7B, S9) stays nearly flat from 80 to 103 K while bulk resistivity falls by roughly 40% (Fig. S7), so what it measures is unclear. The I-V is linear. The authors could reply that the voltage leads are separate from the current leads and span the junction, and that dV/dI does not follow the bulk resistivity, so the bulk is not the main contribution (p. 21, Figs. S6, 7B). That is fair: 25 mohm is also well above a bulk estimate for a millimetre-scale crystal. Junction, Au-film, spreading and contact shares remain unseparated. Current enters through an epoxy spot on a 100 nm film, so the local current density at the laser spot is unknown.

**Literature.** Not needed.

**Alternatives.** Part of the measured voltage drops away from the interface; the share is unknown.

**Standard practice.** A geometry that isolates the junction drop (P-13).

**Strongest reading.** qV of about 0.5 meV is at most an upper bound on the interface potential step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 21, Figs. S6, S7, S9, 7B
- **Would settle it:** a four-terminal cross-junction measurement and a current-flow model.
- **Summary:** qV is an upper bound on the interface step; the junction share is not separated.

### F-05: predicted size of the conductance change

**Claim (verbatim).** "which yields ∆Gee2,S1’ = 0.34 MW·m-2·K-1, comparable in magnitude to the observed ∆G[001] = 0.118±0.028 MW·m-2·K-1." (p. 13)

**Internal evidence.** Eq. (3) gives slope kB^2 T m*/(2 hbar^3). With T = 80 K, m* = 1.73 me and qV = 497 ueV the change is 0.82 MW m-2 K-1, not 0.34. Eq. (4) for S2 (3.14 me) changes by 1.48 with the opposite sign, and both act at either polarity (p. 13). The net first-order change is then -0.66 for positive j, against +0.118 observed. Even the quoted 0.34 is 2.9 times the observation.

**Literature.** Not needed.

**Alternatives.** A different mass would change 0.34 and 0.82 alike, but then the 14 MW estimate would change too.

**Standard practice.** Recompute from stated inputs (P-8).

**Strongest reading.** The model does not give the observed size or, with both pockets, the sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3)-(4), p. 7 masses, p. 13
- **Would settle it:** the full calculation with both channels.
- **Summary:** The paper's equations give 0.82 for one pocket and a negative net change.

### F-06: mechanism of both responses

**Claim (verbatim).** "Both responses are attributed to carrier redistribution between topological interface and bulk band states, driven thermally by Fermi-Dirac broadening and electrically by quasi-Fermi-level shifts and WKB tunneling into nearby bulk bands." (Abstract)

**Internal evidence.** Thermal part: see E-04. Electrical part: a quasi-Fermi shift qV reverses sign with j, so to first order in qV (0.5 meV, small against kB T = 6.9 meV) any smooth G(EF) changes oddly in j. The observed response is even. The paper's explanation, that S1' serves positive and S2 negative current while both contribute at all polarities (p. 13), does not remove this: a sum of two functions linear in qV is linear in qV. Weights that switch with the sign of j could give an even response, but no such switch is derived, and 0.5 meV is far below kB T. The tunnelling part: see F-07. A 0.5 meV shift also would not be expected to produce peaks narrower than kB T from Fermi-level tuning.

**Literature.** No cited source shows this mechanism.

**Alternatives.** Contact or drift effects (F-01, F-04), or a mechanism even in current.

**Standard practice.** A model that reproduces symmetry, size and peak position (P-4, P-6).

**Strongest reading.** An untested proposal.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04, F-07
- **Basis:** paper: pp. 11-14, Fig. 6
- **Would settle it:** a calculation of G(j, T) with the stated inputs that is even in j and peaks where observed.
- **Summary:** A linear quasi-Fermi shift cannot give an even, sharply peaked response.

### F-07: WKB probability

**Claim (verbatim).** "the estimated P reaches 21% at the 80 K conductance peak, indicating that nearby L-band states can no longer be neglected." (pp. 13-14)

**Internal evidence.** With the printed barrier (Eg - dE)/2 - qV = 3.55 - 0.50 meV and W = 2.5 nm, P = 21% requires m* of about 1.2 me, which is not stated. The same formula at zero bias gives 18.5%. P changes by 2.5 points over the whole range where G rises and then falls, so it cannot supply a threshold. With m* = 0.1 me the values are 62% and 64%.

**Literature.** W is taken from thin-film surface-state work [C-015, metadata and abstract only].

**Alternatives.** Not applicable.

**Standard practice.** State the mass and show P against bias (P-2, P-8).

**Strongest reading.** With one choice of mass, tunnelling is about as likely at zero bias as at the peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** the mass used and a bias-dependent transport calculation.
- **Summary:** P is nearly the same with and without bias.

### F-08: control shows TIS are required

**Claim (verbatim).** "The absence of current sensitivity in this TIS-free composition confirms that the current-induced modulation of G[001] requires the presence of TIS." (Fig. 7 caption)

**Internal evidence.** The x = 3% sweeps at 80, 154 and 290 K are flat, which is a clear null.

**Literature.** That crystal is expected to have nearly the same surface bands S1 and S2 [C-001], and differs in bulk carrier density.

**Alternatives.** A higher bulk carrier density or a different junction voltage removes the effect.

**Standard practice.** P-3.

**Strongest reading.** No current dependence was found in one x = 3% crystal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-001
- **Would settle it:** as for D-06.
- **Summary:** The null is shown; the control does not isolate interface states.

### F-09: bulk transport unaffected by current

**Claim (verbatim).** "Both remain nearly constant over the entire current range, indicating that the bulk carrier and heat transport are unaffected by current injection." (Fig. 7A caption)

**Internal evidence.** The relative variation is below about 1%. The mobility plotted in Fig. 7A is about 6.25e4 cm2/Vs at 80 K, while Fig. 2A gives about 6e5 for the same composition and temperature; n of about 2e16 cm-3 and rho of about 5.2 uohm m from Figs. 2B and 2C give 6e5.

**Literature.** Not needed.

**Alternatives.** A factor-of-ten unit or axis error in Fig. 7A, or a different sample.

**Standard practice.** P-8.

**Strongest reading.** Relative independence of current, with the absolute mobility in doubt.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2A-C, 7A
- **Would settle it:** the raw Hall and resistivity values.
- **Summary:** Flat against current, but ten times below Fig. 2A.

### F-10: flat at high temperature

**Check.** Fig. 7 (panel labelled Au/Bi89Sb11) and Fig. S8 show flat G(j) at the three high temperatures. The caption assigns panels C and D the opposite way round from the panel labels; the text follows the caption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Flat sweeps are shown; Fig. 7C and 7D are swapped between caption and panels.

## Group F summary

- Verdicts: 1 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02, F-06, F-07
- Registry changes made in this phase: none
