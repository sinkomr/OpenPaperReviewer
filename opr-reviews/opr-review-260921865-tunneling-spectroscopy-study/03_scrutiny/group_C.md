# Group C: Spectral modelling and the proximity effect

Re-read for this group: Eqs. (2)–(4) (pp. 2–3), p. 7 and Fig. 6 (rendered page 8), Fig. 7c, Discussion pp. 12–13. Reference [17] was read in full for this group (04_references/ref_17.md).

### C-01: Minigap spectra are well described by the Usadel model

**Claim (verbatim).** "Spectra exhibiting minigaps are well described by the Usadel proximity-effect model" (Abstract); "75% of the minigaps are well fitted by the Usadel model, while for 11% … a Dynes fit is already sufficient … The remaining 14% cannot be adequately described by either model." (p. 7)

**Internal evidence.** One minigap spectrum with both fits is shown (Fig. 6a). There the Usadel curve follows the zero-bias depth and the peak shape, and the Dynes fit misses the zero-bias conductance by a factor of about two (0.22 vs 0.48 at V = 0). No other Usadel fit is shown, no goodness-of-fit measure or residuals are given, and the criterion for "well fitted" is not stated (P-31). The Usadel model has four parameters (Γ, ΔD, α, β) against two for Dynes (Δ, Γ), so a better fit to a single spectrum is expected and needs a model-comparison criterion to mean much (P-29). The fractions 75/11/14% are asserted; the number of minigap spectra behind them is not given.

**Literature.** The model is that of [C-001], whose DOS for a thin N layer with interface parameter β has the minigap and subgap structure seen in Fig. 6a. The same model was used to describe STM spectra of Nb resonator cutouts, attributed there to a metallic suboxide layer [C-009, abstract].

**Alternatives.** A two-gap or inhomogeneous junction (contact averaging over bulk-like and suppressed areas) could also produce a filled-in gap with peaks near the bulk position; the paper does not test this.

**Standard practice.** Show a representative set of Usadel fits, residuals and a model-selection criterion such as reduced χ² or an information criterion (P-29, P-31).

**Strongest reading.** One minigap spectrum is clearly better described by the Usadel model than by Dynes; the paper reports, without showing them, that 75% of minigap spectra are, with 25% not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; p. 7; C-001
- **Would settle it:** A figure or table of Usadel and Dynes fits with goodness-of-fit for all minigap spectra, with the counts behind 75/11/14%.

### C-02: Temperature dependence of the minigap and the deep gap

**Claim (verbatim).** "the underlying ∆D follows typical BCS behavior expected for ideal Nb with a ratio 2∆/kBTc ∼ 3.7 … the minigap ∆ exhibits a significantly reduced gap of 0.86 meV at T=1.8 K, yet superconductivity vanishes at ∼9.4 K. This corresponds to 2∆/kBTc ∼ 2.1" (p. 7)

**Internal evidence.** Recomputed from Fig. 6b: 2 × 1.5/(kB × 9.4 K) = 3.70 and 2 × 0.86/(kB × 9.4 K) = 2.12, as stated. The data run from about 2 K to 8.5 K for both gaps; Tc = 9.4 K for each comes from a BCS fit, not from a measured point, so "vanishes at ∼9.4 K" is an extrapolation. Read from the plot, Δ/ΔD is about 0.57 at 2 K and about 0.55 at 8.4 K, so the minigap does scale with ΔD across the measured range, which is the substantive observation. Whether β was free at each temperature or fixed is not stated (P-32); if fixed, the constant ratio follows from the model and is not independent evidence. The text says the ratio 3.7 is "similar to the one presented in Fig. 7c", but Fig. 7c gives Δ0 = 1.61 meV and Tc = 9.3 K, i.e. 2Δ/kBTc = 4.0 (Q-8).

**Literature.** In [C-001] the minigap depends on β and ΔD only (Eq. (57)), so a minigap proportional to ΔD at fixed β is the model's prediction.

**Alternatives.** A region with its own reduced Tc would show a gap closing below 9.2 K; the data to 8.5 K argue against that for this junction, though without points above 8.5 K a Tc of, say, 8.8 K is not excluded.

**Standard practice.** Thermometry for the PCT stage and points up to Tc (P-22, P-41).

**Strongest reading.** For one junction, the minigap stays about 0.56 ΔD from 2 to 8.5 K, consistent with a common Tc near that of bulk Nb.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, Fig. 7c, p. 7; C-001
- **Would settle it:** Data up to and through Tc for this and several other minigap junctions, with β left free at each temperature.

### C-03: Gap suppression is due to the proximity effect in most reduced-gap regions

**Claim (verbatim).** "While several mechanisms can be responsible for suppressing the gap, to our knowledge only a proximity effect can account for this specific temperature dependence. This allows us to conclude that in the large majority of reduced gap regions, the gap suppression is due to a proximity effect." (p. 7)

**Internal evidence.** The temperature argument rests on one junction (C-02). The extension to "the large majority" rests on the 75% Usadel fits (C-01), which are not shown. For the 11% Dynes-fitted minigaps, the paper itself proposes a different cause (scattering), and 14% fit neither model.

**Literature.** A reduced gap with the bulk Tc is the standard signature of a proximity-coupled normal layer [C-001]; that much is well founded for the measured junction. For Nb surfaces, the prior literature names metallic NbO as a proximity layer: "NbO is a normal metal (Tc=1.3 K) that can lead to proximity effects with the adjacent Nb" [C-005], and STM/STS on cavity cutouts was analysed with the same model as a "metallic suboxide layer" [C-009]. This does not contradict the proximity claim; it affects what the normal region is (D-01).

**Alternatives.** Spatial averaging within a point contact over areas with different gaps; inhomogeneous oxide barrier. Neither is tested.

**Standard practice.** Temperature dependence for several minigap junctions, not one (P-9, P-11).

**Strongest reading.** For the one junction measured against temperature, a proximity effect is the most plausible explanation; for the other minigap junctions, the Usadel fits are reported to be consistent with it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, p. 7; C-001; C-005
- **Would settle it:** Δ(T) for a representative sample of minigap junctions, each fitted with the Usadel model.

### C-04: Normal-layer thickness about 6 nm from α

**Claim (verbatim).** "Usadel fits to the reduced-gap spectra measured on the EP 100 μm sample yield an average proximity parameter α ≈ 0.15. Using the assumptions introduced in Eq. (3), together with λ ≈ 40 nm, we obtain a characteristic normal-region thickness of 𝑑 ≈ 6 nm, with fitted values spanning approximately between 1–10 nm." (pp. 12–13)

**Internal evidence.** With α = d NN/(ξS NS), d = α ξS (NS/NN). The stated result, 0.15 × 40 nm = 6 nm, uses the penetration depth λ ≈ 40 nm in place of the coherence length ξS and takes NN = NS. Neither substitution is justified. In [C-001], ξS = (ħDs/2Δ)^1/2 is the dirty-limit coherence length, quoted there as 20 nm for moderately dirty Nb, which would give d ≈ 3 nm; and NN for a hydride is not known. The distribution of fitted α, its correlation with β, and the number of spectra averaged are not shown (P-30). In the model, the minigap is set mainly by β [C-001, Eq. (57)], so α may be weakly constrained by a spectrum.

**Literature.** [C-001] notes α = d/ξS = 0.05 for d = 1 nm with ξS = 20 nm, the scale used here.

**Alternatives.** Not an observation; the issue is the parameter conversion.

**Standard practice.** State ξS and NN/NS, and give α with its uncertainty and its correlation with β (P-4, P-21, P-32).

**Strongest reading.** The fits imply a normal layer a few nanometres thick (about 1–10 nm, with a factor-of-two or larger uncertainty from ξS and NN/NS).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3), pp. 12–13; C-001
- **Would settle it:** The distribution of fitted α with uncertainties, and d recomputed with a stated ξS and NN/NS.

### C-05: Minigap equation, Eq. (4)

**Claim (verbatim).** "In the Usadel theory, the gap induced in the normal metal layer, often referred to as the minigap Δ [17], is given by the equation: Δ= 1/(Δ/∆D) ((1−Δ/∆D)/(1+Δ/∆D))^1/2" (p. 3)

**Internal evidence.** As printed the equation is dimensionally inconsistent: the left side is an energy and the right side is dimensionless.

**Literature.** The cited source gives "β = (1/ǫ0)((1 − ǫ0)/(1 + ǫ0))^1/2" (its Eq. (57)), with ǫ0 the minigap in units of the bulk gap [C-001]. The left-hand side should be β. The paper's Eq. (4) is otherwise the same as the source.

**Alternatives.** None; this is a typographical error.

**Standard practice.** Not applicable.

**Strongest reading.** The intended relation, β as a function of Δ/ΔD, is correct as in [17].

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (4), p. 3; C-001
- **Would settle it:** Replace the left-hand side of Eq. (4) by β.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (D-01), C-04 (E-04)
- Registry changes made in this phase: none
