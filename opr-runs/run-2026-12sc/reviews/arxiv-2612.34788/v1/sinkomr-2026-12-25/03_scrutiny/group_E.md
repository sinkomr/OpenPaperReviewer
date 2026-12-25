# Group E: Hydrodynamic estimates

### E-01: Momentum-relaxing mean free path

**Claim (verbatim).** "A simple estimate lMR ∼ vF τPl , where vF is the Fermi velocity, gives lMR ≈ 30 nm at T = 100 K" (Sec. II)

**Internal evidence.** τ_Pl = ħ/k_BT = 76 fs at 100 K; 30 nm needs v_F = 4×10^5 m/s.

**Literature.** The cited ARPES study gives nodal velocities of 1.47–1.64 eV Å [C-004], 2.2–2.5×10^5 m/s, hence 17–19 nm.

**Alternatives.** A higher-energy or bare velocity would give a longer length; the paper does not say which it used.

**Standard practice.** Recomputation (P-13).

**Strongest reading.** l_MR is a few tens of nanometres or less, below the device widths; the conclusion is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-004
- **Would settle it:** State the v_F used.
- **Summary:** The cited velocity gives about 17–19 nm.

### E-02: Reynolds number estimate

**Claim (verbatim).** "we estimate Re ∼ 40 − 320 for our 75-nm-wide TV at the largest current densities" (Sec. IV B)

**Internal evidence.** With μ = 1 eV, T = 100 K, w = 75 nm and v_tr = 50–350 m/s, Eq. (1) gives Re ≈ 0.95 v_tr (SI), about 47–330.

**Literature.** The formula follows Ref. [35] [C-012].

**Alternatives.** It rests on the minimal-viscosity hypothesis, which the paper presents as such.

**Standard practice.** Recomputed (P-13).

**Strongest reading.** Under the minimal-viscosity model Re is tens to hundreds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Eq. (1) with the stated inputs gives about 50–330.

### E-03: Momentum-relaxation ratio

**Check.** w/(v_tr τ_Pl) for w = 75 nm and v_tr = 50–350 m/s is about 2800–20000; the implied 5–40 mK bound also recomputes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes.

### E-04: Hydrodynamic simulation values

**Check.** The simulation details and curves are not supplied. The direction of the trend agrees with the momentum-relaxing simulations of Ref. [61] [C-010], which need the drift length to be at least several obstacle sizes at Re = 400.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV B
- **Would settle it:** Supplemental Material VI.
- **Summary:** Simulation is only in the missing supplement.

### E-05: Inertial voltage below 1 µV

**Claim (verbatim).** "We estimate that inertial effects would generate voltages of order 1 µV or less in our devices." (Abstract)

**Internal evidence.** m* v²/2e with m* = 3m_e gives 21 nV to 1.0 µV for 50–350 m/s. Table I gives m*v²/(eV) relative to the applied voltage V, which is the asymmetry 2 × m*v²/(2e) divided by V and is consistent with the text; a factor of two changes nothing at this level. Even three times the velocity (A-02) gives about 10 µV, still below 40 µV.

**Literature.** The quadratic Bernoulli term, independent of momentum relaxation, is as in Ref. [62] [C-011]; a mass of 2–3.6 m_e is in the range of Ref. [63] [C-014].

**Alternatives.** Other inertial terms depend on the missing simulations.

**Standard practice.** Order-of-magnitude estimate with stated inputs.

**Strongest reading.** Within the Bernoulli estimate the inertial voltage is of order 1 µV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Bernoulli estimate recomputes and stays well below resolution.

### E-06: Thermal relaxation time

**Check.** C ≈ 1×10^6 J m−3 K−1 (recollected), t = 10–50 nm and σ_H = 20 MW m−2 K−1 give 0.5–2.5 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude reproduces.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
