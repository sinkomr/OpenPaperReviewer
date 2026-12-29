# Phase 3: Group E: Valley splitting

### E-01: A and B match split feature

**Check.** A (about -3.05 V) and B (-1.3 V) at 60 V match Fig. 3c and the Fig. 2 features (-3.0, -1.2 V).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Positions agree across the three figures.

### E-02: First excited orbital is fourfold

**Check.** The reviewer's 1D self-consistent Hartree calculation (6 nm well, the paper's masses and barriers, BOX field V_BG/(3*400 nm), densities from the A-B separation) gives the lowest excited level in the Δ4 ladder, 36.7 and 43.4 meV above E_F at 60 and 100 V, against the stated 35 and 41 meV. The paper does not state the V_FG used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduced to about 2 meV.

### E-03: Orbital state unlikely for B

**Check.** In E-02 the excited level stays 25 meV or more above E_F even if the Δ2 ground state is split by Δ_VS, which raises E_F by the splitting.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The nearest orbital level is well above E_F.

### E-04: Splitting of about 35 meV

**Claim (verbatim).** "The valley splitting estimated from the zero-field capacitance features reached approximately 35 meV" (Abstract; Fig. 4c)

**Internal evidence.** Recomputed: Δ = (C_GB/e)/D1 ΔV = 12.3 meV/V ΔV, giving 21.0 meV for ΔV = 1.7 V and 34.6 meV for 2.8 V. The 100 V value rests on one trace whose derivatives are not shown. Taking step onset against midpoint shifts it between about 32 and 35 meV; 1 nm in t_FOX is about 5%. No uncertainty is given.

**Literature.** The bias law of ref. 16, Δ = 0.46 meV per 1e15 m^-2 of δn, applied to this geometry gives about 22 meV (60 V) and 37 meV (100 V) [C-001]; it was measured on a different device.

**Alternatives.** Orbital excitation is disfavoured (E-02). Interaction renormalization of dμ/dn would change the conversion and is not considered.

**Standard practice.** P-3, P-4.

**Strongest reading.** An estimate of roughly 35 meV, under bare density of states and BOX-side geometry, with an uncertainty of several meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3, 4c; C-001
- **Summary:** The value recomputes and agrees with an independent transport bias law; it is stated as approximate.

### E-05: Linear bias dependence

**Claim (verbatim).** "The extracted splitting increases approximately linearly with VBG" (p. 4)

**Internal evidence.** Ridge B in Fig. 4a is visibly straight from about 10 to 60 V, so the splitting rises about linearly there, and the 100 V point lies close to the extrapolation. Fig. 4c plots a point every volt down to near zero. Those from 5 to 56 V lie on a line with rms 0.05 meV (about 4 mV in V_FG), and ridge B cannot be separated from A below about 10 V in Fig. 4a. The paper does not say how the points were obtained (P-20, P-21).

**Literature.** Ref. 16 reports a linear bias dependence [C-001].

**Alternatives.** Points generated from line fits to the A and B ridges would give this appearance; the text does not say.

**Standard practice.** P-8, P-20, P-21.

**Strongest reading.** Linear between about 10 and 60 V, consistent with one point at 100 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4c
- **Would settle it:** The A and B voltages extracted at each V_BG, with the procedure.
- **Summary:** Linearity is visible from about 10 V; how the denser, lower-bias points were obtained is not stated.

### E-06: Agreement with transport and optics

**Check.** Ref. 33 reports 21 meV at V_BG = 60 V, V_FG = -1.6 V for a 6 nm SIMOX device from conduction measurements, and states that the splitting estimated from its electroluminescence peaks shows fairly good agreement with the electrical one [C-002]; the optical values are in its Fig. 4b, which could not be viewed (image host blocked). Ref. 16 estimates 23 meV at 60 V in an 8 nm well [C-001]. The paper's 21 meV at 60 V agrees with both transport values, and with the optical ones by way of ref. 33's own comparison. No outside value at 100 V was checked, and ref. 15 was not opened.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees with two opened sources at 60 V; optical agreement rests on ref. 33's stated comparison.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
