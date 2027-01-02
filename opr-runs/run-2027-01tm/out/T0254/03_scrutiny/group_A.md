# Phase 3: Group A, Devices, calibration and model

### A-01: Fifteen-device twist series

**Check.** ED Table 1 lists 15 devices from 3.79° to 5.76° and each appears in at least one figure. Coverage is uneven: 5.49° appears only in Fig. 1k, and mobility varies from 5000 to 40000 cm²/Vs between batches (a proxy, not a per-device value).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The device series and its data are shown.

### A-02: Twist-angle calibration

**Check.** All 15 rows of ED Table 1 were recomputed from nM = 2/(√3 aM²) and aM = a/(2 sin θ/2) with a = 0.352 nm: wavelength and density agree to the printed precision (within 0.01). Quoted ±0.01–0.07° covers fit and contact-pair variation. The procedure is shown for one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table values are mutually consistent and uncertainties are given.

### A-03: Model parameters are quoted without one term of the source model

**Claim (verbatim).** "The continuum parameters employed in our calculation are from first-principle calculation with density-dependent vdW corrections [59]: 𝑚∗ = 0.62𝑚𝑒, 𝑉1 = 10.3 meV, 𝑉2 = 2.9 meV, 𝑤1 = −7.8 meV, 𝑤2 = 6.9 meV, and 𝜙1 = −75∘" (Methods, p. 14; Eq. (1))

**Internal evidence.** Eq. (1) has no gauge field, and the parameter list stops at φ1. The parameters are used for DOS maps at 4.6° and 5.8° and bandwidth against θ (Figs. 1b,c; ED Fig. 6).

**Literature.** The source lists the same six values and one more, Φ/Φ0 = 0.737, the flux of a strain-induced pseudomagnetic field that is part of its model [C-011]. It fitted at 3.15° and states validation over 2.6°–5°.

**Alternatives.** The authors may have included the field and left it out of the text, or the omission may have little effect on the top band; nothing in the paper says which.

**Standard practice.** A model borrowed from another work is stated in full or its reduction is justified (P-6).

**Strongest reading.** The six quoted values match the source; the model as written is a reduced version of the one they were fitted in, applied partly beyond its validated angles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Eq. (1); C-011
- **Would settle it:** State whether the pseudomagnetic term was included; if not, show the 4.6° and 5.8° VHS lines with it.
- **Summary:** Values match ref. 59, but its pseudomagnetic-field term is absent from the stated model.

### A-04: Calculated VHS position

**Check.** Fig. 1b and ED Fig. 6c show the VHS branch near νh ≈ 0.9–1.0 at Δ = 0 moving to larger filling with |Δ|. This is a statement about the model as computed (see A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown by the calculation.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
