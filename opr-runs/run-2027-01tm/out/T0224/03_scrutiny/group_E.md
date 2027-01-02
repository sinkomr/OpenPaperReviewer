# Group E: Mechanism and phenomenological model

### E-01: Enhancement due to field-induced Weyl transition

**Claim (verbatim).** "Such giant enhancement can be attributed to the magnetic field-induced topological transition from trivial metal to Weyl metal" (p. 2; abstract; pp. 4-5, 7)

**Internal evidence.** Three points from the paper itself. (1) Energy: thermopower of a metal samples states within a few kT of the Fermi level; kT at 20 K is 1.7 meV, and −0.13 eV is about 75 kT, where the thermal window −df/dE is of order e^-75. The Fig. 2e value at 0 eV is small (about −20 against 123). No shift of the sample's Fermi level is argued. (2) Tracking: S(13.5 T)/S(0) is 8.7 at 15 K, 8.3 at 20 K, 6.3 at 30 K, 2.4 at 50 K and 1.2 at 100 K, falling with the electron mobility (0.34, 0.20, 0.117, 0.05 m²/Vs at 20, 30, 50, 100 K; mu·B = 4.6, 2.7, 1.6, 0.7 at 13.5 T). (3) The large effect is at 20 to 50 K, above T_N = 12 K, while the argument is written for a canted antiferromagnet.

**Literature.** [8] [C-002] places the trivial-to-Weyl transition above about 20 T. The abstract of ref. [11] [C-008] attributes a field-enhanced longitudinal thermopower in TbPtBi to imperfectly compensated carriers and large magnetoresistance.

**Alternatives.** (a) Multiband magnetothermopower of a high-mobility metal: not tested. It explains the onset at mu·B of order 1; it does not by itself explain why the ratio at 3 K (about 2.7) is far below that at 20 K at similar mobility. (b) Phonon drag in field, (c) magnon or spin-fluctuation effects near T_N: not tested. (d) Weyl nodes: no node-specific signature is measured.

**Standard practice.** A control in which the proposed mechanism is absent, and a conventional fit first (P-6, P-19). Both are needed for this claim.

**Strongest reading.** A magnetic field strongly enhances S in GdTe3 between about 10 and 50 K. Its cause is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d, Fig. 2e, Fig. 2g; C-002
- **Would settle it:** A calculation of S(B) at 20 K from the bands at the measured Fermi level with and without the nodes, together with a conventional multiband fit to rho_xx, rho_yx and S(B), and the same measurements on a non-magnetic rare-earth tritelluride.
- **Summary:** No measurement isolates a Weyl contribution; the calculated feature is 0.13 eV from the Fermi level and conventional multiband magnetotransport is not excluded.

### E-02: S_Weyl proportional to dOmega/dE

**Claim (verbatim).** "the enhanced carrier mobility and strengthened magnetic field response due to Weyl points collectively improve the thermopower, that is SWeyl ∝ dΩ/dE." (p. 5)

**Internal evidence.** The main text states the relation without derivation, prefactor or estimate and refers the model to Note S6 (p. 5), which was not available. Mobility enhancement due to field is not measured: Fig. 1c is mobility against temperature.

**Literature.** Xiao et al. [C-006] show that Berry curvature adds a transverse (off-diagonal) thermoelectric conductivity. It can enter the longitudinal S_xx only through products with the off-diagonal resistivity, which gives neither the stated proportionality nor its size without a calculation.

**Alternatives.** Ordinary orbital multiband terms.

**Standard practice.** P-21. Note S6 may contain more and was not available.

**Strongest reading.** Berry curvature could contribute a correction to S_xx through the Hall angle. Whether Note S6 derives the stated proportionality cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-006
- **Would settle it:** A derivation from Boltzmann transport of S_xx including the anomalous terms, with magnitude at the Fermi level.
- **Summary:** The derivation is referred to the unsupplied Note S6; the main text does not show how a transverse Berry-curvature response yields longitudinal thermopower.

### E-03: Model split into normal and Weyl parts

**Claim (verbatim).** "Snormal ≈ α0ρ(B) SWeyl ≈ αWeyl(B)ρ(B) = cBγρ(B), where α0 represents the normal band contribution to the thermoelectric conductivity, 𝜌(𝐵) denotes the magnetoresistance" (p. 5, Fig. 2g)

**Internal evidence.** rho(B) = S²/PF from Fig. 1d,e at 20 K for 0, 2, 4, 6, 8, 10, 12, 13.5 T: 0.0050, 0.0091, 0.0155, 0.0216, 0.0263, 0.0300, 0.0331, 0.0337 microohm m. Plotted S_normal: 2.9, 4.4, 7.1, 9.2, 10.5, 11.3, 11.8, 12.0 µV/K. Their ratio, which should equal the constant α0, falls from 585 to 356 µV/K per microohm m. With α0 fixed at zero field (S_Weyl = 0 there), S_normal(13.5 T) would be 2.9 × 6.8 ≈ 20 µV/K, leaving about 5, not 14.4, for the Weyl term. The 2 K inset of Fig. 1c gives a still larger resistivity ratio (about 7.7).

**Literature.** None needed.

**Alternatives.** The fit may use a different rho(B) (another crystal or temperature) that the paper does not state; then the model does not use the measured sample's resistivity. A field-independent α0 is itself not what multiband transport gives (recalled).

**Standard practice.** Show rho(B) at the analysis temperature and list the parameters (P-2, P-18).

**Strongest reading.** A sum of two smooth curves can be made to follow S(B); the plotted decomposition does not follow from the stated formulae and data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1d,e, Fig. 2g
- **Would settle it:** The rho_xx(B) curve at 20 K used in the fit, the values of alpha0, c and gamma, and a refit in which S_normal is proportional to that curve.
- **Summary:** The plotted S_normal is not proportional to the resistivity implied by the paper's own S and PF: it rises 4.1 times while rho rises 6.8 times.

### E-04: Model agrees with experiment

**Claim (verbatim).** "Fig. 2g illustrates an excellent agreement between the magnetic field dependence of thermopower predicted by our phenomenological model (Stotal) and experimental measurements (Sexp) at 20 K." (p. 5, Fig. 2g)

**Internal evidence.** S_total and S_exp agree within about 1 µV/K up to 12 T; at 13.5 T S_total is 26.4 and S_exp 25.2, with opposite curvature.

**Literature.** None needed.

**Alternatives.** Any flexible two-term form may fit a smooth monotonic curve.

**Standard practice.** P-9.

**Strongest reading.** A fitted two-term curve follows the data over most of the range; this does not select the mechanism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2g
- **Would settle it:** Parameters, residuals and a comparison with a conventional model.
- **Summary:** The sum follows the data to about 1 µV/K, but is a fit with free parameters and departs at the highest field.

### E-05: Rising S_Weyl shows more Weyl points

**Claim (verbatim).** "the contribution from Weyl points (SWeyl) rises from zero, indicating that an increasing number of Weyl points contribute to the total thermopower." (p. 5, Fig. 2g)

**Internal evidence.** S_Weyl = cB^γρ(B) rises from zero by construction.

**Literature.** None needed.

**Alternatives.** Any non-linearity of the orbital response would be assigned to this term.

**Standard practice.** P-11.

**Strongest reading.** The residual of the assumed normal term grows with field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. 2g
- **Would settle it:** A calculated node count and thermopower against field.
- **Summary:** S_Weyl is an assumed power law in the fit; its growth counts nothing.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
