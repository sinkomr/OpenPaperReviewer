# Group C: Length scales and constants

No outside source was opened for this group except the paper's own Table 2. Standard values for Nb that are mentioned come from recall and are marked unverified; no negative verdict rests on them. All recomputations are mine, in CGS, with Phi0 = 2.0678e-7 G cm^2.

### C-01: BCS coherence length of about 122 nm

**Claim (verbatim).** "Thus, from the calculation made in 8 we come to a value inξ ≈ 1220 Å, which is a typical value for LTSC's." (Eqs. 6-8, pp. 15, 17)

**Internal evidence.** Eq. 6 is the BCS length xi0 = hbar v_F/(pi Delta) (the paper writes h). With v_F = 1e8 cm/s and 2 Delta = 3.52 kB Tc (the paper writes 3.5) the product xi0 x Tc is 1.38 um K, not "approx 1 um K" (about 27 % lower), giving 168 nm at 8.2 K against the paper's 122 nm. The order of magnitude is fine for a clean-limit estimate. Three issues: the formula gives the clean-limit pair size, not the Ginzburg-Landau length measured by Hc2 that the paper derives next (C-03) and these differ by a factor of 7 to 9 (122 nm against 13 to 19 nm) without comment; v_F = 1e8 cm/s is stated for "simple metals (Nb)" with Ref. [36], while Nb is a transition metal whose quoted v_F is several times smaller (recalled, unverified), which would shorten xi0; and the sample is not in the clean limit by the paper's own Hc2 value, so xi0 is not the length that governs it.

**Literature.** Not opened.

**Alternatives.** Not applicable.

**Standard practice.** A coherence length for a measured sample is taken from Hc2(T) (P-3, P-14).

**Strongest reading.** For v_F = 1e8 cm/s and Tc = 8.2 K the BCS clean-limit length is of order 100 to 170 nm; it is an estimate, not a property measured for this sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 6-8 (recomputed); Eq. 13 (C-03)
- **Would settle it:** xi from Hc2(T) near Tc, and a source for the Fermi velocity used.
- **Summary:** an order-of-magnitude clean-limit estimate, 27 % off its own inputs, and a different quantity from the measured sample's xi.

### C-02: "21 A greater than" the bulk Nb value

**Claim (verbatim).** "for the granular coupling temperature, which It is 21 Ågreater than the coherence length from bulk pure Nb to samples Cu10wt%Nb-10-01 and Cu20wt%Nb-11-02." (Eqs. 9-10, p. 17)

**Internal evidence.** The paper's own numbers give 1430 A - 1220 A = 210 A, not 21 A. And 1220 A is the value computed for these samples at Tc = 8.2 K (Eq. 8), not a bulk-Nb value; no bulk Nb value is stated. The step itself, xi x T = constant applied at TcJ = 7.01 K, treats TcJ (the temperature of phase coherence between grains) as if it were a pairing temperature.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Recomputable arithmetic (P-16).

**Strongest reading.** The difference between the two printed lengths is 210 A.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 17, Eqs. 8 and 10
- **Would settle it:** a corrected figure and a bulk-Nb reference value with its source.
- **Summary:** the stated difference is ten times too small for the printed values, and the comparison is not to bulk Nb.

### C-03: xi(2 K) = 187.5 A from Hc2 = 15 kOe

**Claim (verbatim).** "we haveξ 2(T)=187.5Å" (Eqs. 12-13, p. 18)

**Internal evidence.** Eq. 12 as printed is xi^2(T) = Phi0/(2 pi Hc2(T)) x (1 - T/Tc). With Hc2 = 15 kOe, T = 2 K and Tc = 8.2 K this gives xi = 129 A; without the factor it gives 148 A. The printed 187.5 A is not recovered either way (the result in Eq. 13 is blank in the PDF, and is printed as "xi^2 = 187.5 A", mixing a square and a length). The Ginzburg-Landau relation is xi^2(T) = Phi0/(2 pi Hc2(T)) with no (1 - T/Tc) factor; with the factor the expression is xi(0) extrapolated. Eq. 11, labelled Hc1J(T), is the Hc2 relation. The 15 kOe it uses has no stated criterion (B-04).

**Literature.** Standard Ginzburg-Landau relation (recalled).

**Alternatives.** A different Hc2 criterion or temperature scaling might give 187.5 A, but none is stated.

**Standard practice.** Recomputable derived quantities (P-16, P-4).

**Strongest reading.** From the printed inputs xi is between 129 and 148 A, not 187.5 A.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Eqs. 12-13, p. 18 (recomputed)
- **Would settle it:** the calculation behind Eq. 13 and the Hc2 criterion.
- **Summary:** the printed length is not recovered from the printed formula and inputs.

### C-04: xi_J = 1248 A for the intergranular coupling

**Claim (verbatim).** "we haveξ J ( T =2 K ) =1248 Å" (Eq. 14, p. 18)

**Internal evidence.** The same relation applied to Hc2J = 199.25 Oe gives 1285 A without the factor and 1118 A with it; 1248 A is within 3 % of the first. The step takes the field at which intergranular coupling ceases (B-04) as a depairing field of a coherence length of the Josephson network (the review's term). No theory is given for why a decoupling field of an array of weak links obeys the single-superconductor relation. The following text ("the vortices lattice ... favors the organization of quadrangular of this Abrikosov lattice, whose lattice parameter varies with B^-1/2. And, if the lattice parameter increases, the phase coherence length of Psi decreases") does not follow from the number and is not tied to it.

**Literature.** None opened.

**Alternatives.** Hc2J may be a penetration field of the critical state (B-04).

**Standard practice.** A new length scale needs a stated model (P-11).

**Strongest reading.** Applying the single-grain relation to Hc2J gives 1.1 to 1.3 um; its physical meaning is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Eq. 14, p. 18 (recomputed)
- **Would settle it:** a model relating Hc2J to a coherence length of the weak-link network, and a second measurement of it.
- **Summary:** the number follows from the relation but the relation is not shown to apply to Hc2J.

### C-05: lambda0 = 535 A and kappa = 2.858

**Claim (verbatim).** "So wewill use the mean of these two values" (Eqs. 15-18, p. 19)

**Internal evidence.** lambda0 is the mean of a free-electron estimate (600 A) and the Table 2 value for Nb (470 A). Averaging an assumed-density estimate with a literature value does not measure lambda for these samples. With n_s = 1e22 cm^-3 and the electron constants in CGS I get 532 A, not 600 A (the paper uses e = 1.6022e-19 C in a CGS formula). Eq. 17 prints "53,594 nm approx 53.594 nm" and then 535.94 A; the temperature factor (2/8.2)^4 gives a correction of 0.2 %, so 536 A is right for lambda0 = 535 A. kappa = 535.94/187.5 = 2.858 is arithmetic on a lambda that is assumed and a xi that is not reproduced (C-03); with xi = 129 to 148 A the same lambda gives kappa = 3.6 to 4.2.

**Literature.** Table 2 gives lambda for Nb as 470 A (C-009, Blatter; record matched only, table not opened).

**Alternatives.** lambda is increased in dirty or inhomogeneous samples; no measurement of it is shown.

**Standard practice.** lambda measured by mutual inductance or muon spin rotation, not assumed (P-3, P-5).

**Strongest reading.** For lambda0 between about 470 and 600 A, kappa is of order 3 to 4 using xi from Hc2; neither number is a measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Eqs. 15-18, Table 2, p. 19 (recomputed)
- **Would settle it:** a measurement of lambda(T) on the samples.
- **Summary:** lambda and kappa come from an average of an estimate and a table value, not from the samples.

### C-06: "very small differences" from pure Nb

**Claim (verbatim).** "we will realize that there are very small differences in the values ofλ" (p. 19)

**Internal evidence.** The paper compares with "the results for the pure Nb [38] and [36]" but gives no pure-Nb xi or kappa. The paper's Table 2 (attributed to [38], [39]; not checked against them) lists lambda = 470 A for Nb, 12 % below 535.94 A (535.94 A is 14 % above 470 A). A pure-Nb kappa of order 1 (recalled, unverified) would make 2.86 a factor of about 2 to 3 away.

**Literature.** C-009 (metadata) for Table 2.

**Alternatives.** Not applicable.

**Standard practice.** A comparison states both sets of values (P-14).

**Strongest reading.** No comparison is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03, C-05
- **Basis:** paper: p. 19 (no pure-Nb xi or kappa given)
- **Would settle it:** the reference values of xi, lambda and kappa for pure Nb with sources.
- **Summary:** the comparison is stated without the numbers it compares.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (for C-05, C-06)
- Registry changes made in this phase: none
