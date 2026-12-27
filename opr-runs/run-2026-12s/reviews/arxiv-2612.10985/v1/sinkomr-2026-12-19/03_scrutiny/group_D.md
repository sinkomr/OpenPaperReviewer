# Group D: High-field and intermediate-field regimes

### D-01: Fractional-filling peaks and B0

**Claim (verbatim).** "The critical current decreases as a function of the applied magnetic field, but shows peaks where the filling factor f = B/B0 fulfills the aforementioned condition of being a fractional number f = p/q." (Sec. V, p. 4; Fig. 3a)

**Internal evidence.** Fig. 3a is one Au device (N = 40, M = 20, 500 mK, a = 200 nm). B0 = Phi0 / a^2 = 2.068e-15 / 4e-14 = 51.7 mT, as stated. The dV/dI map shows clear dips (Ic peaks) at f = 0, -1 (about -52 mT) and -2 (about -104 mT), within the +-2 mT reading uncertainty of the predicted positions. The fractional filling lines (-1/3, -1/2, -2/3, -3/2, ...) are drawn as dashed guides; features at them are not clearly visible by eye in the map as printed. The map covers B from about -110 to +30 mT (one sign mostly). The text says "very good agreement between the measured and predicted value of B0"; no uncertainty is stated.

**Literature.** Frustration peaks at f = p/q in arrays are standard ([22], [23], records match; not opened).

**Alternatives.** Not needed for a standard effect.

**Standard practice.** Overlaying the predicted positions is fine; showing line cuts of Ic(B) at the fractional positions would show whether they are resolved (P-3).

**Strongest reading.** For this Au device, Ic is enhanced at f = -1 and -2, and B0 agrees with Phi0/a^2 to about 4%; the fractional peaks are not distinguishable in the displayed map.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Sec. V
- **Would settle it:** line cuts of Ic(B) from Fig. 3a at the fractional positions with the peak positions and uncertainties.
- **Summary:** Integer-f features match B0 within about 4%; the fractional features are not visible in the map shown.

### D-02: High-field physics unchanged for all devices

**Claim (verbatim).** "This physics remains unchanged for our devices." (Sec. VII, p. 7)

**Internal evidence.** The only high-field data are Fig. 3a (one Au device). No TI device is shown at high field, and no comparison is made with arrays without a hole (the "unchanged" benchmark) beyond the statement that the peaks sit at f = p/q (D-01).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** One sample is not a basis for a statement about all devices (P-20).

**Strongest reading.** For the Au 40/20 device the high-field Ic features at f = -1 and -2 follow the plaquette lattice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3a; Sec. VII
- **Would settle it:** high-field maps of the other devices, TI included.
- **Summary:** Shown for one Au device only.

### D-03: Periodicity lost once vortices enter the array

**Check.** Fig. 3b (outside about -4 to +3.4 G) shows an irregular background falling from about 580 to about 270 uA at 10 G, with bumps rather than a regular period; Suppl. Fig. S11a (N = 66, M = 46) shows regular oscillations to nearly 8 G because more hole vortices fit before plaquettes fill. The statement matches the example shown and is a description.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3b shows an aperiodic, falling background outside the low-field window.

### D-04: Large beta_L can give a plateau

**Claim (verbatim).** "The plateau can arise when arrays have a large screening parameter βL." (Sec. VI, p. 6; Suppl. Sec. K)

**Internal evidence.** Suppl. Fig. S11b (N = 66, M = 46, simulation) shows the envelope flattening with increasing beta_L: Ic declines by about 16% over f = 0 to 0.018 at beta_L = 0 and by about 8% at beta_L = 0.25, about 2% at beta_L = 1 (read, +-1%). The cited MgB2 precedent [27] was not reachable (E-08). The paper presents this as a possible cause.

**Literature.** [27] (C-006): could not be read.

**Alternatives.** Disorder and the weak spots described in Sec. VI also flatten the top.

**Standard practice.** A simulation showing the effect is adequate for "can arise".

**Strongest reading.** In the simulations a larger beta_L flattens the Ic(f) envelope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Suppl. Fig. S11b
- **Summary:** S11b shows a flatter envelope for larger beta_L.

### D-05: The Au devices have a significant beta_L

**Claim (verbatim).** "If we consider the Au devices with their significant βL value this can a plausible explanation for our plateau as well." (Sec. VI, p. 6)

**Internal evidence.** The paper gives no beta_L. Suppl. Sec. I gives L = 1.9 pH (recomputed from its formula 2 pi r mu0 ln(r/s), r = 141 nm, s = 25 nm: 1.93 pH). That formula differs from the thin circular-loop result mu0 r (ln(8r/s) - 2), 0.32 pH for the same r and s; a numerical Neumann integral by the reviewer gives 0.37 pH; Ref. [S6] was not opened, so this is the reviewer's calculation, not a source. The junction critical current follows from the measured Ic: about 580 uA at f = 0 (Fig. 3b) over the 20 junction rows open at the hole, at least 29 uA each (37 uA with the current sharing of the paper's own simulation, Fig. S10). beta_L = 2 pi L Ic / Phi0 = 5.77e3 A^-1 x Ic: about 0.17 to 0.21. For the N = 66, M = 46 device (Ic about 62 uA, simulated Ic(0) 0.73 of the ideal sum, Fig. S11b) about 0.03. TI devices (Ic about 1 uA): below 0.001. So the Au beta_L is two orders above the TI devices' and about 0.1 to 0.2. In S11b beta_L = 0.25 flattens the envelope partly, not fully.

**Literature.** None needed (the definition is the paper's, Suppl. Eq. S6).

**Alternatives.** Disorder; kinetic inductance is not estimated.

**Standard practice.** State Ic per junction and L with their source (P-26).

**Strongest reading.** The Au devices have a larger beta_L than the TI devices, of order 0.1 to 0.2 by the paper's own numbers; whether that is "significant" for the plateau is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. Sec. I; Fig. 3b; Suppl. Fig. S11b; calculation in this block
- **Would settle it:** Ic per junction and the inductance used, and a simulation at the stated beta_L next to the plateau device.
- **Summary:** The paper gives no beta_L; its numbers give about 0.1 to 0.2, larger than the TI devices' but modest.

### D-06: Rings no longer contribute at intermediate field

**Claim (verbatim).** "We therefore think that within this regime, there are rings of the array that no longer contribute to the effective area." (Sec. VI, p. 6)

**Internal evidence.** No period is extracted for the intermediate-field oscillations; the text says the period is slightly larger and "does not match any particular area", then proposes the ring scenario. No simulation or data analysis is shown for it, and the ring model it relies on (Eq. 1) is contradicted by the paper's simulations (C-02).

**Literature.** None.

**Alternatives.** Disorder, lead-region screening and partial vortex entry (the other mechanisms named in Sec. VI) would give the same appearance.

**Standard practice.** A hypothesis stated as such is acceptable; testing needs a number.

**Strongest reading.** A hypothesis, marked "we think", with no test shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Sec. VI, p. 6
- **Would settle it:** the extracted intermediate-field periods and a simulation that removes rings.
- **Summary:** A stated hypothesis with no period, test or simulation.

### D-07: Plaquette vortices cause multiple switching transitions

**Claim (verbatim).** "in the intermediate field regime we showed how the appearance of vortices in the plaquettes leads to multiple switching transitions of segments of the array before all plaquettes are dissipative." (Sec. VII, p. 7)

**Internal evidence.** Figs. 4a, 4c and S8 show Au devices with several steps in dV/dI between the fully superconducting and the fully resistive state, and the TI devices (Fig. 4b, d) a single sharp edge. The link to vortices entering particular plaquettes is argued in Sec. VI ("Such weak spots in the array can allow vortices to enter specific plaquettes earlier") and flagged there as a suspicion ("We suspect that redistribution of the funneled current..."). No simulation of partial states and no imaging is shown.

**Literature.** Not needed.

**Alternatives.** Disorder and the lead region produce segmented switching without a vortex-entry picture; heating at 500 mK-1 K with 600 uA is not excluded.

**Standard practice.** A mechanism claimed with "showed" needs a test (P-8, P-13).

**Strongest reading.** Multiple switching transitions are observed in several Au devices; vortex entry into specific plaquettes is a plausible explanation that the paper does not test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Suppl. Fig. S8; Sec. VI
- **Would settle it:** a simulation or scanning-probe image of the partially resistive state in one device.
- **Summary:** The steps are observed; "showed how" outruns a mechanism the body calls a suspicion.

### D-08: beta_L larger than 1

**Claim (verbatim).** "A value of βL > 1 is also consistent with what we discussed in the main text and Sec. I of the appendix." (Suppl. Sec. K, p. 22)

**Internal evidence.** Sec. I gives L = 1.9 pH and no beta_L. beta_L > 1 needs 2 pi L Ic / Phi0 > 1, i.e. Ic per junction above 173 uA (Phi0 / (2 pi x 1.9 pH)). The Au 40/20 device carries about 580 uA over 20 open rows (Fig. 3b): at least 29 uA per junction, 37 uA with the current sharing of the paper's own simulation (Ic(0) = 0.39 against the ideal 20/40 = 0.5, i.e. 0.78, Fig. S10; normalisation assumed as in Fig. 2), a factor 4.7 to 6 below 173 uA. The N = 66, M = 46 device (the subject of Fig. S11) carries about 62 uA (Fig. S11a, +-2); the simulation gives Ic(0) = 0.73 (beta_L = 0) and 0.66 (beta_L = 1) of the ideal sum (0.222 and 0.200 against 20/66, Fig. S11b), i.e. 4.2 to 4.7 uA per junction, a factor 37 to 41 below (56 without the sharing factor). So the array would have to carry a fifth to a fortieth of its ideal sum, or L be 5 to 40 times larger than 1.9 pH (calculations in 07_verification.md, section 2). The authors' own estimate is inconsistent with beta_L > 1.

**Literature.** Not needed.

**Alternatives.** A larger inductance (kinetic, mutual) is not estimated. Likely reply: weak spots and crowding at the hole corners reduce the array current, and 1.9 pH is "conservative". Answer: the sharing factors come from the authors' own simulations, which contain the crowding; s enters L only through ln(r/s), so a ten times thinner wire raises L by 2.3, not 5 to 40; Suppl. Sec. K does not say which Ic or L gives beta_L > 1; a strongly disordered array would not show the 50 regular oscillations of Fig. S11a.

**Standard practice.** P-26.

**Strongest reading.** With the paper's inductance and measured currents, beta_L is of order 0.03 to 0.2, not above 1, for any current sharing seen in the paper's simulations.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Suppl. Sec. I (L = 1.9 pH); Fig. 3b; Suppl. Fig. S11a; Suppl. Fig. S11b
- **Would settle it:** the per-junction Ic and the full inductance used, with the beta_L they give.
- **Summary:** Suppl. Sec. I's L and the measured Ic give beta_L of about 0.03 to 0.2; reaching 1 needs 5 to 40 times more current or inductance.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-07
- Registry changes made in this phase: added D-08 (finite-inductance statement in Suppl. Sec. K)
