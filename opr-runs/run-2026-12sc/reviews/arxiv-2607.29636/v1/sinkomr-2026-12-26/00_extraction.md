# Extraction

## 1. Bibliographic header
- Title: Continuous Tuning of the Charge-Phase Uncertainty in a Josephson Junction
- Authors: Irena Padniuk, Xianzhe Zeng, Juan Carlos Cuevas, Joachim Ankerhold, Klaus Kern, Christian R. Ast
- arXiv:2607.29636v1 [cond-mat.supr-con], submitted 31 Jul 2026 (PDF dated August 3, 2026). Public.
- Notices: none found on https://arxiv.org/abs/2607.29636v1 (only v1 listed; no ancillary files).
- 17 pages: main text (pp. 1-8), supplementary material (pp. 9-17).

## 2. Abstract
"Quantum mechanics constrains conjugate observables from being simultaneously measurable with arbitrary precision. In a Josephson junction, these are the transferred electric charge and the quantum-mechanical phase difference between the superconducting domains. Which of them fluctuates determines the supercurrent: a dissipative trickle of single Cooper pairs in one limit, a coherent dissipationless flow in the other. Bridging both regimes in one device remained elusive because the Josephson and charging energies are fixed at fabrication. Here, we use the tunable tunnel junction of a scanning tunneling microscope at millikelvin temperature to vary their ratio continuously over many orders of magnitude. In this way, we monitor the smooth transition between incoherent and coherent Cooper pair flow in a single junction, revealing the quantum-to-classical transition in a controlled way."
The arXiv listing abstract is the same.

## 3. Figures, tables, equations
- Fig. 1 (p. 2): (a) I/G_N vs V for 0.007 <= G_N/G0 <= 28.5; inset I/G_N^2 near zero bias. (b) schematic G and G^2 lines. (c) normalized I(V) within +-20 uV vs G_N.
- Fig. 2 (p. 3): I_S (data), I_C (channel fit), I_C (AB), I_S (DCB), I_S (qIZ) vs G_N. Read from crop at 400 dpi (+-15 %): I_S(0.0072 G0) ~ 4.7 pA; I_S(1 G0) ~ 2.6e-8 A (data), ~ 5e-8 A (qIZ); at 28.5 G0 I_C(fit) ~ 3.6e-6 A, I_C(AB) ~ 2.6e-6 A. Lower inset I_S/I_C from ~0.007 to a dashed line at ~0.67; ratio ~0.01 near 0.011 G0.
- Fig. 3 (p. 4): (a) MAR fits. (b) channel transmissions and multiplicities vs G_N: at 0.0072 G0, channel 1 is at ~0.0036 and the sum at ~0.0072 (+-5 %); channel 2 first appears near 0.14 G0; up to 42 channels. (c) current-phase relations.
- Fig. 4 (p. 5): (a) qIZ I(V). (b) E_J/E_C and beta_C vs G_N: E_J/E_C = 1 near 1.8 G0; beta_C from ~1e-5 to ~3e-2. (c) "Phase Rotation (2pi/e-)": data ~60 at 0.0072 G0, ~1e-4 near 1 G0 (the dashed sensitivity line); no data above ~1 G0. (d) normalized rotation: scatter ~+-0.1 around 1 below 0.2 G0. (e) data and models at 0.0072 and 28.5 G0; low-G peak ~4.5 pA near 2-3 uV; high-G curve scaled by 1/300000.
- Fig. S1 (p. 9): second dataset, 0.007-36.6 G0.
- Eqs.: S3/S18 (transmission), S14 (G_N = G0 sum tau), S15-S19 (current-phase relation, AB), S26 (beta_C = 2 pi^2 rho^2 E_J/E_C), S29-S43 (qIZ), S35 (simplified J(t)), S36-S37 (validity), S44-S49 (limits), S53 (dphi/dn = 4 pi G0/G_ZB).

## 4. Methods
- STM, dilution refrigerator, base temperature 10 mK; polycrystalline V tip, V(100) sample (p. 9). Gaps 700 ueV (tip), 750 ueV (sample) (pp. 2, 9).
- Constant height, voltage bias, setpoint current varied at V_set = 4 mV; |V| < 4 mV; fine grid near zero (p. 9).
- V_J = V_B - R_L I with R_L = 484.1 Ohm (p. 9). I_S = mean of |max| at both polarities. G_ZB from linear fit over +-1.3 uV (p. 9).
- MAR channel fits, channels added one at a time (p. 11).
- qIZ parameters (p. 16): Delta = 0.7/0.75 meV, C_J = 1 fF, R_env = 67.32 Ohm, R_L = 484.1 Ohm, T = 10 mK, "noise broadening of 4.4 uV".
- Samples: main text one junction (Figs. 1-4, 0.007-28.5 G0); SM one further junction (Fig. S1, 0.007-36.6 G0).
- Unstated: how R_L, R_env, C_J and the broadening were determined; the functional form and width convention of the broadening; uncertainties on any plotted or quoted quantity (except the 0.96 +- 0.03 transmission); MAR fit residuals; number of spectra; the origin of the sensitivity limit in Fig. 4(c).

## 5. Supplementary material
Supplied in the same PDF (Sections I-VII, Fig. S1). No missing item is referred to.

## 6. Data and code availability
Data: "All data needed to evaluate the conclusions are present in this paper and/or the Supplementary Material." Code: from the authors on reasonable request (p. 5).

## 7. Headline claims
1. Continuous tuning of E_J/E_C over many orders of magnitude (Abstract; tier 2).
2. Bridging both regimes in one device remained elusive (Abstract; tier 2).
3. I_S crosses smoothly from quadratic to linear in G_N (Abstract, p. 2; tier 2).
4. The data trace a transition from dissipative to dissipationless pair tunneling (p. 2, p. 5; tier 2).
5. This reveals the quantum-to-classical transition in a controlled way (Abstract; tier 3).
6. Charge-phase uncertainty is continuously tuned (Title; tier 3).

## 8. Open questions
- Q-1: What sets the crossover conductance: E_J/E_C, or the voltage broadening? (pp. 2, 4, 16)
- Q-2: How were R_env = 67.32 Ohm and the 4.4 uV broadening obtained, and do they match Ref. [27]? (pp. 3, 16)
- Q-3: Does the zero-bias conductance at low G_N measure the junction or the broadening? (p. 4)
- Q-4: Fig. 3(b) shows channel 1 at half the total below 0.1 G0; the SM says one channel. (pp. 4, 11)
- Q-5: Caption of Fig. 4 gives rotation proportional to G_N^2; the data fall with G_N. (p. 5)
- Q-6: SM says both E_J/E_C and beta_C cross unity near G0; main text says beta_C stays well below one. (pp. 4, 13-14)
- Q-7: Is the validity condition on Eq. S35 the one in the cited derivation? (p. 14)
- Q-8: What resolution limits "G_ZB -> infinity", and how accurate is R_L? (p. 2)
- Q-9: Is the E_J/E_C tunability premise ("fixed at fabrication") consistent with flux-tunable devices and earlier STM work? (p. 1)
