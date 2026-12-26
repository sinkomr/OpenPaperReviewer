# Methods deep-dive

## Topic 1: dc and differential transport
**What the paper does.** Current bias I14, ac and dc voltages V14, V12, V23, V34 at 10 mK (pp. 2–3).
**What standard practice requires.** Sweep direction, excitation amplitude and reverse sweeps where hysteresis matters [C-007].
**Assessment.** Sound in showing both dV/dI and dc V, which agree; the dc voltages satisfy V12+V23+V34 = V14 within 0.3 µV from 0.55 µA up (after removing zero offsets). Gap: sweep direction, lock-in settings and the gate density of Fig. 1 are not stated.
**Claims affected.** A-03, B-05.
**What would close it.** A measurement-settings paragraph and up/down traces.

## Topic 2: conductance matrix
**What the paper does.** Extracts a six-terminal matrix at n = 1×10¹² cm⁻² (Fig. 3a; SI).
**What standard practice requires.** The matrix values, their uncertainties, and a comparison of predicted with measured resistances.
**Assessment.** Gap. Line widths read as conductances (legend 0.74 and 8 mS; G ∝ width, ±5 %) predict R14 = 71, R23 = 11, R12 = R34 = 30 Ω against 59, 8, 23, 26 Ω at 1.3 µA in Fig. 1.
**Claims affected.** C-01.
**What would close it.** A table of Gij with the raw configurations.

## Topic 3: RSJ network model
**What the paper does.** Four mirror-folded nodes, six RSJ links, no capacitance, noise or heating; Ic chosen to fit (pp. 3–4).
**What standard practice requires.** Comparison with all measured voltages and with simpler networks; heating can matter where normal and supercurrents coexist [C-012].
**Assessment.** The model reproduces the NDLR qualitatively. Gap: V34 and V12 are not compared, no simpler network is shown, no fit criterion.
**Review calculation (reproducible).** Nodes 1–4, node 4 grounded. Links 12, 13, 14, 23, 24, 34 with conductances 8.00, 4.59, 8.01, 4.54, 4.59, 7.99 mS (Fig. 3a widths, folded as G12' = G12+G16, G13' = G13+G15, G23' = G23+G56+G25+G36, G24' = G24+G46, G34' = G34+G45). Phases obey current conservation with Iij = Ic sin(ϕi−ϕj) + Gij (ħ/2e)(ϕ̇i−ϕ̇j); fourth-order Runge–Kutta, time average after discarding the first quarter. Fits minimise rms error in V14, V23, V12 on 0.45–0.75 µA in 0.01 µA steps; random search with successive narrowing (not a proof of the global optimum).

| Network (Ic12,13,14,23,24,34 in nA) | Negative dV23/dI14? | rms (µV) |
|---|---|---|
| Caption values 250,190,178,12,190,250 | yes, reproduces the paper's curve | 3.5 |
| Non-neighbour Ic = 0: 480,0,0,460,0,480 | yes, but V23 falls to zero | 7.1 (V14,V23 only) |
| Best local-only, three-voltage search: 476,0,0,457,0,482 | yes, but V23 falls to zero above 0.62 µA (measured 8–13 µV) | 5.9 |
| All six free: 212,176,261,88,84,255 | yes | 2.2 |
| Caption Ic, neighbouring G only | no | – |
| Neighbouring Ic and G only | no | – |

Verification check on local-only sets: a grid of 648 (Ic12, Ic34 = 100–600 nA, Ic23 = 12–550 nA) gave 18 with first switching at 0.49–0.57 µA and a V23 drop at 0.55–0.75 µA; 5 keep V23 above 3 µV afterwards, with dips no deeper than −0.04 kΩ, V23 ≈ 19–23 µV at 0.7–0.8 µA and rms (V14, V23) ≥ 10 µV. The grid is coarse.
**Claims affected.** C-05, C-06, C-08, C-10, C-12.
**What would close it.** Publish code, matrix and fit; show all four voltages.

## Topic 4: magnetic interference and decomposition
**What the paper does.** Maps to ±1 mT; fits Ic,14(B) with sinc plus Gaussian (Fig. 4).
**What standard practice requires.** Stated functional forms and an identifiability check; a monotonic Gaussian-like decay is tied to geometry [C-003].
**Assessment.** Maps are clear. Gap: one Gaussian fits the central lobe as well as the two-term sum (rms 0.026 against 0.025), so the weights are not determined.
**Claims affected.** D-07, D-09.
**What would close it.** Model comparison with uncertainties; wider field range.

## Topic 5: temperature dependence
**What the paper does.** Overlays long and short ballistic curves on a map (Fig. 2f).
**What standard practice requires.** An explicit formula with gap and length [C-004].
**Assessment.** Gap: neither formula is stated; the short curve ends at 0.60 K, below the 1 K Tc quoted.
**Claims affected.** B-07, B-08.
**What would close it.** Extracted Isw(T) with stated fits.

## Topic 6: controls, replication and availability
**What the paper does.** Cites five further devices and two control devices in an SI (pp. 3–4).
**What standard practice requires.** The data in an accessible supplement.
**Assessment.** The control design is well chosen; the data are not available. No data or code statement.
**Claims affected.** B-10, B-11, C-12, C-13, C-14, C-15.
**What would close it.** Post the SI and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and procedures | departs | Topic 2; C-01, D-06 |
| P-3 | Control devices shown | not enough detail to tell | C-13, C-14 |
| P-4 | Fitting steps described | departs | Topics 3, 4 |
| P-5 | Conclusions match results | departs | C-05, C-06, D-09 |
| P-6 | Text, figures, model agree | departs | C-07, D-10 |
| P-7 | Devices and sweeps | not enough detail to tell | B-10 |
| P-8 | Network against simpler models | departs | Topic 3 |
| P-9 | Ic(B) decomposition identifiable | departs | D-07 |
| P-10 | Explicit Ic(T) formula | departs | B-07 |
| P-11 | Up and down sweeps | not enough detail to tell | B-05 |

## Effect on verdicts
No verdict changed.
