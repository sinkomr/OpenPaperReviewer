# Group F: Simulations and mechanism

### F-01: Schrodinger-Poisson simulation on equal footing

**Check.** The SM gives the Hamiltonian (Eq. S1), the Rashba term from the local field (Eq. S3), Poisson with Thomas-Fermi screening (Eqs. S4, S5) and Table I, following [30, 37] (which were not opened in this run). Stated approximations: Thomas-Fermi charge density, a scaled-down geometry, surface charge and shell disorder. Table I lists InAs 80 nm (experiment about 100 nm), Al 10 nm (experiment 20 nm) and EuS 4 nm (experiment 2 nm), so the geometry is scaled in different directions; the paper states the calculated voltage scales "are not intended to match experiment quantitatively" (p. 4). The statement as written is a description of the method, and the SM carries it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SM Eqs. S1-S5 and Table I describe the coupled model as stated; geometry is scaled and the method sources were not opened.

### F-02: calculated alpha responds oppositely to the two gate geometries

**Check.** Fig. 4(a) and Fig. S5(c): alpha is 7.1 meV nm at (VBG, VPG) about (-1.5, 0) V, 8.5 at (-0.45, 0) and 10.3 at (-0.45, -0.65). Decreasing VBG lowers alpha by about 17% (8.5 to 7.1); decreasing VPG raises it by about 21% (8.5 to 10.3). The map shows steps and a dark band near VPG about -0.55 (subband features), and the signs of the trends match the statement. Only one orientation of the shells is simulated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(a): alpha 7.1, 8.5, 10.3 meV nm at the three labelled gate points, matching the stated trends.

### F-03: states shift away from Al with VBG, raising alpha

**Check.** The LDOS maps (Fig. 4b-d) show weight moving towards the semiconductor with VBG and towards the InAs/EuS/Al corner when VPG decreases. In the model alpha is zero in Al and EuS, so a shift of weight into InAs raises the LDOS-weighted alpha by construction; "stronger interfacial electric fields" at the corner raise the local alpha through Eq. S3. The statement describes the model correctly. It is a model result for the labelled geometry and does not test the physics against experiment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(b-d) LDOS maps match the described redistribution; alpha is zero in Al and EuS by construction.

### F-04: simulated alpha follows the measured gate-dependent phase response

**Claim (verbatim).** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response" (abstract)

**Internal evidence.** What matches is the sign: decreasing VBG lowers both alpha (-17%) and delta-phi0 (factor 4 down); decreasing VPG raises both alpha (+21%) and delta-phi0 (+10%) in device 1. What does not: (i) magnitudes: alpha changes by about 20% in each direction, while delta-phi0 changes by a factor of 4 for the back gate and by 10% for the plunger gate; the model of App. C gives |phi0| roughly proportional to alpha (Fig. 7c, read from a log axis, about 0.02 pi at 5 meV nm to 0.1 pi at 25 meV nm at W = 100 nm), so a 20% change in alpha would give about 20%; (ii) the gate ranges differ (simulation VBG -1.5 to 0 V, VPG -1 to 0 V; experiment -7 to 10 V and -5 to 5 V), which the paper acknowledges; (iii) the calculated exchange field falls with VBG, "opposite to the measured trend" (SM p. 12), and the product alpha times h_ex from Fig. S5 (7.1 x 97 = 689, 8.5 x 83 = 706, 10.3 x 79 = 814 meV nm ueV) changes by only 2% between the first two points; (iv) device 2 shows the opposite plunger-gate trend and has no simulation (G-04); (v) alpha is calculated in the proximitized leads, not in the junction, where the Al is absent; (vi) the experiment has two gate directions in one device, so two sign comparisons. Because the simulated and measured gate scales differ, the magnitude comparison is also made on the full simulated map: alpha spans only about a factor of 2 over the whole colour scale of Fig. 4(a) (6 to 12 meV nm), whereas delta-phi0 changes by a factor of 4 for the back gate alone.

**Literature.** [33], [30], [37] are the method sources and were not opened; their own conditions are not re-checked here.

**Alternatives.** Other calculated gate-dependent quantities (Delta falls 26% with VBG and rises 21% with VPG decrease, Fig. S5b) or subband occupation could give the same signs.

**Standard practice.** A simulation claimed to "follow" a measured dependence is compared with it on the same axis, or at least in relative magnitude (P-30).

**Strongest reading.** In the scaled-down simulation the sign of the calculated alpha response to each gate agrees with the sign of the measured delta-phi0 response in device 1; the magnitudes do not correspond, and the model is not tested against device 2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4(a), Fig. 7(c); SM Fig. S5(a,b,c), p. 12
- **Would settle it:** the simulated phi0 (alpha and h_ex together, in the junction) on the experimental gate axes, for both devices' orientations.
- **Summary:** Calculated alpha matches the sign of the measured trends in device 1; magnitudes differ (about 20% against 4-fold and 10%) and device 2 is not simulated.

### F-05: central role of electrostatically controlled spin-orbit coupling

**Claim (verbatim).** "suggesting its central role in the electrostatic control of the anomalous Josephson phase" (abstract; p. 4)

**Internal evidence.** The claim is hedged ("suggesting"). The argument is F-04 plus the model of App. C. The model needs an exchange component along y (F-07) which is an assumed input B = (0.1, 0.1, 0) meV; the experiment applies the field along the wire axis and the paper offers no measurement of a transverse component (F-08). The model's phase at the chosen parameters is -0.12 pi (Fig. 7b), against a measured excursion of 2.1 pi and a plateau-to-plateau difference of about 2.5 pi (Fig. 2c): a ratio of about 9 to 20 depending on whether the excursion is compared with twice 0.12 pi; the paper does not discuss it. The paper's own model also gives sensitivity to the lead-versus-junction chemical potentials (mu_S = mu_N gives sixfold smaller phi0), so a role of spin-orbit coupling is one of at least three gate-dependent ingredients (with h_ex and the band mismatch). The measured gate dependence has not been tested against another variable.

**Literature.** [14] gives the mechanism for a field component along the spin-orbit axis and states that a field along the wire yields no effect in its Rashba model (C-007); gate-tunable phi0 with the spin-orbit coupling tuned was reported for Al/InAs (C-013).

**Alternatives.** Gate dependence of h_ex, of Delta, of subband occupation, of transparency, and of the lead-junction mismatch.

**Standard practice.** To attribute a gate response to a single parameter, vary it independently of the others, or show that the full simulated phase tracks the measurement (P-7, P-30, P-31).

**Strongest reading.** A role for gate-tuned spin-orbit coupling is plausible and the calculated trend of alpha has the same sign as the measured response in one device; that it is central, as opposed to one of several contributing gate-dependent quantities, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. 7(b,c), App. C, SM Fig. S5; C-007
- **Would settle it:** a simulated phi0 that includes alpha, h_ex and Delta on the experimental gate axes, compared with the data for both devices.
- **Summary:** Sign agreement for alpha in one device; its centrality, and a transverse exchange component, are not shown.

### F-06: model phi0 grows with alpha and width

**Check.** Fig. 7(c) shows |phi0|/pi rising monotonically with alpha (5 to 25 meV nm) for each of W = 20, 40, 60, 80 and 100 nm and with W at fixed alpha, from about 2e-4 to about 0.1 on a log axis. The SM states the parameters (two modes, mu_N = 2 meV, mu_S = 10 meV, Delta = 0.2 meV). I could not rerun the calculation; the plotted scaling is consistent with the stated model. The magnitudes are small (at most about 0.12 pi), which is relevant to F-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 7(c) curves rise with both alpha and W; not recomputed.

### F-07: transverse-direction exchange component is required in the model

**Check.** In the Rashba strip model the longitudinal term is alpha k_x sigma_y, so the effective field points along y; a Zeeman component along y is the one that can give an anomalous phase, consistent with the source that treats this case (C-007: the effect appears for a field with a component along the spin quantization axis and not for a field along the wire in the simple Rashba model). The statement is a property of the stated model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A y exchange component is the one that couples to alpha k_x sigma_y; consistent with [14].

### F-08: noncollinear EuS magnetization as the origin of the y component

**Claim (verbatim).** "Such a component could arise from local noncollinearity of the EuS magnetization [43, 44]." (p. 8)

**Internal evidence.** No measurement of the EuS magnetization direction in this device is given. The applied field is axial and the plateaus at +/-40 mT suggest a magnetization along the wire; a transverse component would have to come from a texture the paper does not show.

**Literature.** [43] shows that EuS shells carry position-dependent domain textures (C-003) and [44] uses a model with a spin-splitting field direction (C-002); neither measures a transverse exchange component in these wires. [46] states that noncollinear magnetization can by itself produce a diode effect (C-006).

**Alternatives.** Shell geometry that breaks the symmetry (the Al-EuS overlap on one facet) could give a transverse effective exchange direction at the interface without noncollinear magnetization; orbital effects.

**Standard practice.** Magnetometry or modelling of the shell magnetization.

**Strongest reading.** A noncollinear magnetization is a possibility; no evidence for it in the device is offered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. C, p. 8; C-003; C-002
- **Would settle it:** scanning-SQUID or other magnetometry of the shell in the measured geometry, or a model with the real shell geometry that yields a transverse exchange component.
- **Summary:** A possibility cited to texture papers; no measurement or calculation shows a transverse exchange component here.

### F-09: phi0 sensitive to the leads

**Check.** The model result: with mu_S = mu_N the phase drops from about -0.12 pi to -0.02 pi, a factor of 6 (App. C). The sentence "consistent with the gate-tuned lead simulations in Fig. 4" is loosely worded: Fig. 4 shows that alpha and the LDOS of the leads change with the gate, not that the junction phase depends on them. As a statement of the model result it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** App. C quotes -0.12 pi falling to -0.02 pi for mu_S = mu_N; the link to Fig. 4 is only qualitative.

## Group F summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02 (F-04), F-04 (F-05), F-07 (F-05, F-08)
- Registry changes made in this phase: none
