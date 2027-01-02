## Group E: Transport model and thermal mechanism

### E-01: electrons as primary carriers

**Claim (verbatim).** "Given that electrons are the primary energy carriers in the Au/Bi1-xSbx system, this TIS-mediated electronic pathway may meaningfully contribute to interfacial thermal conduction." (p. 5)

**Internal evidence.** The paper's interlayer sample tests this premise. A 10 nm Al2O3 film blocks direct electron transfer, yet G is 6.88 against 7.55 MW m-2 K-1 at 91 K (ratio 0.91), 7.45 against 7.60 at 150 K, and 9.42 against 8.92 at 270 K (Fig. 4B-C). Adding a series layer cannot raise G if the original channel is otherwise unchanged. The authors could reply that the oxide changes phonon transmission too: interlayers and bonding changes can raise G (p. 3), and a phonon part is not excluded (p. 12). The data therefore do not disprove the premise, but an interface that keeps at least 90% of G with electron transfer blocked is not shown to be electron-dominated.

**Literature.** The paper's eDMM reference concerns metal-metal interfaces [C-006].

**Alternatives.** Phonon transmission, and metal electron to phonon coupling, carry most of G. A cancelling improvement of phonon transmission by the oxide is possible but not demonstrated.

**Standard practice.** Separate the phonon contribution by a diffuse-mismatch estimate or an interlayer series (P-4). No phonon estimate is given.

**Strongest reading.** Electrons may carry some fraction of G; the paper's data bound the part removed by the oxide at about 10% or less.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5, 12, Fig. 4B-C
- **Would settle it:** a phonon conductance calculation and an interlayer thickness series.
- **Summary:** No evidence for electron dominance is given, and an electron-blocking oxide barely lowers G.

### E-02: eDMM expressions

**Claim (verbatim).** "Because the functional form of Gee2 depends on the interface band dispersion, separate expressions are obtained for the linear S1 branch (Gee2,Sl), the parabolic electron pocket near M (Gee2,Sl’) and the hole pocket (Gee2,S2)" (pp. 10-11)

**Internal evidence.** Eq. (8) follows from the metal-metal diffuse-mismatch form when one side dominates. The parabolic pockets are written with a 2D dispersion (Eq. 17) but given a 3D bulk density of states with a three-fold factor (Eqs. 18-19). A 2D parabolic band has an energy-independent density of states m*/(2 pi hbar^2) per spin-degenerate valley, so the linear dependence of Eqs. (3)-(4) on (EF - EC) comes from mixing dimensions, and the 3D mass is not defined for a surface band. The linear S1 branch is converted to 3D with a de Broglie length, an unvalidated assumption. The bulk L term uses six valleys (p. 22); Bi has three L pockets, which halves Gee1.

**Literature.** The two-sided impedance form is that used for metal-metal interfaces [C-006]; no source for the surface-state version is given.

**Alternatives.** A sheet-conductance formulation for a 2D channel.

**Standard practice.** Dimensionally consistent density of states (P-8).

**Strongest reading.** A heuristic scaling of conductance with assumed state densities.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (3), (10), (17)-(19)
- **Would settle it:** a derivation using 2D densities of states and a stated interface thickness.
- **Summary:** Surface pockets are assigned a bulk 3D density of states.

### E-03: parabolic pockets are the primary channels

**Claim (verbatim).** "Notably, the S1’ and S2 channels are over an order of magnitude more conductive than the L-band (Gee1) and the linear S1 branch (Gee2,S1). These results indicate that the parabolic interface pockets serve as the primary channels for interfacial thermal transport." (p. 11)

**Internal evidence.** The estimates are 14 (S1') and 8.3 (S2) MW m-2 K-1 at 80 K. The two act in parallel, so the electronic conductance would be about 23, while the measured total is 7.5-8.5. With the paper's approximation G_total = G_ee, the model exceeds the data threefold. The energies EF - EC and EV - EF used are not given; from Eqs. (3)-(4) and the quoted masses they must be about 8.5 and 2.8 meV. The ratio "over an order of magnitude" is 6 for S2 over S1 (8.3/1.3).

**Literature.** Band parameters are said to come partly from ref. 64 [C-011], abstract only.

**Alternatives.** A slow step in series would reconcile the numbers but contradicts the stated approximation.

**Standard practice.** List inputs and compare the predicted total with the measurement (P-2, P-8).

**Strongest reading.** Order-of-magnitude estimates that do not close against the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 11, Fig. 4B
- **Would settle it:** a table of all inputs with uncertainties and a predicted G(T) overlaid on the data.
- **Summary:** The predicted channel conductances are about three times the measured total.

### E-04: thermal crossover mechanism

**Claim (verbatim).** "the non-monotonic T dependence of G[001] can be understood as a thermally driven crossover in the dominant interfacial transmission pathway." (pp. 11-12)

**Internal evidence.** (1) Eqs. (2)-(4) are linear in T: from 90 to 120 K they predict a 33% rise, against about -1% (x = 11%) and +4% (x = 13%) measured. (2) The "sharp" onset is a Fermi tail: with EF at mid-gap the occupation at the band edge is 9.5% at 80 K and 18% at 120 K, a smooth change. (3) The x = 13% gap is 20.9 meV, not 31.1; the same argument puts its onset near 80 K, but its dip is at 122-129 K. (4) Opening an additional parallel channel cannot lower a conductance unless the existing channel loses more; no estimate of that loss is given, and the L channel is said to carry only 0.26. No model curve is compared with the data.

**Literature.** No source shows a suppression of this kind.

**Alternatives.** Fit-input or heating artefacts (C-02); a phonon-related feature near the Bi-Sb Debye scale (speculation, not tested).

**Standard practice.** A quantitative G(T) prediction (P-4, P-6).

**Strongest reading.** A qualitative hypothesis that the data do not test.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 11-12, Figs. 2C, 4B
- **Would settle it:** a calculated G(T) for both compositions with the same inputs, reproducing the dip position and size.
- **Summary:** The paper's own equations and gaps do not predict the observed dip.

### E-05: T-band above 220 K

**Claim (verbatim).** "Given their large effective mass and DOS (64, 67), the onset of T-band involvement drives a rapid increase in G[001] above 220 K" (p. 12)

**Internal evidence.** No T-band energy at these compositions and no estimate of its conductance are given. The Bi97Sb3 control also steepens above about 220 K (D-04). The authors could reply that a bulk T-band would act in that crystal too; the upturn is then consistent with their account but does not test it.

**Literature.** Refs. 64 and 67 concern the band structure of the group-V semimetals [C-011]; ref. 67 was not opened.

**Alternatives.** Bulk phonon or input-parameter effects common to all samples.

**Standard practice.** P-4.

**Strongest reading.** A possible contribution, untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12, Fig. 4C
- **Would settle it:** T-band positions against x and T with a conductance estimate.
- **Summary:** Asserted without a T-band energy or conductance estimate.

### E-06: bare-surface parameters under Au

**Claim (verbatim).** "The use of these bare-surface parameters is supported by ARPES studies on the related TI Bi2Se3, which show that the topological surface dispersion persists under Au contact, at least at the coverages probed (65)." (p. 11)

**Internal evidence.** The paper's films are 100 nm and continuous; its I-V is ohmic. The paper limits its statement to "the coverages probed", but the estimates and conclusions built on these parameters do not carry that limit.

**Literature.** Ref. 65 does report that the Bi2Se3 surface state stays visible up to 45 angstrom of Au, but Au grows there as islands, the Dirac point shifts by about 50 meV, and interface chemistry occurs [C-004]. Island growth leaves uncovered surface, which ARPES can see. Ref. 53 finds a sharp Dirac cone only for weak coupling, replaced by a metal-induced continuum for good contacts [C-003]. A 50 meV shift exceeds the meV-scale Fermi energies the estimates use.

**Alternatives.** Hybridisation or band bending changes EF - EC under the Au by far more than the energies used.

**Standard practice.** Measure or calculate the spectrum under the metal used (P-12).

**Strongest reading.** In a different TI, surface states survive some Au island coverage with a shifted Dirac point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004, C-003
- **Would settle it:** photoemission or DFT for a continuous Au film on Bi-Sb(111).
- **Summary:** The source does not support carrying meV-scale parameters to a buried Au contact.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-04
- Registry changes made in this phase: none
