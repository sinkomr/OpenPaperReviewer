# 00 Extraction

## 1. Bibliographic header

- **Title:** Unambiguous determination of the THz conductivity in driven YBa2Cu3O6+x
- **Authors (as printed):** K. Kaj, K.H. Martens, D. Choi, M. Buzzi, D. Nicoletti, Y. Liu, B. Keimer, A. Cavalleri
- **Venue:** arXiv preprint (cond-mat.supr-con); identifier arXiv:2610.29892; version v1 (submitted 21 Oct 2026); publicly available.
- **Notices:** the landing page https://arxiv.org/abs/2610.29892v1 shows no withdrawal, correction or other notice, and no ancillary files.
- **Scope check (batch):** the paper reports new mid-IR pump, mid-IR probe measurements, so it is in scope. The THz data are reused from Ref. [8].

## 2. Abstract (verbatim; the listing text is the same)

"Mid-infrared pump, THz probe experiments in YBa2Cu3O6+x yield evidence of a high-temperature transient state of the material with the optical properties of a superconductor. However, there are ambiguities in the extracted transient c-axis THz optical properties, primarily resulting from the sublinear growth of the THz response with increasing mid-infrared pump fluence. It was proposed that this effect may be related to saturation of the material's response, which would then perturb its spatial profile and lead one to overestimate the induced change in the transient optical properties. Yet, sublinear growth of the signal could also arise from other effects unrelated to saturation, for example from a change in reflectivity or deposition depth for the pump pulses. Here, we remove this ambiguity by experimentally measuring the fluence-dependent complex optical constants at the 15-20 THz frequencies of the pump. We show that the observed sublinear growth is to be attributed in large part to the enhanced reflection and reduced penetration depth of the pump field at high fluences. When taking into account these findings, we confirm the original interpretation of a light-induced superconducting state both qualitatively and quantitatively."

## 3. Figures, tables, equations

Read from 600 dpi crops.

- **Fig. 1 (p. 2):** schematic; (b) a reflected probe field and 20×ΔE; (c) pump and probe depth profiles; (d,e) σ1, σ2 for linear and square-root depth models, against equilibrium.
- **Fig. 2 (p. 4):** (a) mid-IR setup; (b,c) ε1, ε2 at 15–21 THz, equilibrium and at 7.8 mJ/cm², 100 K; (d) penetration depth δ; (e) reflectivity R.
  - Panel d y ticks are labelled 0, 1, 1.5 and are equally spaced, so the label "0" cannot be right (it corresponds to 0.5 µm).
  - With that reading, equilibrium δ ≈ 1.10 µm at 16.45 THz and ≈ 0.76 µm at 19.2 THz; photoexcited ≈ 0.90 and ≈ 0.64 µm (±0.02 µm).
  - R at 19.2 THz: 0.34 → 0.46; at 16.45 THz: 0.26 → 0.31 (±0.01).
- **Fig. 3 (p. 5):** Δδ and ΔR against fluence (0.7–7.8 mJ/cm²), "averaged over each phonon resonance". At 7.8: Δδ ≈ −0.22 µm (both); ΔR ≈ 0.105 (19.3 THz), 0.057 (16.5 THz).
- **Fig. 4 (p. 6):** (a,d) summed |Δσ1|+|Δσ2| (0.5–2.5 THz) against absorbed fluence, equilibrium (blue) and photoexcited (red) pump parameters, with power-law fits; (b,c,e,f) σ1, σ2 with two-fluid fits.
  - Reviewer's least-squares power-law exponents of the digitized points: 19.3 THz 0.55 (blue), 0.67 (red); 16.5 THz 0.60 (blue), 0.72 (red); reading uncertainty about ±0.02 (values as re-measured in Phase 7).
  - Maximum absorbed fluence: 19.3 THz 5.58 (blue), 4.45 (red); 16.5 THz 6.48 (blue), 5.91 (red) mJ/cm².
  - σ1 minus equilibrium, 19.3 THz red: ≈ 4.8 at 0.5 THz, 3.4 at 1 THz, 1.4 at 2.5 THz (±0.4 Ω⁻¹cm⁻¹).
  - σ2, 19.3 THz red: data 17.0, 7.4, 2.7, −1.0, −3.1, −4.5 at 0.375, 0.5, 0.625, 0.75, 0.875, 1.0 THz; equilibrium ≈ −4.2, −5.2, −6.2, −7.1, −8.3, −9.3. The fit curve lies about 2–3 Ω⁻¹cm⁻¹ above the points between 0.6 and 0.9 THz.
- **Fig. S1 (p. 11):** R² against iteration step; power law 1–2 steps (≈0.993 at 19.3, ≈0.997 at 16.5); saturation model falls from ≈0.975 to 0.959 and from ≈0.989 to 0.983.
- **Fig. S2 (p. 11):** first-iteration (linear profile) fluence dependence. Printed exponents: 19.3 THz 0.55 → 0.72, 16.5 THz 0.61 → 0.72 (equilibrium → photoexcited pump parameters). F_sat: 2.4 → 4.5 and 4.1 → 8.2 mJ/cm² (absorbed).
- **Fig. S3 (p. 12):** summed |Δσ1| and |Δσ2| separately against fluence.
- **Equations (p. 9–10):** ΔE/E = (r − r0)/r0; σ(ω,z,τ) = σ0 + Δσ(I(z)); I(z) = I0 exp(−z/δ_pump), δ_pump = λ/(4π Im n); Δσ ∝ I(z)^n, iterated until n is unchanged.

## 4. Methods

- **Sample:** one YBa2Cu3O6.48 crystal implied (S1, p. 9, "The YBCO crystal"), ac face polished; main text p. 3 "YBa2Cu3O6.48"; Ref. [8] titles the material YBa2Cu3O6.5. Measurements at 100 K. Abstract and title say YBa2Cu3O6+x.
- **Mid-IR experiment:** 1 kHz Ti:sapphire, two OPAs with common seed, GaSe DFG; EOS in 100 µm GaSe; pump normal incidence, 180 µm FWHM; probe 30°, s-polarized, 140 µm FWHM major axis; both along c; traces at fixed pump–gate delay; double chopping.
- **Equilibrium r0:** from FTIR data of Homes et al. (Refs. [5,6] of the supplement).
- **THz data:** raw data of Ref. [8], re-analysed (S1, p. 9).
- **Fluences:** 7.8 mJ/cm² stated for Fig. 2 (p. 3); "These conditions match those of Ref. [8]".
- **Analysis:** self-consistent power-law depth profile (S2, S3); comparison with a saturation model; two-fluid fits.
- **Left unstated:** number of repeats and any uncertainty on any quantity; pump pulse bandwidth, duration and field strength; how the photoexcited mid-IR ε was extracted from r (homogeneous half-space or multilayer, and which depth profile); frequency window of the "resonance averages" in Fig. 3; which value of δ and R (single frequency or average, fluence interpolation) enters Fig. 4; the two-fluid model, its parameters and fitted values; the saturation-model formula; the fluence at which Fig. 4(b,c,e,f) are taken; correction of the fluence for finite pump/probe spot sizes.

## 5. Supplementary material

The supplement (S1–S4, Figs. S1–S3, pp. 9–12) is in the PDF. Nothing else is referred to. Its text swaps figure numbers: p. 10 calls the R²-against-iteration figure "Figure S2" and the fluence-dependence figure "Figure S2" and "Figures S1(a)…(d)"; S2 ends "shown in Fig. 2 and Fig. 3 of the main text".

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Ambiguity in the THz conductivity is removed by measuring the fluence-dependent complex optical constants at 15–20 THz (abstract; title "Unambiguous"). Tier 2.
2. Pump penetration depth decreases with fluence (p. 3–5). Tier 2.
3. Pump reflectivity increases with fluence (p. 3–5). Tier 2.
4. The sublinear growth is attributed "in large part" to these two effects (abstract). Tier 2.
5. The reconstructed σ2 keeps a low-frequency 1/ω divergence (p. 5, 6). Tier 2.
6. The original interpretation of a light-induced superconducting state is confirmed "both qualitatively and quantitatively" (abstract). Tier 3.

## 8. Open questions

- Q-1: How were the photoexcited ε, δ and R extracted, given that the mid-IR probe samples a depth comparable to the excited depth? (p. 9–10)
- Q-2: Is the Fig. 2d y axis mislabelled? (p. 4)
- Q-3: How much of the deviation from linearity do the two corrections remove, given exponents that stay near 0.7? (p. 11)
- Q-4: What conductivity does the saturation model give, and does the 1/ω rise survive it? (p. 5)
- Q-5: Is Δσ2 proportional to 1/ω over any range, and do the two-fluid fits describe the points? (p. 6)
- Q-6: Is Δσ1 frequency independent? (p. 5)
- Q-7: What are the uncertainties on the exponents, R², 81 % and 92 %? (p. 5, 11)
- Q-8: Is the absorbed-fluence rescaling in Fig. 4a consistent with ΔR in Fig. 3b? (p. 5, 6)
- Q-9: What incident fluences were used for the THz data at each pump frequency? The 16.5 THz axis reaches 6.48 mJ/cm² absorbed, more than 7.8×(1−0.26). (p. 6)
- Q-10: Does a single exponential depth profile hold when δ depends on local fluence? (p. 10)
- Q-11: Why does the supplement's figure numbering not match its captions? (p. 10)
- Q-12: Is the sample O6.48 or O6.5, and one crystal for both experiments? (p. 3, 9)

No text addressed to a reviewer or an AI system was found.
