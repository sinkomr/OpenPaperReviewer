# Group D: Macrospin simulation

### D-01: The 500 Oe input as the Fe effective field

**Claim (verbatim).** "External magnetic fields are applied along both the x and y axes, Heff=(±500, ±500, 0) Oe, which is used to simulate the effective field from the Fe layer." (pp. 8-9)

**Internal evidence.** The paper's own estimate of the effective y-field of the Fe layer is "approximately 10 Oe" (p. 8; Fig. S6), which is 1/50 of the simulated 500 Oe (500/10 = 50). By the 45° geometry the Fe-induced Hx and Hy are equal in size, so the estimate also bears on the simulated Hx. The paper gives no estimate of Hx and no reason for choosing 500 Oe; 500 Oe is the size of the preset field applied by the experimenters (p. 7), which is a different quantity. In S4, a real field of 400 Oe along x removes the switching altogether (Fig. S4a,c), whereas the model at Hx = 500 Oe switches completely (Fig. 4e). The other inputs are Hk = 4 kOe (not measured in this stack, A-02), α = 0.015 and an unspecified Ms and spin Hall angle, so the current-density scale of the model (10^8 A/cm², Fig. 4) is not tied to the measured 4×10^6 A/cm².

**Literature.** For a perpendicular macrospin the threshold current depends roughly linearly on the anisotropy field and on an in-plane field applied along the current (Lee et al., C-006; abstract only, which does not treat a transverse field), so the field and anisotropy values decide the result.

**Alternatives.** The model may be meant as an illustration at exaggerated fields; the paper does not say so.

**Standard practice.** Inputs should be measured values or stated fits (P-26).

**Strongest reading.** The simulation was run with Hx = Hy = 500 Oe, 50 times the paper's own Hy estimate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 8 (Hy ≈ 10 Oe, S6); p. 8-9 (500 Oe)
- **Would settle it:** simulation at the measured Hy (and an estimate of Hx), with measured Hk and Ms.
- **Summary:** the model uses 500 Oe as the Fe field; the paper's own estimate of Hy is about 10 Oe.

### D-02: The model reproduces the observed asymmetry

**Claim (verbatim).** "The macrospin model successfully reproduces experimentally observed asymmetric behavior." (p. 10)

**Internal evidence.** Qualitatively, yes: Fig. 4(a)-(d), read panel by panel at 400 dpi, reproduce the four sign patterns of Fig. 2(e): Type I switches up at large positive J and down at small negative J, Type II down at large positive and up at small negative, Type III down at small positive and up at large negative, Type IV up at small positive and down at large negative. Quantitatively, no. (a) The critical current densities are 1.2 to 3.5×10^8 A/cm² against 3.1 to 4.1×10^6 A/cm² measured, a factor of 35 to 85. (b) The loop asymmetry (large − small)/(large + small) is 0.49, 0.33 and 0.06 for λ = 0, 0.3 and 0.4 (read from Fig. 4f, ±0.05×10^8 A/cm²), against about 0.3 (15 to 25 against 35 to 40 mA) measured. It changes from 0.49 to 0.06 between λ = 0 and 0.4 and is gone for λ of 0.7 and more, and λ is not measured. (c) The field used is 50 times the measured one (D-01). (d) The model switches coherently by a perfect macrospin, and the measured Rxy change is about 1% of the saturated AHE with gradual transitions over 10 to 20 mA (B-01, B-03), which points to partial, domain-mediated reversal. (e) The calculation is at zero temperature and with ns pulses; the experiment uses 50 μs pulses. The sign structure agrees; the magnitude and the sensitivity do not. Phase 7 re-rating: the paper's next sentence limits the claim to the sign structure ("both the switching polarity and the bias direction agree with the experimental results shown in Fig. 2(e)", p. 10), which holds, and at λ = 0.3 the relative asymmetry of the model (0.33) is close to the measured one (about 0.3), though λ is a free parameter. The scale mismatch bears on C-01 and D-01, which carry the Major rating; here it is a caveat.

**Literature.** The macrospin threshold scaling for a field along the current (C-006, abstract) implies a small effect for a few-tens-of-Oe field against 4 kOe; the measurement, for a transverse field, shows a large one. [39] (C-001) states that macrospin and domain-wall depinning analyses of PMA SOT switching "typically overestimate or underestimate the SOT efficiency of a PMA heterostructure by up to thousands of times" and attributes gradual, partial switching to anisotropy non-uniformity, which is what Fig. 2 shows.

**Alternatives.** A macrospin is the simplest model; a domain-wall nucleation or depinning model would differ.

**Standard practice.** A model offered as reproducing data should reproduce the scale as well as the pattern (P-26, P-27).

**Strongest reading.** At fields and currents 50 and 35 to 85 times larger than measured, the model reproduces the sign structure of the four switching types.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4(a)-(d), 4(f); Fig. 2(e); p. 7
- **Would settle it:** a simulation with measured parameters, or a model that includes domain nucleation and depinning.
- **Summary:** the model reproduces the sign pattern only, at 50× the field and 35 to 85× the current density measured.

### D-03: Hy and not HFL generates the bias in the model

**Check.** Fig. 4(e): with H = (+500, 0, 0) Oe the loops are symmetric for λ = 0, 0.3 and 0.4. So in the model the bias needs Hy and the FL torque alone does not give it. This is shown for three values of λ, which is what "all λ values" means here. The next sentences of the paper add that HFL "governs the bias position", and Fig. 4(f) shows the bias vanishing for λ ≥ 0.7 even with Hy = 500 Oe: Hy is necessary in the model, not sufficient. The claim is about the model, and is correct as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** in the model the loop bias is absent without Hy for the three λ values shown (Fig. 4e).

### D-04: FL torque and the two thresholds

**Check.** Fig. 4(f), read at 500 dpi (±0.05×10^8 A/cm²): the large threshold stays between 3.15 and 3.45; the small one rises from 1.15 (λ = 0) to 1.75 (λ = 0.3), then to 3.05 at λ = 0.4 and 3.35 at 0.9. This is as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the small threshold depends strongly on λ and the large one hardly at all (Fig. 4f).

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (for D-02, C-01)
- Registry changes made in this phase: none
