# Phase 3: Group A, Circuit, film and device

### A-01: Film parameters

**Claim (verbatim).** "The circuit consists of a TiN superconducting thin film featuring a 1.1 K critical temperature, a high kinetic inductance (122 nH at zero magnetic field)" (Sec. II, p. 2)

**Internal evidence.** No zero-field resonance or R(T) is shown in this paper.

**Literature.** The cited superinductor study gives T_c = 1.1 K for the Type B film and L_K = 149 (131) nH for type A (B) [C-001, read as arXiv v4]. 122 nH is not stated there.

**Alternatives.** Device-to-device spread or a different length could account for 9 nH.

**Standard practice.** A resonance fit for this device would be normal (P-2).

**Strongest reading.** T_c ≈ 1.1 K and a zero-field L_K of order 120-130 nH.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-001
- **Would settle it:** The zero-field S11 of this device with the fitted L_K.
- **Summary:** Tc matches the authors' film study; 122 nH is not shown here and that study gives 131 nH for this film type.

### A-02: Film thickness

**Check.** The cited study computes current densities "assuming a film thickness t = 6 nm" (v1 and v4) [C-001, C-003]; no 3 nm value was found in either. No conclusion here uses the thickness.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-001; C-003
- **Would settle it:** A measurement or source for 3 nm, or correction to 6 nm.
- **Summary:** The cited work assumes 6 nm, not 3 nm, in both its first and latest arXiv versions.

### A-03: Zero-field critical current

**Check.** Fig. 1(b) of the cited study switches near ±1.3 µA at the lowest temperatures (read from the plot, ±0.1 µA) [C-001]; "∼ 1 µA" is consistent at order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The cited I-V curves switch near 1.3 µA at base temperature.

### A-04: SET operation

**Check.** Fig. 2(b) shows diamond-shaped low-current regions and Fig. 3(a) a peak in I_D(V_GS).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Coulomb diamonds and a gate oscillation are shown.

### A-05: Circuit topology

**Check.** Fig. 1(a) shows the dc port, inductor, SET and ground in series; the reflected-voltage jump where I_D crosses I_C (Fig. 3(a,b)) behaves as this predicts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a, 3b
- **Summary:** The series dc path is evident from the schematic and the switching data.

### A-06: Contrast formula

**Check.** With Γ_s = (1-β)/(1+β) at resonance and Γ_n → 1, Γ_n - Γ_s = 2β/(1+β). The same form appears for large frequency shifts in the review literature [C-002]. The normal state is nearly, not exactly, Γ = 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1; C-002
- **Summary:** It follows for a real load at resonance going to an open-like normal state.

### A-07: Minimum reflection formula

**Check.** For β = 10 the upper signs give (1-10)/(1+10) = -0.82, not a minimum of |Γ|. The intended expression is |1-β|/(1+β) = 0.82.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Correct the signs.
- **Summary:** For β>1 the upper signs give a negative value; the magnitude is |1−β|/(1+β).

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
