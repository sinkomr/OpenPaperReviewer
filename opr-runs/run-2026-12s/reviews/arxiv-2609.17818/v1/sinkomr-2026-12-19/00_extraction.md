# Phase 0: Extraction

Reviewed from the arXiv PDF (37 pages, read in full as text; main-text Figs. 1–5 and Supplementary Figs. S1–S8 viewed as page images; the panels that carry quoted values were cropped and re-rendered at 400 dpi). Page numbers below are PDF pages: main text pp. 1–13, references pp. 14–16, main figures pp. 17–21, Supplementary Notes 1–10 pp. 22–37.

Scope check: the paper reports new measurements (a GaAs double quantum dot with charge-sensor entropy measurements), so the review goes on.

## 1. Bibliographic header

- Title: Entropy spectroscopy of a tunable two-site Hubbard molecule
- Authors as printed: Uhjin Kim, Seokyeong Lee, Gibum Yun, Dongsung T. Park, Soobeom Choi, Sangwoo Jeong, Donghoon Kim, V. Umansky, Yunchul Chung, Hyoungsoon Choi, H.-S. Sim, Hyung Kook Choi
- Venue: arXiv preprint, cond-mat.mes-hall (cross-list cond-mat.stat-mech); submitted 15 Sep 2026
- Identifier: arXiv:2609.17818, version v1 (the only version); DOI https://doi.org/10.48550/arXiv.2609.17818
- Reviewed: v1, PDF fetched 2026-12-19. Publicly available.
- Landing page (https://arxiv.org/abs/2609.17818v1, opened 2026-12-19): no correction, expression of concern, withdrawal or retraction notice; no ancillary files listed. The arXiv comment reads "21 pages, 5 figures, Supplementary Materials 16 pages, 7 figures". The supplementary material is in the same PDF (Supplementary Notes 1–10, Figs. S1–S8 (the PDF has eight, the comment says seven), Table S1).

## 2. Abstract (verbatim)

"Determining which microscopic states remain thermally active when tunneling and interactions compete is a central question in Hubbard physics. Here we develop an entropy measurement protocol for a double quantum dot, extending the charge-based approach established for a single dot, and measure the total entropy of a tunable two-site Hubbard molecule realized in a GaAs double dot. By shifting both dot levels together at fixed detuning, the entropy is correctly probed with only a single charge sensor. As interdot tunneling increases, the system evolves from two atomic-like dots through hybridized molecular states to a merged single dot. Across this evolution, the entropy decreases as tunnel-induced energy splitting exceeds the thermal energy and suppresses the occupation of higher-energy states. The measurements resolve the diminishing contribution of antibonding states and the changing thermal contributions of hybridized singlet and triplet states, in quantitative agreement with a two-site Hubbard model. By distinguishing states with the same charge configuration but different orbital and spin content, entropy reveals how tunneling and interactions determine the thermally active states of the minimal Hubbard system."

The arXiv listing's abstract is word for word the same as the paper's.

## 3. Figures, tables and equations

Notation: ΔS is the entropy change along a trace; Ω = exp(ΔS/kB) is the number of equally weighted states it corresponds to. Values read off plots come from 400 dpi crops; the reading uncertainty is stated.

**Eq. (1)** (p. 5, S8): Maxwell relation for a V_LP sweep: (∂S/∂V_LP)|T = ∂(α_LL N_L + α_RL N_R)/∂T. **Eq. (2)** (p. 6, S9): along the δ-axis, (∂S/∂δ) = −(∂N_tot/∂T). **Eq. (3)** (p. 12): (∂S/∂V_LP)|δ = [(α_RR α_LL − α_RL α_LR)/(α_RR − α_LR)] ∂N_tot/∂T = kB ∂N_tot/∂θ, with θ the transition width in gate voltage. Eqs. (S1)–(S11) (pp. 22–32): lever-arm equations, n_L(ε) fit (S5), grand-potential derivation, tanh fit (S10), entropy integral ΔS_i = (kB/Δθ_i) ∫ ΔN_i dV (S11).

**Fig. 1** (p. 17). (a) SEM image: serial DQD, two heating reservoirs (direct and indirect chambers), charge sensor QPC. (b) t_c against V_MG: about 10 µeV at V_MG ≈ −0.14 V to about 390 µeV at −0.075 V (±10 µeV reading); shaded kBTe ~ 20 µeV. (c) T_e,L and T_e,R against I_heat: T_e(0 nA) ≈ 0.22 ± 0.02 K; T_e(10 nA) ≈ 0.48 ± 0.03 K (both QDs); at 20 nA T_e,L ≈ 0.84 K and T_e,R ≈ 0.96 K (±0.03 K); dashed quadratic fit for I_heat < 10 nA runs above the data beyond about 11 nA. Inset: dG/dV_RP against I_heat to 40 nA; peak position constant.
Text (p. 5): "𝑇- is approximately 200 mK" unheated; "reaching nearly 1 K at the maximum applied current (𝐼heat ≈ 20 nA)"; "The minute temperature difference between the two reservoirs, which is about 10 mK".

**Fig. 2** (p. 18). Simulation only. (a) schematic stability diagram with ETP and HTP; (b) Gibbs entropy map; (c) entropy from Eq. (2) along δ-axis trajectories; (d) "apparent entropy" from Eq. (1) along V_LP-axis trajectories, showing spurious lines parallel to the V_LP axis from the ETP and HTP. Simulation parameters (Methods, p. 13): V_L0 = −0.705 V, V_R0 = −0.586 V, E_C,L = E_C,R = 3 meV, E_Cm = 0.3 meV, t_c = 6.5 µeV, α_LL = α_RR = 62, α_RL = 27, α_LR = 28 meV/V, **g_R = g_L = 0.02 e²/h, γ_R = γ_L = 1.5 e²/h/V**, G_0 = 0.1 e²/h; T_e,0 = 100 mK, T_e,1 = 200 mK; step 50 µV. The Gibbs-entropy temperature is not stated. Axes in a.u. with voltages that do not match the offsets in Methods.

**Fig. 3** (p. 19; S5, p. 31). Weak-coupling path (0,0)→(1,0)→(1,1) at ε ~ 300 µeV. (b) Δθ₁ = 0.299 mV, Δθ₂ = 0.302 mV (as printed in the figure; 10 nA heating). (d) ΔS: first peak ≈ ln 3.0, minimum ≈ ln 1.9, second peak ≈ ln 5.8, plateau ≈ ln 4.0 (each ±0.05 in ln Ω). Text (pp. 6–7): "ΔT_e ≈ 300 mK" (p. 7); "k_B T̄_e ~ 40 µeV" (pp. 6–7) with T̄_e = (T_e,0 + T_e,1)/2; "t_c ~ 20 µeV". S5(d): the L-QD and R-QD curves rise to ln 3 and ln 2.9 and plateau at ln 2 each; Fig. 3(d) is their sum.

**Fig. 4** (p. 20). (a–c) weak tunneling; (b) fit n_L(ε): t_c = 6.5 ± 8.2 µeV; (c) ΔS: ETP ≈ ln 5.0, minimum between triple points ≈ ln 4.6, HTP ≈ ln 8.0 (±0.1), right-hand plateau ≈ ln 4.0–4.1; theory line follows the data (small differences ≤ 0.1 between the triple points). (d–f) intermediate tunneling; (e) fit gives t_c = 210.2 ± 9.3 µeV; (f) ETP ≈ ln 2.9, plateau between triple points ≈ ln 2.0, HTP ≈ ln 5.1–5.2, right-hand plateau data ≈ ln 3.4 (3.3–3.5), theory ≈ ln 3.15 (flat). Text: J ~ 58 µeV, "ΔS ∼ kB ln 3". (g–i) merged dot: (h) G has no step; (i) peaks ≈ ln 3.0 at both ends, plateau ≈ ln 2.0–2.1, theory (single-level SQD model in gate-voltage units) follows the data.

**Fig. 5** (p. 21). (a) S(ε) for t_c = 6.9 µeV (red) and 86.4 µeV (blue), taken at the local minimum in the N_tot = 1 region of each δ-axis trace; heating current 20 nA. Red data: ln 3.4 – ln 4.4 for |ε| < 0.1 meV, scatter about ±0.2 in ln Ω; red theory peak ≈ ln 4.65 at ε = 0 (read from the crop; the text says "approaching ΔS(ε) = kB ln 4"); blue data ln 2.3 – ln 2.6 near ε = 0, up to ln 3.0 at ε = −0.15 meV; blue theory peak ≈ ln 2.5; FWHM of theory curves 215 µeV (red) and 302 µeV (blue). Both data sets lie above their theory curves at ε between −0.35 and −0.1 meV by about 0.15–0.3 in ln Ω and agree on the ε > 0 side. (c) S(ε) for t_c = 14.4 µeV (red squares) and 33.7 µeV (blue squares): (0,2) side ln 1–1.5 (red data ≈ ln 1.3–1.5 for −0.45 < ε < −0.2 meV against theory ln 1.0; blue scatter ln 0.85–1.5); peak red data ln 5.0–5.6, theory ≈ ln 5.5; blue data peak ≈ ln 4.0, theory ≈ ln 4.5; (1,1) plateau ≈ ln 4 for both. (b), (d): level diagrams. Heating current for (c) is not stated in the figure or text (the text states 10 → 20 nA only for (a)).

**Table S1** (p. 24): lever arms |α_LL|, |α_RL|, |α_LR|, |α_RR|, α_δ, α_ε (meV/V), no uncertainties: 4(a–c) 62, 27, 28, 62, 91, 69; 4(d–f) 54, 36, 34, 56, 82, 40; 5(a) red 63, 28, 28, 63, 91, 70; 5(a) blue 74, 41, 40, 76, 111, 69; 5(c) red 57, 24, 25, 56, 84, 64; 5(c) blue 62, 28, 30, 60, 96, 64. Recomputed from Eqs. (S2), (S3): all α_δ and α_ε agree with the table to rounding. **No row for Fig. 3 or Fig. 4(g–i).**

**Fig. S1** (p. 22): bias triangles, V_SD = −300 µV, for Fig. 4(a–c). Excited-state energy ΔE = 300 µeV for the data of Fig. 4(a–c) only (p. 24). **Fig. S2** (p. 25): single L-QD, α = 39.7 meV/V; T_e = 187.7 ± 0.4 mK from the Coulomb-blockade peak and 188 ± 5 mK from the charge sensor; hΓ = 6.75 ± 0.01 µeV (Coulomb-blockade case). **Fig. S3** (p. 27): n_L(ε) fit gives t_c = 86.4 µeV. **Fig. S4** (p. 29): bias compensation for opposite-polarity heating currents. **Fig. S5** (p. 31): extraction. **Fig. S6** (p. 34): raw G and ΔS for 10 and 20 nA (for the Fig. 5(a) data set; the ε of this trace is not given): both ΔS curves peak at ≈ ln 4.9 and ≈ ln 8.4, with a plateau between the peaks ≈ ln 4.15 and a right-hand tail ≈ ln 4.45 (each ±0.05 in ln Ω from the 400 dpi crop); the 20 nA curve rises earlier than the 10 nA curve on the first edge by about 0.4 mV in V_LP. **Fig. S7** (p. 35): ΔS maps. **Fig. S8** (p. 36): calculated Ω(ε) and FWHM against t_c.

## 4. Methods

Samples and device (Methods p. 11; Device Characterization p. 4): one GaAs/AlGaAs 2DEG device (75 nm deep), Ti/Au gates, serial DQD, charge-sensor QPC, two reservoirs each with a direct and an indirect heating chamber. One device; no statement of how many devices, cooldowns or gate settings were tried. Effective charge labels (0,0), (0,1), (1,0), (1,1) stand for actual occupations (4,10), (4,11), (5,10), (5,11) (p. 7, for Fig. 4(a–c)); the occupations for Fig. 4(d–i) and Fig. 5 are not stated.

Samples shown by each part (p. 7–9): Fig. 3 – one gate setting (t_c ~ 20 µeV); Fig. 4 – three gate settings (t_c = 6.5 ± 8.2 µeV; 210.2 ± 9.3 µeV; merged dot); Fig. 5(a) – t_c = 6.9 and 86.4 µeV; Fig. 5(c) – t_c = 14.4 and 33.7 µeV. In total ten different t_c values appear: ≈ 20 (Fig. 3), 6.5, 210.2, ≈ E_C (Fig. 4), 6.9, 86.4, 14.4, 33.7. The abstract and conclusion do not list samples. Fig. 1(b) shows about ten t_c values against V_MG.

Instruments and settings: dilution refrigerator, base 50 mK; electron temperature ≈ 200 mK (Coulomb-blockade thermometry on a single dot, Fig. S2: 187.7 ± 0.4 mK); lock-in at 101 Hz, V_AC = 30 µV on the CS; current-to-voltage converter with a gain given in the text (exponent garbled in extraction; not needed). Heating: currents of opposite polarity through two QPCs (I_1 = −I_2), 10 nA (Figs. 3, 4) or 20 nA (Fig. 5(a)).

Procedure: for each trace, G measured along a straight path in (V_LP, V_RP) (δ-axis: V_RP = [(α_LL − α_RL)/(α_RR − α_LR)] V_LP + const) with and without heating; averaged; fitted with sums of tanh steps plus a linear background (S10); N_i obtained by subtracting the other fitted step and the background and normalizing by the fitted step height; ΔN = N_hot − N_cold; ΔS_i = (kB/Δθ_i) ∫ ΔN_i dV (S11), with Δθ_i the fitted change of the broadening; the result is the sum over transitions. t_c from fits of n_L(ε) to Eq. (S5) with T_e from the broadening. Lever arms from bias triangles (S1). Theory: two-site Hubbard Hamiltonian with one level per dot (N_tot ≤ 2), Gibbs entropy; the single-dot model for Fig. 4(i).

Statistics: none reported. No uncertainty on any ΔS value or plotted S(ε); error bars on t_c in Fig. 4(b), (e) only; none on Table S1 or on T_e, ΔT, k_B T̄_e.

Left unstated: (i) the temperatures, E_C, E_Cm and lever arms used for the theory curves in Figs. 4 and 5 (Methods list parameters only for Fig. 2); (ii) the lever arm used for Fig. 3 and the actual T_e,0 and T_e,1 for each data set; (iii) the ratio of charge-sensor sensitivities g_L/g_R; (iv) the number of averaged sweeps and the sweep rate; (v) how the "local minimum" in Fig. 5 was chosen when the trace is noisy; (vi) uncertainties on t_c for Fig. 5; (vii) the heating current for Fig. 5(c); (viii) the bias range over which excited states were searched; (ix) the occupation numbers for Fig. 4(d–i) and Fig. 5; (x) the temperature at which the Gibbs entropy in Fig. 2(b) is evaluated.

## 5. Supplementary material

Supplied (in the PDF): Notes 1–10, Figs. S1–S8, Table S1, supplementary references. Referred to in the main text and not supplied: none found. No ancillary files on arXiv; no published version exists yet (v1 only). The arXiv comment says seven supplementary figures; the PDF has eight.

## 6. Data and code availability

No data-availability or code-availability statement, and no acknowledgements or author-contribution section, appear in the PDF.

## 7. Headline claims

1. (Abstract, p. 1) "Here we develop an entropy measurement protocol for a double quantum dot, extending the charge-based approach established for a single dot" – tier 2.
2. (Abstract) "By shifting both dot levels together at fixed detuning, the entropy is correctly probed with only a single charge sensor." – tier 2.
3. (Abstract) "As interdot tunneling increases, the system evolves from two atomic-like dots through hybridized molecular states to a merged single dot." – tier 1.
4. (Abstract) "Across this evolution, the entropy decreases as tunnel-induced energy splitting exceeds the thermal energy and suppresses the occupation of higher-energy states." – tier 2.
5. (Abstract) "The measurements resolve the diminishing contribution of antibonding states and the changing thermal contributions of hybridized singlet and triplet states" – tier 2.
6. (Abstract, p. 2) "in quantitative agreement with a two-site Hubbard model" – tier 2.

Claims of note that are not counted as headline (the abstract's results do not depend on them; they sum up, frame or look ahead):

- (Abstract, last sentence) "By distinguishing states with the same charge configuration but different orbital and spin content, entropy reveals how tunneling and interactions determine the thermally active states of the minimal Hubbard system." – tier 2; it restates the headline results in general terms.
- (p. 3) "their evolving degeneracies should produce distinct entropy signatures … but these have not yet been resolved experimentally" – tier 1 (novelty).
- (p. 4, p. 10) "provides a practical route toward larger QD-based Hubbard simulators" – tier 2 (outlook, not tested on more than two dots).

## 8. Open questions

- Q-1 (pp. 6–7, Fig. 1(c)): the stated k_B T̄_e ~ 40 µeV (464 mK) does not follow from T_e,0 ≈ 200 mK and ΔT_e ≈ 300 mK (T̄_e ≈ 350 mK ≈ 30 µeV) or from Fig. 1(c) (T̄_e ≈ 0.35 K). Which temperatures were used for each data set and each theory curve?
- Q-2 (pp. 8–10, Figs. 4–5): which T_e, E_C, E_Cm, α and t_c enter each theory curve, and were any of them adjusted to the data?
- Q-3 (Figs. 3–5): no uncertainty on any ΔS; what are the statistical errors (number of averaged sweeps, scatter)?
- Q-4 (p. 8, Fig. 4(b)): t_c = 6.5 ± 8.2 µeV is consistent with zero; the values 6.9, 14.4 and 33.7 µeV used in Fig. 5 have no stated uncertainty.
- Q-5 (p. 7, Table S1): which lever arm gave ΔT_e ≈ 300 mK for Fig. 3?
- Q-6 (pp. 7–9): T_e,1/T_e,0 ≈ 2.3 (10 nA) and ≈ 4 (20 nA); is the finite-difference derivative a good approximation to ∂N/∂T when the entropy itself changes strongly between T_e,0 and T_e,1 (e.g. Fig. 4(f), J ≈ k_B T)?
- Q-7 (S3 p. 28; Fig. 2 and Methods p. 13): "Because our CS has a slightly different sensitivity to the L-QD and R-QD": how large is g_L/g_R, and does it change the extracted ΔS? The simulation in Fig. 2 uses g_L = g_R.
- Q-8 (S2, p. 25): the Coulomb-blockade check was done at base temperature (≈ 188 mK) for a single L-QD with α = 39.7 meV/V, while the DQD lever arms in Table S1 are 54–76 meV/V; was the heated temperature checked independently?
- Q-9 (Fig. 1(c) against p. 5): "about 10 mK" difference between reservoirs; Fig. 1(c) shows ≈ 0.1 K at 20 nA, the current used for Fig. 5(a).
- Q-10 (Fig. 5(a), p. 9): theory curve peak is ≈ ln 4.65 where the text says "approaching ΔS(ε) = kB ln 4".
- Q-11 (S6, p. 34): which ε does Fig. S6 show, and is the shift of the rising edge between 10 and 20 nA consistent with "no discernible change"?
- Q-12 (Fig. 4(f), p. 8): data plateau ≈ ln 3.4 against "ΔS ∼ kB ln 3" in the text and ≈ ln 3.15 in the theory line.
- Q-13 (end of main text): no data or code availability statement.
- Q-14 (Methods): one device, one cooldown? Were the six t_c values in Fig. 5 taken in the same cooldown and gate configuration?
- Q-15 (p. 8): J ≈ 58 µeV needs E_C − E_Cm ≈ 3.04 meV (J = 4t_c²/(E_C − E_Cm)); how were E_C and E_Cm determined for this device?
- Q-16 (Fig. 5(a)): data peak centred near ε ≈ −0.07 meV against 0 for theory; is there an ε offset, and what is the ε uncertainty from the lever-arm matrix?
- Q-17 (p. 3): is "have not yet been resolved experimentally" consistent with ref. 23, which reports a ΔS = kB ln 4 feature from bonding and antibonding states?
- Q-18 (Fig. 5(c)): red data in the (0,2) region lie at ≈ ln 1.3–1.5 where theory gives ln 1.0.
- Q-19 (p. 9): "no excited states were observed within the applied bias range" – what range, and for which data sets?
- Q-20 (Fig. 2, Methods p. 13): axes are in a.u. and the voltage values do not match V_L0 and V_R0 given in Methods.
