# Group C: Superconducting-fluctuation magnetoconductance

### C-01: SF model describes 68–78 K

**Claim (verbatim).** "Overall, the experimental MC in the temperature range of 68 K–78 K is well described by the SF model." (p. 6)

**Internal evidence.** Fig. 2b–d show fits at three temperatures (68, 72, 78 K) of sample B08D that follow the data closely, with four free parameters (Tc, C, τφ, D; D bounded to 10⁻⁶–10⁻⁴ m²/s), but no fitted value of C, D or τφ is printed (only ℓφ and T/Tc). Three checks with the paper's own equations (my calculation; D in 3.4 × 10⁻⁵–10⁻⁴ m²/s from Bc2 = 150–50 T by Eq. 13): (i) the AL term of Eq. 10 at 0.8 T is at most −58 μS at 68 K (Tc = 66.5 K; −69 μS with Tc = 66.6 K, the value implied by the printed T/Tc), −1.5 μS at 72 K and −0.16 μS at 78 K, against measured ΔG of about −12 mS, −3.2 mS and −50 μS (read at 0.9 T): below 1 % at every temperature, so the fits are carried by the MT term (Eq. 14) with its free coefficient C; (ii) the AL saturation value G00π²/(8 ln(T/Tc)) is 0.73 mS at 68 K, 0.19 mS at 72 K, 0.10 mS at 78 K, so the measured 12 mS and 3.2 mS cannot be AL even if all of it were used (this assumes that the plotted G is the conductance for a square; the bar geometry is not given, Q-8); (iii) for T ≥ 72 K, BSF = ħ/(4eDτGL) is 3–9 T at 72 K and 7–20 T at 78 K, well above the fit field, where Eq. 14 reduces to the HLN form (see D-05).

**Literature.** [C-002] gives the AL form with the same prefactor and states that MT, DOS and WL magnetoresistance share one functional form; [C-001] uses the same extra coefficient C and states the ε ≪ 1 limit (here ε = 0.02–0.15).

**Alternatives.** An inhomogeneous film whose local Tc is shifted by field gives a large negative MC near Tc; not tested.

**Standard practice.** Report fitted parameters with uncertainties and show the AL and MT parts separately (P-2, P-3, P-26).

**Strongest reading.** A single-term (MT-type) expression with free amplitude, dephasing field and crossover field reproduces ΔG(B) at 68, 72 and 78 K in B08D.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d, Eqs. 10, 13, 14; C-001; C-002
- **Would settle it:** the fitted C, D, τφ, Tc with uncertainties and the AL and MT parts shown separately.
- **Summary:** Fits are good at three temperatures, but the AL part is under 1 % and the amplitude is a free, unreported coefficient.

### C-02: ℓφ ≈ 278 nm at 68 K

**Claim (verbatim).** "ℓφ increases with decreasing temperature, reaching approximately 278 nm at 68 K, indicating the development of long-range phase coherence as the system approaches Tc." (p. 6)

**Internal evidence.** Fig. 2b–d legends: ℓφ = 277.81, 135.69 and 28.00 nm at 68, 72 and 78 K. Eq. 18: ℓφ = √(Dτφ). The paper bounds D ≤ 10⁻⁴ m²/s and says τφ rises to "4 × 10⁻¹⁰ s", so ℓφ ≤ √(10⁻⁴ × 4 × 10⁻¹⁰) = 200 nm; 277.81 nm needs τφ = 7.7 × 10⁻¹⁰ s at D = 10⁻⁴ m²/s (1.9 times the quoted value) or D = 1.9 × 10⁻⁴ m²/s at τφ = 4 × 10⁻¹⁰ s (outside the bound). "Approximately" may cover part of this; the numbers are not reported. ℓφ is quoted to five significant figures with no uncertainty. Interpretation: in AL/MT theory ℓφ is a pair-breaking length in the fluctuation propagator, not a measure of the superconducting phase coherence of the condensate.

**Literature.** None needed for the arithmetic.

**Alternatives.** The trend in ℓφ with T is a property of the fit parameters, which are degenerate in a 4-parameter fit of one smooth curve.

**Standard practice.** Uncertainty on fitted lengths (P-3, P-4, P-17).

**Strongest reading.** The fit gives ℓφ of order 200–280 nm at 68 K and a decrease of about an order of magnitude by 78 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; p. 6; Eq. 18
- **Would settle it:** the fitted D and τφ at each temperature with uncertainties.
- **Summary:** The quoted ℓφ is about 1.4 times the maximum allowed by the stated D and τφ bounds, and its "phase coherence" reading is not the one the theory gives.

### C-03: Bc2(0) of 50–150 T

**Check.** The statement is cited to [48] and [49]. [48] (Wang et al., Science 2003) was reached as a Crossref abstract only: Hc2 from Nernst effect in fields up to 45 T, decreasing steeply with doping; no numbers. [49] (Zavaritsky et al., Physica B 294–295, 363 (2001)) was not opened (record only, C-018). The full text read in the first pass was the arXiv version of a different paper by the same authors (Europhys. Lett. 51, 334 (2000), "C-axis negative magnetoresistance and upper critical field of Bi2Sr2CaCu2O8", C-009; the arXiv record carries the EPL DOI, which was found in Phase 7); it gives c-axis Hc2(T) from pulsed fields up to 50 T with a divergent low-T form and no single Hc2(0). Neither source reached supports or contradicts the stated range, which sets the bound on D used in all SF fits.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; C-009; C-013; C-018
- **Would settle it:** the full texts of [48] (Hc2 values by doping) and [49].
- **Summary:** The range could not be checked in the sources reached.

### C-04: SF dominant "across the transition regime"

**Claim (verbatim).** "that establish SF as the dominant mechanism governing MC across the transition regime." (Abstract)

**Internal evidence.** What is shown: B08D, 68–78 K (T/Tc 1.02–1.17), three SF fits (Fig. 2b–d); B18, 80–100 K, four SF fits (Fig. S2b–e). Magnitudes: ΔG(0.9 T) ≈ −12 mS at 68 K and −3.2 mS at 72 K, against a quantum-interference scale of e²/(πh) = 12.3 μS multiplied by α′ ≲ 1 and by a bracket of about 4 at 0.8 T for ℓφ = 278 nm (Phase 7 computation: ≲ 50 μS, or ≲ 190 μS even for α′ = 3.76; the HLN fits at 80–90 K give −1 to −7 μS), so a QI origin cannot account for the MC at 68–72 K; this order-of-magnitude argument supports an SF-type origin there (assumes the same G in both fits). *Reading of "across the transition regime".* The paper's own regime map (Fig. 2h and p. 6) puts SF at 66.5–80 K and assigns the range below Tc to BKT and vortex physics, so the phrase can be read as covering the SF regime above Tc only; read so, the point about analysis below Tc is not an objection to the claim, but the claim then rests on the fits and limits listed next, and the abstract does not say which reading is meant. What is not shown: any MC analysis below Tc (the "BKT" and "SC" regimes in Fig. 2h; Fig. 2a is a normalised R(B) with no fit; SI says only that "the low-field cusp in the MC can be attributed to vortex-driven transport"); fitted parameters; the AL part (< 1 %, C-01) and the identity of the MT and HLN forms (D-05) mean the MC fits do not by themselves separate "SF" from interference at T ≳ 72 K; inhomogeneity and Tc distribution are not tested; the SF theory is applied outside ε ≪ 1 at 90–100 K for B18 (ε up to 0.27, C-05).

**Literature.** [C-001], [C-002] fit the same expressions; [C-002] finds SF magnetotransport extending to about 2.5 times Tc in thick films, so SF at 20–40 % above Tc is not unusual.

**Alternatives.** Field-suppressed Tc distribution in an inhomogeneous film; classical orbital MR; vortex flux flow below Tc.

**Standard practice.** Show parameters and their temperature dependence against theory, fit below Tc with a vortex model if "across the transition" is claimed (P-7, P-8, P-13, P-26).

**Strongest reading.** In B08D between about 68 and 78 K (and qualitatively in B18 from 80 to 100 K), the MC is large and described by an SF-type (AL plus MT) form; QI cannot supply its magnitude. Not shown: SF dominance below Tc, or a mechanism-level separation from alternatives.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 2a–d; Fig. S2b–e; Eqs. 10, 14; C-001; C-002
- **Would settle it:** fitted C, D, τφ versus T with uncertainties compared with theory, and MC analysis below Tc.
- **Summary:** SF-type MC near and above Tc is credible from its size, but "across the transition regime" is not analysed below Tc and the fits are unreported.

### C-05: SF model for B18, 80–100 K

**Claim (verbatim).** "In the temperature range of 80-100 K, the MC data are well described by the SF model [Eq. (17) in the main text], indicating that transport is dominated by SF." (SI Sec. 2)

**Internal evidence.** Fig. S2b–e show good fits at 80, 90, 95 and 100 K; no parameters are printed although the caption says they are in the legend. With Tc = 76.19 K, ε is 0.05, 0.17, 0.22 and 0.27, well above the ε ≪ 1 limit of the formula (the paper states the limit for βLdS at Eq. 16, p. 6). |ΔG| at 1 T (re-read in Phase 7 from 500 dpi crops against the axis ticks, ±0.01 mS) is 0.38 (80 K), 0.15 (90 K), 0.23 (95 K) and 0.31 mS (100 K): non-monotonic, rising by a factor 2.0 between 90 and 100 K (first reading 0.13, 0.19 and 2.4) where an SF contribution should fall; at 105 K Fig. S2f shows a cusp of −48 mS with no fit (D-08).

**Literature.** [C-001] states the ε ≪ 1 and B < kBT/4eD validity limits.

**Alternatives.** Mislabelled or differently conditioned panels; a different mechanism.

**Standard practice.** Parameter table and T-dependence (P-18, P-26).

**Strongest reading.** SF-type expressions can be fitted to each of the four curves; their temperature ordering is anomalous and unexplained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2b–f; Eq. 16 text, p. 6
- **Would settle it:** fitted parameters for all panels and confirmation of the temperature label of each.
- **Summary:** The curves fit individually, but ε exceeds the model's range and |ΔG| rises with T between 90 and 100 K.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
