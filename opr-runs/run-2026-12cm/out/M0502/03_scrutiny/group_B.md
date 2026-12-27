# Phase 3: Group B, Model and calculations

### B-01: Potential amplitudes of the model

**Claim (verbatim).** "The potential parameters, estimated from the carrier density data (see Supplemental Material Section III A), are given by" (Methods, p. 7; Eqs. S2-S3)

**Internal evidence.** The text on p. 33 takes D = m*/(πħ²). Bilayer graphene has m/(2πħ²) per spin and per valley [C-004], hence D = 2m*/(πħ²) with fourfold degeneracy, which the paper itself uses for miniband filling. Recomputing: ħ²πn/m* = 64.6 meV for n = 1.348e16 m^-2 (the paper's value); with g = 4 it is 32.3 meV, and 10.2 meV of modulation becomes 5.1 meV. Also, an electrostatic potential is not in general the Fermi-energy equivalent of the induced density. The cited "Section III A" does not exist.

**Literature.** McCann and Koshino [C-004] give the degeneracy.

**Alternatives.** —

**Standard practice.** Potentials from a self-consistent electrostatic calculation.

**Strongest reading.** The amplitudes are effective fit parameters, scaled further by a chosen α.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 33, Eqs. S1-S3; C-004
- **Would settle it:** Recompute with g = 4 or from self-consistent electrostatics.
- **Summary:** Energies are converted with a density of states half that of bilayer graphene, doubling every amplitude.

### B-02: Band reconstruction with V_SL

**Check.** As a statement about the model this is what Figs. 1 and S26-S27 show. The sizes carry the problems of B-01 and the free parameter α.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The qualitative trend follows from the model as defined.

### B-03: Chemical potential in the calculated maps

**Claim (verbatim).** "both the band dispersion and the chemical potential evolve simultaneously as VT G and VSL are varied; hence, they were self-consistently updated for each pair (VT G , VSL )" (Results, p. 3)

**Internal evidence.** Eq. S4 sets µ = ħ²πn/m*. The six values marked in Fig. S30 equal 70.6 meV/V × (V_TG - V_D): -17.66 meV at -0.25 V (V_SL = 2 V), -35.32 at -0.5 (2 V), -42.38 at -0.6 (3 V); at -0.3 V, -21.19 meV for both V_SL. This is Eq. S4 with c = 2.36e-3 F/m^2: a free parabola with twofold degeneracy, independent of the computed bands. The supplement says screening self-consistency "lie[s] beyond the scope", and no state counting is described.

**Literature.** —

**Alternatives.** A numerical count of band states would give µ that stalls in gaps and depends on V_SL; the plotted values do not.

**Standard practice.** µ(n) from integrating the computed density of states (P-13).

**Strongest reading.** Bands and µ were both recomputed for each gate pair (that part holds), but µ came from a band-independent formula, so nothing was made self-consistent with the bands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. S4, Fig. S30, p. 34
- **Would settle it:** The code that sets µ, or µ(n) from the integrated band density of states.
- **Summary:** The marked µ values are Eq. S4: linear in V_TG - V_D, equal at equal V_TG - V_D for both V_SL, and not taken from the computed bands.

### B-04: Calculated maps agree with experiment

**Claim (verbatim).** "the principal qualitative features exhibit excellent agreement between theory and experiment" (Results, p. 3; Fig. 2g-j)

**Internal evidence.** With n_s = 4/A = 1.85e15 m^-2 for a 50 nm triangular lattice and c = 2.36e-3 F/m^2, one filled miniband is 0.125 V of top gate. Point I of Fig. S30 (V_TG - V_D = -0.25 V) is n = -2.0 n_s, two full minibands of holes, yet µ is drawn in the central gap, whose width (about 24 meV) matches the interlayer difference of Eqs. S2-S3, so it is neutrality. In a band calculation each miniband gap stays at an integer multiple of n_s, within its own width divided by e (tens of mV), not on lines fanning over hundreds of mV. The slanted lines arise from reading growing gap energies against a fixed parabola (B-03). The measured maps (Fig. 2h,j) also use different colour scales (100 and 10 kΩ) and are compared by eye.

**Literature.** Fourfold degeneracy [C-004]; peaks at multiples of four carriers per cell in gate-defined superlattices [C-001], [C-002], [C-003].

**Alternatives.** None rescues the maps as computed.

**Standard practice.** Band-counted filling (P-13).

**Strongest reading.** The paper claims only qualitative agreement (p. 3; SI II.C). The model's electron-hole asymmetry and its reversal with the sign of V_SL do not depend on µ. But matching them to IS2 and IS3 assumes those are miniband gaps (C-04), and the maps shown do not place gaps correctly.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S30, Eq. S4; C-004
- **Would settle it:** Recompute Figs. 2g,i with µ(n) from the band density of states.
- **Summary:** The calculated gap features are placed by a µ(n) that ignores the bands; band counting keeps miniband gaps near fixed density, unlike the data.

### B-05: Electron-hole asymmetry of the model gaps

**Check.** At 5 V the gap to the next band is about 10 meV below and about 2 meV above (read ±2 meV). The inference in the next sentence, that this explains the weaker IS3 peak, depends on the peaks being miniband gaps (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in the plotted bands.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
