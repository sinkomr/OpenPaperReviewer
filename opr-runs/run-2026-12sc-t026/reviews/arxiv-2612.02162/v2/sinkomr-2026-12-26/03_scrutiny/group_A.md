# Scrutiny, group A: Samples, charge transport and Hall response

### A-01: Channel unresolved

**Check.** Standard framing of the field; the Colloquium [C-001] and the companion theory preprint [C-007] both describe the metal as without an agreed theory.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Introduction, p.2; C-001; C-007
- **Summary:** Accepted open problem.

### A-02: Bose metal defined

**Check.** Textbook definition of the proposed phase; consistent with the sources opened [C-001, C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-007
- **Summary:** Standard definition.

### A-03: Prior reports of 2e, zero-Hall metals

**Check.** Ref. 6 (preprint) reports h/2e oscillations and zero Hall resistance in nanopatterned YBCO; ref. 4 (preprint) reports a zero-Hall metal in InOx and TaNx [C-002, C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Summary:** Refs 4 and 6 report it.

### A-04: Etch dose tunes R_N, onset unchanged

**Check.** Fig. S2c shows the family of R(T) curves with R_N from about 2.5 to 20 kOhm and resistive onsets all near 80-90 K. The link (rather than island) origin is the standard reading for this geometry [C-002] and is not imaged here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. S2c; C-002
- **Summary:** Fig. S2c shows the tuning.

### A-05: Oscillation period is h/2e per cell

**Check.** Recomputed: h/2e / S = 2.068e-15 Wb / 9.2e-15 m^2 = 0.2248 T; triangular cell (sqrt(3)/2)(103 nm)^2 = 9188 nm^2. Fig. S2d shows minima at integer B/B0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. Fig. S2d
- **Summary:** Arithmetic and figure agree.

### A-06: Oscillations rule out fermion carriers

**Claim (verbatim).** "These ℎ/2𝑒𝑒 oscillations directly rule out fermionic degree of freedom as the charge carriers in nanopatterned YBCO films" (Methods, p.14)

**Internal evidence.** Fig. S2d shows h/2e oscillations in sample AM from 70 K to 2 K. Read from the panel, the peak-to-valley modulation at 10 K is about 40-100 Ohm, against a zero-field sheet resistance of roughly 1 kOhm (Fig. S5c), so a few per cent to about 10 per cent of R. The amplitude at 2 K is smaller than at 10-30 K.

**Literature.** Refs. 6 [C-002] establishes from such oscillations that Cooper pairs participate in transport; its wording is participation, not exclusion of other carriers.

**Alternatives.** A resistance made of a phase-coherent pair channel in parallel or series with a quasiparticle channel gives the same h/2e oscillation. A periodic modulation of a few per cent cannot exclude the second channel; nothing else in the paper does (see D-10).

**Standard practice.** A carrier-type exclusion needs the oscillating fraction related to the total conductance, or a probe that isolates the non-oscillating part (P-13).

**Strongest reading.** Charge-2e pairs take part in transport in sample AM; single-flux-quantum-per-2e periodicity shows their phase is coherent around at least one unit cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. S2d, S5c; C-002
- **Would settle it:** A measurement that bounds the fermionic conductance, for example the Lorenz ratio proposed in ref. 41 [C-007].
- **Summary:** Oscillations show pairs take part, not that no fermions do.

### A-07: Hall vanishes above T_N0

**Claim (verbatim).** "the Hall coefficient also vanishes at a temperature slightly higher than" (p.5; Fig. 2a, Supp. Fig. S4)

**Internal evidence.** Fig. 2a: R_xy(B) flat within a noise band of about 0.2 Ohm at the lowest temperature shown (40 K). Figs. S4a,b: R_xy reaches zero at 40 K at 9 T and 3 T. With R_sheet of several kOhm this bounds tan(theta_H) below about 1e-4.

**Literature.** Zero Hall resistance over a range of T in the same kind of film is reported in ref. 6 [C-002].

**Alternatives.** Contact misalignment is removed by antisymmetrization (Methods).

**Standard practice.** Antisymmetrized in B (P-4).

**Strongest reading.** R_xy is zero within resolution below about 40 K in sample AM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Supp. Fig. S4; C-002
- **Summary:** Shown within the noise of Fig. 2a.

### A-08: Hall vanishes 10 K above Nernst

**Claim (verbatim).** "In our AM sample, the Hall resistance vanishes below 40 K, approximately 10 K higher than the vanishing point of the Nernst signal" (Methods, p.16; Supp. Fig. S4)

**Internal evidence.** Fig. S4a (9 T) puts N = 0.009 uV/K at 30 K and 0.047 at 35 K and marks 30 K as the vanishing point. Fig. 2c at 9 T shows about 0.06 at 30 K and 0.105 at 35 K, and about zero only at 25 K; Fig. 2f agrees (0.0063 k_B at 30 K with dR about 1.3 kOhm gives 55 nV/K). The body text (p.5) says 25 K. So the figures differ by a factor of about six at 30 K and two at 35 K.

**Literature.** None needed.

**Alternatives.** Different cool-downs or contacts, or a temperature offset (it would not remove the whole difference); the paper does not say.

**Standard practice.** One value per quantity across figures (P-9).

**Strongest reading.** R_xy vanishes at a higher temperature (40 K) than N (25-30 K); the size of the gap is 10-15 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2f; Supp. Fig. S4a
- **Would settle it:** The N(T, 9 T) points of Fig. S4a tabulated beside the Fig. 2c traces.
- **Summary:** Hall ends first, but Fig. S4a and Fig. 2c disagree on N at 30 K.

### A-09: Vortex viscosity explains Hall/Nernst gap

**Claim (verbatim).** "We attribute this difference to different vortex viscosity under electric versus thermal drives." (Methods, p.16)

**Internal evidence.** No model, number or measurement is given.

**Literature.** In the standard treatment one vortex viscosity enters both the current-driven and thermally driven motion [C-004].

**Alternatives.** The two signals simply have different noise floors and temperature dependences: each end point is where a different quantity crosses its own resolution.

**Standard practice.** A mechanism claim needs a quantity it predicts (P-13).

**Strongest reading.** The two signals become unresolvable at different temperatures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p.16; C-004
- **Would settle it:** A stated model giving the ratio of the two end temperatures.
- **Summary:** Asserted, with no model or measurement.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07
- Registry changes made in this phase: none
