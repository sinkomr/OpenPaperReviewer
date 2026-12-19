# Group D: Bulk gap and hopping analysis

### D-01: Gap approximately unchanged by training and close to 39 meV

**Claim (verbatim).** "Importantly, the extracted bulk gap energy remains approximately unchanged upon gate training and close to the calculated value of 39 meV (Fig. 4(c))." (p. 7)

**Internal evidence.** Fig. 4c read at 300 dpi (± 0.3 meV): −5 V 37.5 (34.3–42.9), −4 V 37.8 (35.7–40.0), −3 V 37.9 (36.1–38.7), −2 V 38.9 (36.3–40.6), −1 V 38.4 (36.4–39.6), −0.5 V 37.5 (36.1–38.1), and a seventh point at Vg,min ≈ 0 (35.6; 30.9–37.5), presumably the untrained down-sweep (not labelled). The error bars are the spread from shifting the fit window by ± 3 points, not fit uncertainties, over a window 80–110 K whose 1/T span is only 1/kT = 105–145 eV⁻¹. Sensitivity: since ρ ∝ exp(Eg/2kT), a gap change ΔEg changes ρ by exp(ΔEg/2kT); at 80 K (kT = 6.9 meV) the ratio 1.6 requires ΔEg = 2 × 6.9 × ln 1.6 = 6.5 meV, at 95 K (kT = 8.2 meV, ratio 1.3) 2 × 8.2 × ln 1.3 = 4.3 meV (this takes Egap = 2 × the activation energy; if Egap is the slope itself the required changes are half as large, 3.2 and 2.1 meV). The trained points differ from the untrained point by +1.9 to +3.3 meV (Eg) — about 0.3–0.5 of the 80 K requirement and 0.4–0.8 of the 95 K requirement (and most or all of it, if Egap is the slope itself) — and the untrained error bar extends 4.7 meV below its symbol, so a 4–6 meV change is not excluded. The ratio itself falls from ≈ 1.6 to ≈ 1.3 between 80 and 95 K (Δ(1/kT) = 22.9 eV⁻¹); that decline is Δln = 0.21 ± 0.1 at reading precision, i.e. ΔEa ≈ 9 ± 4 meV, against a half-gap difference of ≈ 1–1.6 meV from Fig. 4c (taking Egap = 2 × activation energy; if Egap is the slope itself, against 1.9–3.3 meV): the two panels agree only within ≈ 1.3–2σ of the reading (ΔEa = 0.208 / 22.9 eV⁻¹ = 9.1 meV, σ = 0.099 / 22.9 = 4.3 meV), which the paper does not discuss. Whether Egap is twice the slope (activation energy = half the gap) is not stated.

**Literature.** Ref. [36] (C-003) states that the activation energy equals half the gap in the disorder-free case and that "only the highest temperature regime exhibits an activation energy that reflects the band gap"; the paper does not show that 80–110 K is in that regime. Agreement with 39 meV, where the gap is a k·p calculation of the same group, is a consistency point, not an independent measure.

**Alternatives.** A gap change of a few meV from the trapped-charge field (Ref. [46] notes the gate field modifies the band structure) or a change of the effective activation of the hopping/puddle channel at 80–110 K.

**Defence pass (Phase 7).** The authors' strongest reply: all seven Arrhenius slopes lie within 35.6–38.9 meV, the trained ones are not lower than the untrained one, the error bars are conservative window-shift spreads, the text says only "approximately unchanged", and the 4.2 K gain, which is the larger one, is in the hopping regime where the gap plays no role (Fig. 5; D-06). The review already answers this: the window-shift bars do not bound a change of 2–6 meV, which is the size that would produce the 1.3–1.6× gain at 80–95 K (p. 8, Fig. 4b,c), and the Egap-versus-activation-energy convention is not stated. It does not extend to the 4.2 K gain, which D-01 does not dispute. The abstract's "despite an unchanged bulk gap" and p. 7's "consistent with suppressed disorder-assisted conduction" are about the elevated-temperature gain, so the claim must be narrowed to "unchanged within a few meV" and the interpretation held back, and it survives in that form: Major stands.

**Standard practice.** Fit uncertainties, a stated factor of two, and a window within the intrinsic-activation regime (P-26, P-3, P-11).

**Strongest reading.** The Arrhenius slopes at 80–110 K for all training states and the first down-sweep fall in the range 35.6–38.9 meV, equal to each other and to 39 meV within window-shift spreads of 1–6 meV; a training-induced change of a few meV is not excluded, and that size would account for a third to all of the gain at 80–95 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c) and caption, p. 8; C-003
- **Would settle it:** Arrhenius fits with proper fit uncertainties over a wider window, shown for the untrained down-sweep and each trained state, with the factor of two stated.
- **Summary:** equal within error bars wide enough (1–6 meV) to hide a gap change that would explain a third to all of the gain at 80–95 K.

### D-02: Rearrangement of trapped charges modifies the potential landscape

**Check.** Hedged ("consistent with", "potentially"). The Fig. 5 parameter changes (TM, ρ0) are consistent with a changed puddle configuration but no independent probe (capacitance–voltage, noise, τq, mobility) of the trapped charge is shown in these devices; Ref. [44] (C-004) shows that training changes τq but leaves the transport time nearly unchanged. Alternative explanations such as a changed gate field and band structure (Ref. [46]) are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** consistent with the fit parameter changes, with no independent probe of the charge landscape.

### D-03: Low-temperature data consistent with variable-range hopping

**Claim (verbatim).** "Low-temperature data are consistent with variable-range hopping" (Abstract, p. 1)

**Internal evidence.** Fig. 5a: log ρ is linear in T^(−1/3) over T^(−1/3) ≈ 0.45–0.69 (≈ 3–11 K; the caption says 2–10 K), for the untrained and all trained states, spanning ρ ≈ 15–240 h/e². Recomputed consistency: for the −1 V state TM = 166 K, ρ0 = 5.6 h/e² gives at 4.2 K ρ = 5.6 × exp(3.40) = 168 h/e² ≈ 4.3 MΩ/□, matching Fig. 4a (3.5–4.9 MΩ/□). The paper states that ES hopping also fits.

**Literature.** VRH laws are textbook (Refs. [59–61], not opened); Ref. [36] (C-003) treats ES VRH as the low-T regime between puddles.

**Alternatives.** Other activated forms over < 1 decade in T.

**Strongest reading.** Between ≈ 3 and 11 K, ρb,max follows exp[(T0/T)^p] with p = 1/3 and p = 1/2 both acceptable.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), SI S5; C-003
- **Summary:** both VRH laws describe the data, which is what the claim says; Fig. 5a and Fig. 4a agree at 4.2 K.

### D-04: Well described by 2D Mott VRH

**Check.** SI S5 says "Both laws describe the data reasonably well, but the Mott law gives a slightly better fit" and that the fit quality alone "does not allow us to exclude the ES law"; no χ² or residual is shown. The data span T^(−1/3) = 0.45–0.69, a factor 3.7 in T, and the paper itself calls the difference between the two fits small. Ref. [36] (C-003) expects ES hopping at the lowest temperatures for puddle hopping. The limitation is stated by the paper (main text p. 8 and SI), but the inferences that follow (ξ, D-07, D-10) use Mott.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** a larger temperature range or a quantitative model comparison (e.g. local activation energy W = d ln ρ/d ln T versus T).
- **Summary:** Mott and ES are not distinguished, as the paper says; Mott is a choice, not a result.

### D-05: TM and ρ0 values

**Check.** Fig. 5b,c read: untrained TM ≈ 97 K (slope read from the untrained line: 4.7 → TM ≈ 103 K, consistent within the reading); −1 V 166 K; −0.5 V ≈ 152 K; −1.5 to −5 V 125–129 K; ρ0: untrained 2.1, −1 V ≈ 5.5, −1.5 to −5 V 4.0–4.5 h/e². All match the text. No fit uncertainties are given; in a fit of ln ρ against T^(−1/3) over 0.45–0.69, the intercept (ρ0) and slope (TM^(1/3)) are strongly anticorrelated because the intercept is an extrapolation to T^(−1/3) = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the quoted values reproduce from Fig. 5; uncertainties are not shown.

### D-06: ρ0 increase contributes to suppression

**Check.** Recomputed from the quoted parameters: at 4.2 K, ln ρ = ln ρ0 + (TM/T)^(1/3). Untrained (97 K, 2.1): 0.74 + 2.85 = 3.59; −1 V (166 K, 5.6): 1.72 + 3.40 = 5.12; gain exp(1.53) = 4.6, of which ρ0 gives 2.7× (ln 0.98 = 64 % of the log-gain) and the exponent 1.7×. For the saturated −5 V state (127 K, 4.2): ρ0 2.0× and exponent 1.3×, ρ0 ≈ 72 % of the log-gain (total 2.6, against 2.4 from Fig. 4a). Thus the prefactor, which the paper declines to interpret, carries two thirds to three quarters of the 4.2 K gain; the statement is true and understates this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** correct; the prefactor carries most of the 4.2 K enhancement, which limits what the hopping temperature can explain.

### D-07: Mott localization length 300–400 nm

**Check.** SI S5: g(0) = ακ/(e²d) with α ≈ 0.1, κ = 17.4, d = 120 nm; in Gaussian units e² = 1.44 eV·nm, g = 0.1 × 17.4 / (1.44 × 120) = 1.0 × 10⁻² eV⁻¹ nm⁻² = 1.0 × 10¹² cm⁻² eV⁻¹, as stated (a SI evaluation without the 4π gives 8 × 10¹⁰, so the SI units are Gaussian, which SI S5 does not say). Then ξ = (13.8 / (g kB TM))^(1/2): TM = 130 K gives 351 nm; 97 K gives 405 nm; 166 K gives 310 nm. The range 310–405 nm matches "300–400 nm". Hopping length R = ξ/3 (TM/T)^(1/3): 274 nm at 10 K and 469 nm at 2 K, as stated, against screening length 2d = 240 nm. The result depends on the assumed pinned g(0) and on α ≈ 0.1, an estimate from Ref. [63] (not opened), κ = 17.4 as a capacitance-weighted average whose weights are not given. The estimate is internally correct and model dependent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI S5, p. 19
- **Summary:** reproduces from the stated inputs (351, 405, 310 nm); the inputs are model assumptions.

### D-08: ES localization length 250–350 nm

**Check.** No κ, TES or formula evaluation is given in the main text or in the supplied SI (SI S5 evaluates only the Mott case). A rough check (my estimate): with p = 1/2 and the exponent at 4.2 K taken equal to the Mott value, ln(ρ/ρ0) ≈ 3.4 (an assumption: an ES fit would give its own ρ0 and exponent), TES = 4.2 × 3.4² ≈ 49 K, and kB TES = 6.2 e²/(κξ) with ξ = 250–350 nm then requires κ ≈ 6–8.5, well below the κ = 17.4 used for the Mott case; the κ and TES used are not reported, so the number cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** the ES fit parameters TES and the κ used.
- **Summary:** inputs not given in the paper or SI.

### D-09: Hopping between extended puddles

**Check.** The comparison is ξ ≈ 300–400 nm against ħv/Δ ≈ 20–25 nm with Δ ≈ 20 meV; v is not given. The implied ħv = 0.4–0.5 eV·nm, v ≈ (6–8) × 10⁵ m/s, is plausible (my estimate). The large ξ is partly a result of the assumed pinned g(0) of the screened Mott model (ξ ∝ g^(−1/2)); an ES or unscreened model would give a different ξ. The paper says only that the picture "may" be favoured. Ref. [36] (C-003) supports the puddle picture but predicts ES hopping at the lowest temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** consistent with a puddle picture but model-dependent, and hedged.

### D-10: Larger TM as shorter localization length

**Check.** In the screened Mott model, g(0) = ακ/(e²d) is fixed by gate geometry and dielectric, so TM ∝ ξ⁻² follows; TM from 97 to 125–166 K gives ξ down from 405 to 310–355 nm, a 12–24 % reduction (calculation). The paper states the proviso (g and κ unchanged) and the conclusion holds within that model, which the data cannot distinguish from ES (D-04). The ρ0 change is the larger part of the gain (D-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** valid within the screened Mott model the paper states; the model is not tested against ES.

### D-11: Consistent with suppressed disorder-assisted conduction

**Check.** The statement rests on D-01 (gap unchanged within large error bars) and C-04. "Disorder-assisted conduction" is not separately measured (no mobility, τq, or noise in these devices). Alternatives: a few-meV gap change (D-01), a thermal-history effect, series-resistance changes. Ref. [36] (C-003) and Ref. [44] (C-004) give the framework; [44] reports τq changing by 50 % while the transport time stays constant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** a hedged "consistent with" that stands only as far as D-01 does.

## Group D summary

- Verdicts: 4 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-05 (D-11, E-04, E-01)
- Registry changes made in this phase: none
