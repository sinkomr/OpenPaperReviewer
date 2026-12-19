# Group B: Device, thermometry and the "ballistic" setting

### B-01: BLG gives reproducible fabrication

**Check.** The statement is uncited and the paper reports one device. The cited literature on BLG supports it as a general statement: the arXiv version of [45] says "the stability of BBG allows exceptionally high-quality systems to be made with high yield and reproducibility" [C-001]. It is not a claim about this paper's etched-contact process.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** General statement about BLG that the cited field literature makes; it does not speak for this fabrication route.

### B-02: Electron temperature 20–30 mK

**Check.** The only temperature taken in the graphene device is the effective T from the Ambegaokar–Halperin fits: "ranges from 10-50 mK across phase space, with a global median effective temperature of 25 mK" (SI p. 10). The main-text 20–30 mK is a narrower range than the SI gives. The independent measurement is on an aluminium SET (15 mK at a 12 mK cryostat), which the SI itself calls "most likely an underestimate". T and I_c are fitted together to one dV/dI curve, and for small E_J/k_BT the fit is sensitive to T (see B-03). No uncertainty is quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, SI p. 10
- **Would settle it:** the fitted T with uncertainty at the densities used in Figs. 2 and 4, or a direct thermometer on the graphene device.
- **Summary:** The median 25 mK is shown; the stated 20–30 mK understates the 10–50 mK range and has no uncertainty.

### B-03: AH theory captures the data

**Check.** Fig. S2 shows four dV/dI curves with AH fits in the weak-supercurrent regime. The fits follow the curves, and E_J/k_BT is of order 0.5–0.9 for these (zero-bias dips of 10–32 % of R_N). I recomputed the I_c implied by a zero-bias dip with the AH linear-resistance limit R/R_N = 1/I₀²(E_J/k_BT), E_J = ħI_c/2e (checked in Phase 7 against a numerical solution of the overdamped junction; see 07_verification.md): a 8.5 % dip (Fig. 4b scale) gives E_J/k_BT ≈ 0.42, so I_c ≈ 0.44 nA at 25 mK, and 0.18 or 0.89 nA at 10 or 50 mK. Fig. S7b shows about 0.3 nA at that density; the S7 caption's own factor "underestimates I_c by ∼1.6" brings it to about 0.5 nA, which agrees with the 25 mK inversion, so there is no unexplained gap, but which correction was applied where is not stated. The 400 pA ac excitation (SI p. 9) is comparable to I_c in the weak regions and is not said to be in the fits (Q-4). "Quantitatively captured … over the phase diagram" rests on four curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, SI pp. 9–10, 13, Fig. S2; calculation in 07_verification.md
- **Would settle it:** residuals of the AH fits at all densities in Figs. 2c and 4, the fitted T there, and the treatment of the lock-in excitation.
- **Summary:** Four representative fits are shown; the fitted T and the excitation handling are not stated, and which I_c correction applies in Fig. S7 is not said.

### B-04: The junction is ballistic

**Claim (verbatim).** "Josephson devices realizing unconventional pairing in a ballistic and electrostatically tunable setting" (Abstract)

**Internal evidence.** Asserted. The paper gives no mobility, mean free path, Fabry–Pérot resonances or contact resistance. "Inherently clean" (p. 1) is said of BLG in general. The one quantity that bears on it is R_N, 300–600 Ω in Figs. 1f and 2c at n ≈ −3.9. A Sharvin estimate (my calculation) for a lead of 2 µm with two flavors at |n| = 3.8 × 10¹¹ cm⁻² (isotropic Fermi surfaces, k_F ≈ 154 µm⁻¹ per flavor, about 196 modes) gives R_Sh = h/(e²N) ≈ 130 Ω. R_N is therefore about 2–5 times the Sharvin value. That is within reach of near-ballistic transport once contact and single-gated regions are included, but it is also what moderate scattering would give. The I_cR_N product is ≈ 1.8 µV (I_c ≈ 3.5 nA, R_N ≈ 500 Ω), about 0.08 of E_T/e if the model's T/E_T = 0.1 is taken at the measured 25 mK (21.5 µeV; an assumption), so the junction is far from the transparent-ballistic limit the model's I₀ = E_T/(eR_N) scale describes.

**Literature.** Ballistic character is not tested in [C-003], where the same quasiclassical logic is used for a clean well.

**Alternatives.** Partial elastic scattering inside the 0.3–0.7 µm junction would make the trajectory-length dependence of the exchange phase (Fig. 2a) weaker. The interference patterns would still show nodes.

**Standard practice.** Quote the mean free path from the gate-dependent conductivity or from magnetoresistance in the same device (P-14, P-15, P-24).

**Strongest reading.** The device is an hBN-encapsulated, graphite-gated BLG junction whose R_N is within a few times the Sharvin estimate. Ballistic transport is plausible and is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Figs. 1f, 2c; calculation in 07_verification.md
- **Would settle it:** mean free path in the dual-gated region from the same device, and a Sharvin comparison.
- **Summary:** "Ballistic" is asserted; R_N is within a few times a Sharvin estimate, so it is plausible but not shown.

### B-05: Gate-tunable pairing

**Check.** The gate dependence of the supercurrent and of the interference patterns is shown in Figs. 1e–g, 2c, 4a,d and S5. That the pairing is "unconventional" rests on D-02, but tunability itself is observed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The tunability is shown directly; the word "unconventional" is judged under D-02.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
