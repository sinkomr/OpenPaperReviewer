# Group D: Temperature dependence of coherence (50-450 mK)

### D-01: coherence tracked to 400 mK

**Claim (verbatim).** "Time-domain measurements track the evolution of these coherence times to 400 mK." (Abstract; Sec. 4, p. 11)

**Internal evidence.** Fig. 4 shows T1 from 50 to 450 mK (9 points) and T2* from 50 to 400 mK (8 points), each the mean of five measurements with the standard deviation as error bar. Values read from the 300 dpi crop (± 0.05 µs): T1 falls from 1.94 ± 0.12 to 1.04 ± 0.21 µs; T2* from 2.13 ± 0.30 to 0.35 ± 0.14 µs. Fig. S3 shows T_φ computed from them: 4.7 µs at 50 mK and 0.4 µs at 400 mK; I recomputed T_φ at 50 mK as (1/2.13 − 1/(2 × 1.94))^-1 = 4.7 µs, in agreement. Temperature here is the plate temperature set by a stage heater; sample or qubit effective temperature was not measured.

**Literature.** Compare Ref. [5], which measured the same quantities to higher temperature for 11-24 GHz Nb devices [C-001].

**Alternatives.** The decrease could reflect the temperature of the stage rather than the chip; the 15 min settling is stated.

**Standard practice.** Mean and s.d. over repeats; the error bars are 10-30% of the values. Adequate for the claim of "tracking".

**Strongest reading.** T1 and T2* of Qubit 3 decrease with plate temperature between 50 and 400-450 mK by factors of about 1.9 and 6.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. S3
- **Summary:** the measured decreases are shown with repeat-based error bars; sample temperature is the plate temperature

### D-02: T1(T) is well fitted by the model of Ref. [5]

**Check.** The model is Eq. (1) of Appendix H of Ref. [5] [C-001]: 1/T1 = (1 + coth(ħω_q/2k_BT))/T1,0 + 1/T_qp(T). For this niobium junction the quasiparticle term is negligible below about 1 K, so the curve is the thermal-bath factor alone. With my reading of the nine points, the thermal factor with one free parameter (T1,0 = 1.93 µs) gives χ² = 1.7 for 8 degrees of freedom, with model values 1.93, 1.90, 1.81, 1.69, 1.57, 1.45, 1.35, 1.25, 1.17 µs at 50-450 mK; the dashed curve in Fig. 4a passes through the same region (1.94 at 50 mK to ≈ 1.17 at 450 mK). So the claim of a good fit stands; the paper gives no fit parameters (Q-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-001
- **Summary:** reproduced with the model's thermal-bath factor and one free parameter

### D-03: the T1 decrease is dominated by quasiparticles, governed by Ref. [38]

**Claim (verbatim).** "The underlying physics appears to be dominated by the quasiparticle population, governed by Eqs. (1) – (2) of Ref. [38], which likewise produce good agreement with the measured data" (Sec. 4, p. 11)

**Internal evidence.** The green dotted line of Fig. 4a follows the data, but no parameters are given: not the gap, not the residual quasiparticle density, not the amplitude. The paper's own gap estimate for the Al layers is ≈ 1.19 meV (B-01).

**Literature.** Eqs. (1)-(2) of Ref. [38] [C-003] are the quasiparticle density x_qp = x_qp^res + √(2πk_BT/Δ) exp(−Δ/k_BT) and the charge-parity switching rate of a transmon with different gaps on the two sides of the junction; they are not a T1 model. Ref. [5], Appendix H [C-001], gives the T1 model and states that "the niobium junction qubit would begin to see impact from quasiparticle tunneling contributions only above approximately 1.1 K"; at lower temperature the mild T1 decrease is "consistent with a model including loss from increased system bath temperature" (its Fig. 5 caption).

**Alternatives.** (1) The thermal-bath (coth) factor: one parameter, χ² = 1.7 for 8 degrees of freedom (D-02). (2) Equilibrium quasiparticles at the predicted gap: x_qp at 450 mK with Δ = 1188 µeV is ≈ 2 × 10^-14 (my calculation from Eq. (1) of [38]), far too small to change T1. (3) An Arrhenius term fitted to the nine points needs an activation energy of ≈ 65 µeV (three free parameters, χ² = 1.1, against χ² = 1.7 for the one-parameter thermal-bath curve, so the extra parameters add nothing). This is not by itself in conflict with a gap of ≈ 1.2 meV: in the model of Ref. [38] the activation energy of a parity-switching or tunnelling rate is the gap difference δΔ between the two junction electrodes, or δΔ − h f_q (h f_q = 36 µeV here) for the excited qubit, not the gap itself [C-003]. The paper's two electrodes differ in Al thickness (10 and 5 nm), so a δΔ of order 0.03-0.1 meV is possible (Fig. 2b: 85% against 92%; ≈ 83% for the 5 nm layer under the 50 nm counterelectrode, B-02). The fit therefore cannot be excluded on these numbers, and it cannot be confirmed either: the paper gives no δΔ, gap or amplitude. (Phase 7 correction: the first version of this block said a fitted quasiparticle term would contradict B-01; that does not follow.)

**Standard practice.** Report the fitted gap and x_qp, and compare with an independent gap estimate (P-27). Not done.

**Strongest reading.** T1 decreases with temperature as expected from the thermal environment of the qubit; a quasiparticle contribution is neither shown nor needed.

**Defence pass (Phase 7).** The authors' strongest reply: the sentence is hedged ("appears to be dominated", p. 11); Eq. (2) of [38] has an activation energy set by the gap asymmetry of two different Al electrodes (Sec. 3, p. 8, Fig. 2b), which is the case here; the abstract and Sec. 7 claim only that the coherence times are tracked to 400 mK. The review's answer: the thermal-bath factor of Ref. [5] fits as well with one parameter, Ref. [5] finds quasiparticle effects in Nb trilayer qubits only above ≈ 1.1 K, Eqs. (1)-(2) of [38] are not a T1 model, and no parameter is shown. These stand, so the verdict Unsupported stays. The severity does not: the quasiparticle attribution is one hedged sentence that no conclusion of the paper uses (Abstract p. 1 and Sec. 7 p. 18 state only that the coherence times fall between 50 and 400-450 mK), so with the caveat added every conclusion stands as written, which is Minor on the rubric's test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 11, Fig. 4a; C-001; C-003
- **Would settle it:** the fit parameters of the "quasiparticle fit", and T1(T) up to 1-1.5 K where an Nb-gap quasiparticle term would start to matter
- **Summary:** the cited equations are not a T1 model, a thermal-bath term alone fits, and no quasiparticle parameter is shown; no conclusion rests on the attribution

### D-04: data and fitted models describe the temperature dependence

**Check.** For T1 both curves lie within the error bars (D-02). For T2* (Fig. 4b) the green "Bose-Einstein fit" runs within about 1σ of every point except at 300-350 mK (within 1.5σ) and 50 mK (2.13 against ≈ 1.9, 0.8σ). The black "Anferov et al. fit", which the text calls the readout-dephasing model of Ref. [5], lies above the data between 200 and 400 mK by (1.17 − 0.81)/0.11 ≈ 3.3σ at 200 mK, ≈ 2.7σ at 250 mK and ≈ 2.9σ at 400 mK (readings ± 0.05 µs). I also evaluated the readout-photon dephasing rate of Ref. [5] [C-001] with Table 3's κ and a state-dependent shift of 82 kHz (transmon formula, [C-006]) and with 900 kHz as an upper bound: T_φ is 13 µs and 9.5 µs at 150 mK, and 3.2 and 1.8 µs at 400 mK, against measured T_φ ≈ 1.5 and 0.4 µs (Fig. S3). Thermal readout photons therefore cannot account for the measured dephasing by that model; the Bose-Einstein curve is empirical, with unreported parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Fig. S3; C-001
- **Would settle it:** the fit parameters and the number of free parameters in each curve, and a measured χ and κ at each temperature
- **Summary:** T1 and the empirical T2* curve describe the data; the readout-photon dephasing model does not, by 3σ and a factor of 5-8 in T_φ

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (D-02, D-04, H-02, H-05)
- Registry changes made in this phase: none
