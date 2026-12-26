# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A new approach for the determination of the activation parameters of structural relaxation of metallic glasses
- **Authors (as printed):** J.B. Cui, S.L. Scherbakov, E.V. Goncharova, A.S. Makarov, G.J. Lyu, J.C. Qiao, N.P. Kobelev, V.A. Khonik
- **Venue:** arXiv (cond-mat.dis-nn), arXiv:2612.33165v1, submitted 20 Dec 2026; 7 pages, 2 figures. Publicly available.
- **Notices:** none on the listing page (https://arxiv.org/abs/2612.33165v1); no ancillary files listed.

## 2. Abstract (verbatim)

"A new method is proposed for estimating the relaxation time of metallic glasses from isothermal measurements of shear viscosity and shear modulus, explicitly accounting for the activation entropy ∆S. Estimates of ∆S obtained from experiments specifically designed for this purpose show that including this entropic contribution substantially reduces the activation Gibbs free energy. Consequently, incorporating ∆S is essential for a rigorous analysis of the relaxation kinetics in metallic glasses."

The listing abstract is the same.

## 3. Figures, tables, equations

- **Eq. 1–3 (p. 1–2):** Arrhenius law with ΔΦ = ΔH − TΔS; f0* = f0 exp(ΔS/kB); ΔH0 = kBT ln(f0* t).
- **Eq. 4–8 (p. 2):** η = σ/(3 ε̇); η(t) = Bt + η0; g(t) = G/G0 − 1 = C ln(1 + t/θ); τ = η/G.
- **Eq. 9–12 (p. 2):** ΔH = kBT ln[B f0 exp(ΔS/kB) t / G0]; f0app = G0⁻¹ B f0 exp(ΔS/kB).
- **Eq. 13 (p. 3):** ΔH0 = A T under linear heating, A ≈ 3.17×10⁻³ eV/K, cited to [24].
- **Eq. 14–15 (p. 3):** ΔS/kB = A/kB − ln(B f0 t0 / G0).
- **Fig. 1 (p. 3):** η(t) to ≈ 33 000 s at 0.80, 0.83, 0.86, 0.89 Tg for four glasses (panels a–d: La20Ce20Y20Ni20Al20, Pd40Cu30Ni10P20, Zr50Cu34Ag8Al8, Zr56Co28Al16); no Cu49Hf42Al9 panel. Caption: "Pearson's R-values confirming linear time behavior are not worse than 0.97." Dashed fit lines are drawn from t ≈ 10 000 s. Data bend below the lines at late times in several curves.
- **Table 1 (p. 4):** Tg, G0 (≈32, 34, 35, 17, 40 GPa), B (GPa), B/G0, ΔS/kB for five glasses × four temperatures. B column headed "±0.1 GPa". Caption: "assuming the preannealing time t0 = 100 s and true attempt frequency f0 = 1 × 10¹² Hz". Pd row also lists "f0* = 3 × 10¹⁸ s⁻¹".
  - ΔS/kB: Pd 2.8, 3.1, 3.6, 3.9; Zr-Co 2.3, 2.9, 3.4, 4.0; "Zr50Cu40Ag4Al6" 2.1, 2.7, 3.2, 3.6; La 3.4, 3.8, 4.3, 5.1; Cu-Hf 2.4, 2.7, 3.5, 4.0.
  - Zr-Cu B: 60.1, 32.7, 20.0, 12.6 GPa; B/G0 printed 1.72, 1.02, 0.62, 0.39 (with G0 = 35 GPa: 1.72, 0.93, 0.57, 0.36).
- **Fig. 2 (p. 5):** g(t) for Zr56Co28Al16 at 0.80 and 0.89 Tg, log time 60–10⁴ s; g reaches ≈ 0.013 and ≈ 0.016 (± 0.0005, read from plot). Data lie below the Eq. 6 fit under ≈ 1000 s at 0.80 Tg.

## 4. Methods

- **Samples (p. 3, Experimental):** "Glassy Pd40Cu30Ni10P20, Zr56Co28Al16, Zr50Cu34Ag8Al8, Cu49Hf42Al9 and high-entropy La20Ce20Y20Ni20Al20 (at.%)", ribbon (30 µm) and bulk (2 mm). Table 1 names "Pd40Cu40Ni10P20" and "Zr50Cu40Ag4Al6" instead. Abstract names none; conclusion says "five MGs". Fig. 1 shows four; Fig. 2 one.
- XRD amorphousness; DSC Tg (onset, 3 K/min, Hitachi DSC 7020).
- Creep: DMA "TA 850", stress control, N2; heated, annealed 10 min, loaded σ = 100 ± 5 MPa; ≈ 9 h; new sample per test.
- G0 at room temperature by RUS (bulk); G(t) at temperature by EMAT, 500–600 kHz, started right after heating; new sample per temperature.
- Discussion (p. 4): t0 = 600 s + 30–40 s transient, taken as 630 s. f0 = 1×10¹² Hz from boson-peak argument.
- **Not stated:** number of replicates; heating rate to the test temperature; fit window and procedure for B, η0; uncertainties on G0, ΔS/kB, t0, A; how G0 values were obtained per glass; data for g(t) fit parameters C, θ.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A new method estimates MG relaxation time from isothermal viscosity and shear modulus, accounting for ΔS (abstract; §6). Tier 2.
2. Eq. 15 yields ΔS from B/G0, t0 and f0 (§2). Tier 2.
3. ΔS/kB ranges from 2.1 to 5.1 (§5, §6). Tier 2.
4. ΔS increases systematically toward Tg (§6). Tier 2.
5. ΔS substantially reduces ΔΦ and lowers τ by one to two orders of magnitude (abstract; §5, §6). Tier 2.
6. ΔS is a major parameter, essential for rigorous analysis (abstract; §6). Tier 2.

## 8. Open questions

- Q-1: Table 1 caption gives t0 = 100 s, the Discussion 630 s; which produced the column? (p. 4)
- Q-2: Why does the Table 1 Pd entry give f0* = 3×10¹⁸ s⁻¹, against Eq. 2 with ΔS/kB ≈ 3? (p. 4)
- Q-3: Where is the Cu49Hf42Al9 viscosity panel? (p. 3)
- Q-4: Which compositions are right: Experimental or Table 1? (p. 3–4)
- Q-5: Why do three Zr-Cu B/G0 values differ from B/G0? (p. 4)
- Q-6: Can Eq. 13 (linear heating) be equated with an isothermal expression at t0? (p. 3)
- Q-7: Eq. 5 counts t from creep start and needs t ≫ t0; what is t in Eq. 14 where t = t0? (p. 2–3)
- Q-8: How sensitive is ΔS/kB to f0 and A? (p. 3–5)
- Q-9: Does "generally agree with 4–15" hold for values of 2.1–5.1? (p. 5)
- Q-10: Does [36] report 18–32 kB? (p. 5)
- Q-11: Are refs [12] and [35] the same paper? (p. 6–7)
- Q-12: "In this work, we suggest a new method for the calculation of the activation enthalpy", but title and abstract speak of entropy and relaxation time; which is the method's output? (p. 2)

No text addressed to a reviewer or AI system was found.
