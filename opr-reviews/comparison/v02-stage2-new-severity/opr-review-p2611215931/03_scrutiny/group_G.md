# Group G: Simulations and mechanism (Fig. 4, Fig. 7, SM)

### G-01: Mechanism of phi_0 (spin-dependent Fermi velocity, exchange along the spin-orbit axis)

**Check.** [14] (C-001, full text read) finds that spin-orbit coupling plus a Zeeman field "in the y direction, which is almost parallel to the spin quantization axis" gives phi_0, that the transverse term "mixes the lowest branch with spin sigma = ± and the second lowest one with -sigma" and that "the Fermi velocity depends on the spin direction"; phi_0 "is found even when N = 1". Its Appendix C treats a field along the wire axis (perpendicular to the spin quantisation axis): "only white and black regions are found", i.e. 0 or pi, no phi_0, for a single channel. The paper's sentence matches the first part and conditions the effect on a component along the spin-orbit axis, which is the correct condition. Whether the experiment's axial magnetisation supplies it is a different question (G-08, G-09, C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [14] reports this mechanism, with the same condition on the field direction.

### G-02: Calculated alpha: back gate and plunger gate act oppositely

**Check.** Fig. 4a (colour scale 6-12 meV nm; marked points 7.1, 8.5, 10.3): along increasing V_BG (V_PG about -0.1 V) alpha rises from 7.1 to 8.5; along decreasing V_PG (V_BG about -0.45 V) from 8.5 to 10.3, as stated. The map is banded with sharp diagonal edges (subband crossings) and a horizontal discontinuity near V_PG = -0.6 V, so the trends are piecewise and not monotone everywhere. The alpha formula is that of [33] (C-009, full text read: a single fit parameter validated against 8-band k.p and against magnetoconductance data) in the electrostatic environment of [30] (C-008) and [37] (C-007). Caveats stated by the paper: scaled geometry (InAs 80 nm vs about 100 nm in the experiment, Al 10 nm vs 20 nm, EuS 4 nm vs 2 nm: SM Table I), gate scales not matching, Thomas-Fermi screening (see G-12). The quantity is calculated for the proximitized leads, not the junction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated trends are in Fig. 4a for the scaled, lead-region model.

### G-03: Back gate pushes states into the semiconductor, reducing hybridisation and raising alpha

**Check.** The LDOS maps of Fig. 4b,c show the states moving from a hot spot near the Al to a broad distribution in the InAs, as described. By construction alpha is set to zero in Al and EuS and the effective alpha is LDOS-weighted, so alpha rising with semiconductor weight is a property of the model, which the text states ("Rashba spin-orbit coupling ... is set to zero in the Al and EuS shells").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 4b,c; follows from the model's assumption that alpha vanishes in the shells.

### G-04: Plunger gate concentrates states at the InAs/EuS/Al corner

**Check.** Fig. 4c,d show the LDOS moving toward a corner region; the description is a reading of two maps at two gate settings. Supported as a description of the model output.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The LDOS maps show the described concentration at the corner.

### G-05: Simulations show alpha follows the measured gate-dependent phase response

**Claim (verbatim).** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response" (Abstract; p. 4)

**Internal evidence.** What is compared is the sign of the trend of one calculated parameter along two gate directions with the measured sign of the trend of delta phi_0 in device 1: alpha up with V_BG and up as V_PG falls, delta phi_0 up with V_BG and up as V_PG falls. Magnitudes: calculated alpha changes by 45% (7.1 to 10.3 meV nm) between the three marked points, but only by 20% (7.1 to 8.5 meV nm) along the back-gate direction alone, whereas measured delta phi_0 changes about fourfold (0.52 to 2.14 pi) with V_BG alone; with the model's exponent (|phi_0| roughly proportional to alpha^1.5 at W = 100 nm, Fig. 7c) a 45% change in alpha gives a factor of about 1.8 and a 20% change a factor of about 1.3, not 4. The simulated gate range (V_BG -1.6 to 0 V, V_PG -1 to 0 V) is about 10 times narrower than the experimental ranges (1.6 V against 17 V for the back gate, 1 V against 10 V for the plunger gate), and the paper states the scales "are not intended to match experiment quantitatively", so no point-by-point comparison exists. The other calculated quantities do not follow: h_ex falls with V_BG (97 to 83 to 79 ueV, "opposite to the measured trend", Fig. S5a) and Delta is non-monotonic (190 to 140 to 170 ueV, Fig. S5b, not discussed); phi_0 depends on their combination. Device 2's opposite plunger trend is not simulated (E-05).

**Literature.** [30], [37] (C-008, C-007) and [33] (C-009) are the method sources: [37] shows that gates tune both magnetic and superconducting proximity, so several parameters move together, as seen here. [21] (C-004) says Rashba coefficient and density both determine phi_0.

**Alternatives.** Other gate-dependent quantities (exchange proximity, induced gap, carrier density, subband occupation, lead chemical potential) vary with the same gates and could equally follow the measured trend; the model of Fig. 7 itself shows a factor-six change of phi_0 from the lead chemical potential alone.

**Standard practice.** Compare the quantity actually measured (phi_0 or the excursion) from a model with all gate-dependent inputs, for both devices (P-30, P-31).

**Strongest reading.** For the shown geometry, the calculated Rashba coupling increases with the same sign of gate change as the measured excursion in device 1; this is a sign correlation of one parameter.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4a; paper: Fig. S5a,b,c; paper: Fig. 7c; C-004; C-007; C-009
- **Would settle it:** compute phi_0 (or the +-40 mT excursion) itself for both devices' orientations with all gate-dependent inputs, and compare its trends and size with Fig. 3 and Fig. S2.
- **Summary:** One computed parameter agrees in sign with one device's trends; its size, the opposing exchange trend and the second device are not matched.

### G-06: In the SM, alpha increases with V_BG, supporting its central role

**Check.** Fig. S5: with V_BG rising, alpha rises (7.1 to 8.5), h_ex falls (97 to 83 ueV) and Delta falls (190 to 140 ueV). The paper says h_ex is "opposite to the measured trend" and takes alpha as the explanation, but gives no argument for why the competing change in the exchange field and gap should be negligible; in the model of Fig. 7c phi_0 depends on the Zeeman/exchange vector as well as alpha. "Supporting its central role" is the same inference as G-07 and rests on one of three computed parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5a,b,c
- **Would settle it:** the phi_0 calculation of G-05 including h_ex and Delta.
- **Summary:** alpha rises as stated, but h_ex moves the other way and no argument shows alpha dominates.

### G-07: Electrostatically controlled spin-orbit coupling plays a central role

**Claim (verbatim).** "suggest that electrostatically controlled spin–orbit coupling plays a central role in the anomalous Josephson phase response" (Abstract; p. 4; Conclusion)

**Internal evidence.** Spin-orbit coupling is necessary for phi_0 by established theory ([14], C-001); that is not in doubt. The evidence that its gate dependence is the central driver is G-05 (sign agreement for one parameter, one device). Magnitude check from the paper's own model: in Fig. 7c |phi_0| is about 0.01 pi at alpha = 5 meV nm and 0.12 pi at 25 meV nm for W = 100 nm, with a Zeeman vector (0.1, 0.1, 0) meV, i.e. a 45 degree tilt of the exchange field; at the alpha of Fig. 4 (7-10 meV nm) |phi_0| is of order 0.02-0.03 pi, so an excursion between reversed magnetisations (twice |phi_0|) is about 0.05-0.06 pi, against the measured 2.1-2.65 pi: a factor of order 40-90 (reading from a log plot, about a factor 2 uncertain). At the largest alpha shown (25 meV nm) the factor is still about 10. The experimental paper does not discuss the mismatch. In the model, changing only the lead chemical potential changes phi_0 six-fold (from -0.12 pi to -0.02 pi), as strongly as a factor of 1.8 in alpha. The model requires a transverse exchange component, while the experiment sweeps the axial field (G-08).

**Literature.** [14] (C-001): spin-orbit coupling is required. [21] (C-004): "both alpha_R and the electron density n critically affect phi_0"; the orbital mechanism "cannot be ruled out by our observations" in that experiment. [44] (C-003): the diode there is tied to a transverse component from the multidomain state.

**Alternatives.** Gate-driven changes of density, lead chemical potential and band mismatch; exchange-field changes; orbital contributions (the paper mentions them, p. 3, and does not test them).

**Standard practice.** A test that isolates spin-orbit coupling, such as a SOC-independent control or a calculation of the measured quantity (P-7, P-31).

**Strongest reading.** Spin-orbit coupling is necessary, the calculated coupling changes in the same direction as the measured excursion in one device, and the shown model has the right qualitative dependence on alpha; that this gate dependence of alpha dominates the measured gate dependence is not established, and the model is one to two orders of magnitude too small for the measured excursion.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 7c; paper: Fig. S5a; paper: Fig. 3a; C-001; C-004; C-003
- **Would settle it:** a phi_0 calculation reproducing the size and gate dependence of the measured excursion, or a measurement varying spin-orbit coupling independently of density.
- **Summary:** Spin-orbit coupling is necessary and one computed parameter correlates in sign; that it dominates the gate dependence is not shown, and the model's phi_0 is far too small.

### G-08: The model needs an exchange component along y

**Check.** In the model the exchange vector (0.1, 0.1, 0) meV has both axial (x) and transverse (y) components. By symmetry, for a junction symmetric under reflection in its midplane an axial exchange field alone cannot produce phi_0 (reviewer's check: that mirror leaves the Rashba terms of the Hamiltonian H_R invariant and an axial Zeeman term invariant, so F(phi) = F(-phi)), which agrees with the statement and with [14] (C-001, Appendix C). The model was not rerun in this review.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with symmetry and with [14]; the model itself was not recomputed.

### G-09: The transverse component could arise from EuS noncollinearity

**Check.** [44] (C-003, full text read) proposes exactly this: "the required transverse component arises from the multidomain state near coercivity", with a phenomenological model that needs an off-axis component in the junction region. [43] (C-011, abstract and introduction read; relevant sections searched) reports position-dependent, field-reconfigurable EuS texture seen by scanning SQUID. Both support "could". Both are in the multidomain regime near coercivity ([44] and [43] find superconductivity absent or the effect absent in the saturated single-domain state), while the large phi_0 of the present paper is in the saturated plateaus, where no noncollinearity is shown. The statement is hedged and, as a possibility, is supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [43] and [44] support the possibility; they concern the multidomain regime, not the saturated state of the plateaus.

### G-10: The anomalous phase is sensitive to the electronic structure of the leads

**Check.** The evidence is one pair of calculations: mu_S = 10 meV (an extra occupied transverse mode in the leads) gives phi_0 = -0.12 pi; mu_S = mu_N gives -0.02 pi. This shows sensitivity in that model to a change that adds a mode. It is not a scan of mu_S, and the connection to "the gate-tuned lead simulations in Fig. 4" is by analogy: Fig. 4 gives alpha in the leads, not their chemical potential or mode count. The claim in the model is true as far as it goes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: End Matter C, p. 8; paper: Fig. 7
- **Would settle it:** phi_0 versus mu_S at fixed other parameters, and the lead mode count versus gate voltage.
- **Summary:** One comparison shows model sensitivity to the lead mode count; the link to Fig. 4 is by analogy.

### G-11: phi_0 grows with alpha and width in the effective model

**Check.** Fig. 7c shows |phi_0|/pi rising with alpha for every W and with W at fixed alpha; the SM (p. 14) gives the parameter ranges (W = 20-100 nm, mu_N = 2 meV, mu_S = 10 meV, 2 modes). This is a model output of a standard method; the trend is monotone on a log axis. The sizes are small (maximum about 0.12 pi). Not recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 7c for the idealised two-mode model; magnitudes are small.

### G-12: Schrodinger-Poisson versus Poisson with Thomas-Fermi

**Claim (verbatim).** "The simulations solve the coupled Schrödinger–Poisson equations, explicitly including the semiconductor, ferromagnetic insulator, and superconductor on equal footing" (p. 3)

**Internal evidence.** The SM (p. 11) states that the potential is obtained by solving Poisson "treating the mobile charge within the Thomas-Fermi approximation" and then "incorporated into a Bogoliubov-de Gennes Hamiltonian"; the mobile charge density is a Thomas-Fermi expression (Eq. S5), not the density of the Schrodinger or BdG states. The cited method paper [30] (C-008) states that it uses Thomas-Fermi "instead of performing a full Schrodinger-Poisson calculation because it is less demanding computationally". The main-text sentence therefore describes a different (more complete) calculation than the one done. A Thomas-Fermi charge is an approximation known to be coarse at low density in few-subband wires; the effect on the alpha maps is not estimated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p. 11, Eq. S4, S5; C-008
- **Would settle it:** a statement of the method as Poisson-Thomas-Fermi plus BdG, and a check of the alpha trends against a Schrodinger-Poisson calculation at one gate point.
- **Summary:** The calculation is Poisson with Thomas-Fermi charge, not Schrodinger-Poisson; a wording correction, with an unquantified effect on Fig. 4.

## Group G summary

- Verdicts: 6 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-05, G-07 (H)
- Registry changes made in this phase: none
