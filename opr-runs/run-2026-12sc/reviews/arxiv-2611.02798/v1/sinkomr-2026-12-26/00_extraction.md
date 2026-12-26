# Extraction

## 1. Bibliographic header

- Title: Coulomb Blockade in a One-Dimensional Array of Strong Josephson Junctions
- Authors as printed: Bayan Karimi, Ze-Yan Chen, Jukka P. Pekola, T. Yamamoto, M. Houzet, L. I. Glazman
- Server: arXiv:2611.02798v1 [cond-mat.mes-hall], 2 Nov 2026 (dated November 3, 2026 in the PDF); publicly available
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2611.02798v1); no ancillary files listed

## 2. Abstract (verbatim)

"We measure current across a voltage-biased, long array of Josephson junctions. Current-voltage characteristics do not reveal any critical current and instead display the presence of threshold voltage and finite activation energy, consistent with the Coulomb blockade. However, the respective energy scale is well below the value prescribed by a single-island geometric capacitances. We explain it by strong quantum fluctuations of charge associated with a large value of Josephson energy, EJ ≫ EC, where EC is the charging energy associated with the inter-island capacitance. Comparison between the data and theory points to an exponential (in parameter EJ/EC) suppression of the threshold. We achieve a quantitative agreement with theory by accounting for charge-e solitons associated with the quasiparticles entering the array from its leads. This scenario however underestimates the current below threshold in comparison with the experiment."

The listing abstract is the same apart from TeX markup.

## 3. Figures, tables and equations

- Fig. 1 (p. 2): SEM of the array (~1 mm, scale bar 2 µm, extra shadow-evaporation strips beside the chain) and circuit.
- Fig. 2 (p. 3): I–V at T ≈ 42.9 mK on three scales. Left: hysteretic jumps near ±0.3 V. Middle: current oscillations with period ≈ 0.38–0.4 mV (read ± 0.03 mV). Right: flat region to about ±(60–80) µV; "threshold region (switching)" drawn from ≈57 to ≈91 µV (read ± 3 µV).
- Fig. 3 (p. 3): (a) I–V at 43–198 mK; (b) I(1/T) at 10 µV with Arrhenius fit; (c) E(V) at 10–70 µV: 41, 30, 26, 24.5, 19.5, 12.4, 8.3 µeV (± 0.5) with a straight line reaching E = 0 at ≈ 86–87 µV.
- Fig. 4 (p. 4): E/[0.527 eVth] against V/Vth for Vth = 90, 100, 110 µV, with the curve of Eq. (16).
- Fig. S1 (p. 7): linear-scale I(1/T) with exponential fits at 10–70 µV, 13 temperatures each (43–143 mK).
- Eq. (1): λ = (8/√π)(8EJ³EC)^{1/4} exp(−√(8EJ/EC)). Eqs. (2)–(8): sine-Gordon model and boundary conditions. Eq. (9): Vth = 2√(λ/Cg). Eqs. (10)–(12): barrier for charge-2e solitons. Eqs. (13)–(16): barrier with a charge-e jump.

Values in the text (pp. 2–5): N = 825; RN ≈ 8.96 MΩ; R ≈ 10.9 kΩ; EJ/kB ≈ 0.684 K (59 µeV); EC/kB ≈ 0.226 K (20 µeV); λ ≈ 2.5 µeV (Eq. 1) and 2.0 µeV (Cooper-pair box); Cg ≈ 50 aF; Eg ≈ 1.6 meV; EJ/Eg ≈ 0.04; e/(2√(C Cg)) ≈ 177 µV; E(10 µV) ≈ 42 µeV; extrapolated Vth ≈ 87 µV; theory 2e: Vth ≈ 158 µV, E(0) ≈ 202 µeV; theory e: Ṽth ≈ 113 µV, E(0)/eṼth ≈ 0.53; experiment E(0)/eVth ≈ 0.6; ℓs ≈ 12; ℓ* ≈ 87; ω* ≈ 18 µeV; disorder: average Vth ≈ 382 µV, width 78 µeV.

Extracted from the vector figures of Fig. S1 (marker centres; y calibrated on the tick marks; x on the panel's temperature range). Exponential fits to I on a linear scale give 41.0, 30.0, 26.1, 24.4, 19.3, 12.4, 8.2 µeV, reproducing Fig. 3(c). Straight-line fits to ln I give, for points above 1 pA: 45.6, 33.0, 32.7, 30.7, 21.1, 12.8, 17.2 µeV; above 0.2 pA: 50.4, 41.3, 42.6, 36.2, 36.2, 24.7, 17.2 µeV.

Phase 7 re-extracted all 91 points from a 900 dpi rendering: linear fits 41.4, 30.1, 25.9, 24.4, 19.3, 12.3, 8.2 µeV and 1 pA ln I fits 45.7, 33.2, 32.9, 30.3, 21.1, 12.7, 17.0 µeV agree; 0.2 pA fits give 49.9, 41.6, 41.3, 37.4, 31.9, 19.2, 17.0 µeV (sensitive to near-zero points).

The PDF text layer of page 7 also holds a fit report that is not visible on the rendered page: "A*exp(-B*x)", B = 0.34827 ± 0.05019 (= 30.0 ± 4.3 µeV), reduced chi-square 1.598, R² 0.944. It matches the 20 µV panel.

## 4. Methods

- Sample: one array, N = 825 Al/Al2O3/Al junctions, angle evaporation, Si substrate (pp. 2, 6). The abstract, text and conclusion all refer to this one array; all data figures show it.
- Parameters: EJ from RN by Ambegaokar–Baratoff with Δ ≈ 200 µeV; EC from Coulomb-blockade thermometry at ≈4.2 K; Cg from a formula for an island 1.5 µm × 0.2 µm at 500 µm from a ground, εr = 11.9 (p. 2).
- Transport: dc voltage bias through a divider, current amplifier (Fig. 1b); base temperature ≈43 mK; temperature series.
- Analysis: Arrhenius fits at 10–70 µV; linear extrapolation of E(V) to zero.
- Left unstated: junction area and measured C; thermometer data for EC; sweep direction and rate; number of sweeps per point; amplifier offset and noise; how switching traces are averaged; fit weighting and uncertainties; why 166.6 and 194 mK are not in the fits; island volume basis; filtering of lines.

## 5. Supplementary material

Fig. S1 is included in the PDF. Nothing else is referred to. Ref. [27] (simulations) is "in progress" and not available.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. No critical current; threshold voltage and finite activation energy consistent with Coulomb blockade (abstract; p. 6). Tier 1.
2. Threshold in the range 60–90 µV (p. 2). Tier 1.
3. Threshold ≈ 87 µV from extrapolated activation energy (p. 2, 5). Tier 2.
4. Reduced energy scale explained by strong charge fluctuations, EJ ≫ EC (abstract). Tier 2.
5. Data and theory point to exponential suppression in EJ/EC (abstract). Tier 2.
6. Quantitative agreement with a charge-e soliton theory (abstract; p. 6). Tier 2.
7. The scenario underestimates the sub-threshold current (abstract). Tier 1.

## 8. Open questions

- Q-1 (p. 3, 7): Do the activation energies survive a fit of ln I, and what are their uncertainties?
- Q-2 (p. 7): Why do the fits stop at 143 mK when data to 198 mK are shown?
- Q-3 (p. 4): How does E(0)/eVth ≈ 0.6 follow from E ≈ 42 µeV and Vth ≈ 87 µV?
- Q-4 (p. 2): How accurate are EC and Cg, which set the theory values?
- Q-5 (p. 2): Is EJ/EC ≈ 3 large enough for Eq. (1)?
- Q-6 (p. 5): Does the quasiparticle condition hold up to 200 mK?
- Q-7 (p. 4–5): Why should the clean-array theory apply when the paper's disorder estimate is 382 µV?
- Q-8 (p. 2): Can an exponential dependence on EJ/EC be shown with one device?
- Q-9 (p. 6): Ref. [23] title reads "ultrasmall trilayer Josephson junctions Available".
- Q-10 (p. 3): Fig. 3(a) and the insets of Fig. 3(b)/S1 list different temperatures (43.22 … 197.69 mK and 42.95 … 194.01 mK); are these different data sets?
