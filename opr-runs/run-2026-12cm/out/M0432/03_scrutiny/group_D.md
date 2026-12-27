# Group D: Substrate interpretation

### D-01: more severe on SiO2

**Claim (verbatim).** "This issue is more severe in wires on SiO₂/Si than on bare Si" (abstract)

**Internal evidence.** The one SiO2 wire has 2-7 times the excess noise of the one Si wire at 3-20 K (C-05). The difference is far larger than the reading or statistical errors.

**Alternatives.** One device per substrate, from different fabrications, with resistances 635 and 525 Ω; the Si wire's origin is unclear (E-02). Below about 20 K the SiO2 wire also shows excess noise at zero bias (A-05).

**Strongest reading.** The measured SiO2 wire heats much more than the measured Si wire. "Wires" as a class is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 8, 9, Table 1
- **Would settle it:** Wires co-fabricated on both substrates, several per substrate.
- **Summary:** True of the one pair measured; one wire per substrate.

### D-02: difference must come from SiO2

**Claim (verbatim).** "Therefore, the difference in excess noise and hence electronic heating between the two devices must result from the amorphous SiO2 layer." (p. 22)

**Alternatives.** Film or grain differences between depositions (which change Γ and boundary transmission), the 21% resistance difference, a different width or thickness (Si wire not imaged), pad differences. The SiO2 layer is the most likely cause given its low thermal conductivity, but "must" needs co-fabricated controls.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, p. 22
- **Would settle it:** Co-deposited wires on the two substrates on one day.
- **Summary:** SiO2 is a plausible cause; fabrication differences are not excluded.

### D-03: not purely interfacial

**Claim (verbatim).** "Interestingly, the relative difference in excess noise at high bias becomes larger with increasing 𝑇: , suggesting that this is unlikely to be from a purely interfacial boundary resistance." (p. 22)

**Check.** A ratio of noise between two stacks mixes the thermal path of both, the electron-phonon step, and T_e(T_ph) nonlinearity, so its temperature dependence does not isolate the SiO2 term. No estimate of either an interfacial or a bulk SiO2 resistance is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 22
- **Would settle it:** Extract thermal conductance against T for each device and compare with bulk and boundary estimates.
- **Summary:** The ratio trend alone does not separate bulk from interface resistance.

### D-04: toy model agreement

**Claim (verbatim).** "Adding this one adjustable parameter greatly improves agreement with the data." (p. 23, Fig. 10 caption; Sec. V)

**Internal evidence.** Fig. 10 shows close agreement at 5 and 30 K. The other four temperatures are not shown. The caption writes the parameter as a(T_0), and a is 1.5e7 at 5 K and 1.02e7 K²/W at 30 K, so there is one new parameter per temperature. The text calls the model empirical (p. 22).

**Recomputed.** 30 K, 169 µA: aIV ≈ 190 K², T_ph = 33.0 K, and electron-phonon drop T_e − T_ph ≈ 0.06 K. At 5 K: T_ph = 17.3 K, T_e = 18.0 K. The fit is nearly all T_ph; Γ is hardly constrained (the 4, 5 and 6e9 curves overlap). So the agreement cannot confirm the assumed e-ph step, and the conclusions' "two adjustable parameters" (with Γ assumed, not fitted) says more than the data fix.

**Alternatives.** Any heating of the whole environment (substrate, chip, leads) of the form T² = T_0² + aP gives the same curve; Henny et al. used this form for substrate heating, with a = 1.3e5 K²/W measured on a monitor wire [C-003].

**Strongest reading.** A lattice temperature of that empirical form reproduces the SiO2 data at 5 and 30 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 10; C-003
- **Would settle it:** Fit all temperatures with one G(T) law and show them; report the a(T) values and uncertainties.
- **Summary:** Agreement is shown at 5 and 30 K only, with a separate a at each; Γ is not constrained.

### D-05: a(T) matches SiO2 conductivity

**Claim (verbatim).** "This relative change in 𝑎 is approximately consistent with the reported change in thermal conductivity of amorphous SiO2 over this temperature range[38]" (p. 23)

**Check.** No conductivity values are given. T_ph² − T_0² = aP at small P means a thermal conductance G = 2T/a: 6.7e-7 W/K at 5 K and 5.9e-6 W/K at 30 K, a factor 8.8. A single κ(T) obeying this form would make a independent of T_0. The comparison must therefore be between 8.8 and κ(30 K)/κ(5 K), not between a values (1.5/1.02 = 1.5). Ref. [38] could not be opened [C-009].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 23
- **Would settle it:** Compare G(T) = 2T/a with stated κ(T) values and geometry.
- **Summary:** No numbers; the ratio of a is not the ratio of conductances.

### D-06: interface must be considered

**Claim (verbatim).** "implying that interfacial thermal conduction must be considered in the thermal path even at comparatively high temperatures" (abstract)

**Internal evidence.** The paper shows that the thermal path below the wire matters. It does not isolate an interface: the body argues the SiO2 difference is unlikely to be purely interfacial (D-03), and the conclusion blames the SiO2 layer.

**Alternatives.** Bulk SiO2 spreading resistance, chip-to-stage heating (no monitor thermometer, P-21; Henny et al. measured it that way [C-003]), contact-pad heating.

**Standard practice.** An on-chip monitor wire under bias of the device.

**Strongest reading.** The thermal path from the wire to the bath, including the oxide, must be considered at 20-40 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract, p. 22; C-003
- **Would settle it:** Monitor-wire thermometry and oxide-thickness series.
- **Summary:** Thermal path matters; an interfacial origin specifically is not isolated.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
