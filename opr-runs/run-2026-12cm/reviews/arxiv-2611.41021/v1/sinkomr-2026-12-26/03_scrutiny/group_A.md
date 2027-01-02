# Phase 3: Group A, Foundations and calibration

### A-01: IX oscillator strength from the B exciton

**Check.** Leisgang et al. [C-002] and Sponfeldner et al. [C-003] attribute the IX strength to admixture with the B exciton; the latter fits an IX-B coupling of 35.8 ± 3.6 meV. Fig. 3a shows the IX lines and the curvature of IX↑ near X_B.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established, and the IX is plainly resolved.

### A-02: Neutral exciton and Rydberg assignments

**Check.** Fig. 3a shows the 2.01, 2.09 and 2.10 eV lines splitting linearly with field, crossing at F_z = 0; XA does not shift. Readings agree within about 5 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Energies match the maps and the linear Stark shifts support the dipolar assignment.

### A-03: Intralayer trion energies

**Check.** On Fig. 1d the separation between XA near 1.94 eV and the AP at doping onset is about 20 meV on the electron side and 15-20 meV on the hole side. The energy axis allows about ±5 meV, so this is a consistency check, not a measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the map to a few meV; no fit or uncertainty is shown.

### A-04: Carrier density calibration

**Claim (verbatim).** "The nominal gate-induced carrier density, n , was estimated using a parallel-plate capacitor model" (Methods, pp. 13-14)

**Internal evidence.** Recomputed: ε0·3/e·(2/26 nm) = 1.28e12 cm⁻² per volt of V_G. The plotted densities reproduce this slope with n = 0 at V_G ≈ 0.3 V (Fig. 2c: V_G = 3 V at 3.5e12). The printed formula with V_T = V_G + 2, V_B = V_G - 2 gives zero at V_G = 0, so an onset offset was applied and is not stated. F_z = (3/7)(4 V/52 nm) = 33.0 mV/nm, which agrees with the text.

**Literature.** Tang et al. [C-009] use ε ≈ 3 for hBN with AFM thicknesses. The paper's thickness comes from optical contrast, with no uncertainty.

**Alternatives.** A 10-20 % density error from thickness or permittivity would move all density axes and E_F together.

**Standard practice.** An uncertainty on d and ε, and the V_G offset (P-13, P-16).

**Strongest reading.** Densities are nominal values, correct in slope for the stated parameters, with unstated systematic uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 14; paper: Fig. 2c; C-009
- **Would settle it:** AFM thickness of both hBN flakes and the stated onset voltage.
- **Summary:** The model is standard but its zero offset is unstated and no uncertainty is given.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
