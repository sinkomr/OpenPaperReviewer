# Phase 0: Extraction

## 1. Bibliographic header

- Title: Effects of residual exchange coupling on simultaneously driven spin qubits
- Authors as printed: Heun Mo Yoo, Tanner M. Janda, Victor Yu, Michael J. Gullans, Adam R. Mills, Jason R. Petta
- Server: arXiv, cond-mat.mes-hall (cross-list quant-ph). Identifier: arXiv:2609.15751, version v1 (14 Sep 2026). Public.
- Listing page https://arxiv.org/abs/2609.15751v1: no correction, concern or withdrawal notice; no journal reference; no ancillary files.
- PDF: 6 pages (4 of text and figures, then references).

## 2. Abstract (verbatim)

"Exchange coupling and microwave drives are widely used control mechanisms for spin qubits. However, the influence of exchange coupling on microwave-driven spin dynamics is not fully understood. We report simultaneous drive measurements of two spin qubits as a function of exchange coupling and drive power. When the Rabi frequency exceeds exchange, we observe a beating pattern in the Rabi oscillations. In the opposite limit, two exchange-split patterns emerge in the Rabi chevrons. We find that these exchange-induced effects are suppressed when the difference in the Rabi frequencies exceeds the exchange coupling. A theoretical model is developed that reproduces the main features in our data."

The listing abstract has the same wording.

## 3. Figures, tables, equations

- Fig. 1 (p. 2). (a) device SEM of a similar device and drive schematic; (b) Q2 spin-up probability P2 against pulse length τ, 0 to 40 µs, Q2 driven alone and both driven, Ω = 1.1 MHz. Arrow labelled h/J at τ ≈ 5.9 ± 0.2 µs (read from the panel); J/h ≈ 160 kHz in text, so h/J = 6.25 µs.
- Fig. 2 (p. 2). (a) Q2 Rabi traces for J/h = 187, 222, 274, 304, 325, 425 kHz with fits of Eq. (1); arrows at τ ≈ 5.85, 5.0, 4.2, 3.85, 3.4, 2.9 µs (±0.1). (b) 1/τnode against J/h, 12 points, dashed line 1/τnode = J/h. Read ±0.005 MHz: (J, 1/τnode) in MHz = (0.187, 0.170), (0.205, 0.183), (0.222, 0.197), (0.245, 0.226), (0.274, 0.247), (0.290, 0.260), (0.304, 0.272), (0.325, 0.294), (0.425, 0.365), (0.465, 0.401), (0.607, 0.474), (0.790, 0.542). No error bars.
- Eq. (1) (p. 2): P2 = A cos(2πΩτ+φ) cos(πτ/2τnode) exp(−τ/T) + C.
- Fig. 3 (p. 3). Q2 chevrons (drive frequency against τ, 0 to 9 µs): (a) Q2 only, J/h = 160 kHz; (b) both driven, 160 kHz, "Node" arrow at 6 µs; (c) both driven, J/h = 1.2 MHz, Ω = 0.74 MHz (text), arrow labelled J/h. In (c) the two sets of fringes are centred near 11.6201 and 11.6216 GHz (±0.0002, read from the panel).
- Eq. (2) (p. 3): rotating-frame Hamiltonian in {Φ+, Ψ+, Φ−, Ψ−}, drives at the uncoupled resonances; Φ+↔Ψ+ coupled by Ω+, Φ−↔Ψ− by Ω−; Ψ states shifted by −J.
- Fig. 4 (p. 4). (a) measured Q2 traces against Ω− = ΩQ2 − ΩQ1 (±0.3 MHz; ΩQ2 = 1.1 MHz), J/h = 160 kHz; (b) simulation of the same; (c) level diagram; (d) schematic regime map in hΩ+/J and |hΩ−/J|.

## 4. Methods (as stated)

- Sample: one Intel triple quantum dot (TQD), Si quantum well; two qubits Q1, Q2 under P1, P2 (p. 1). "Fig. 1(a) ... of a similar device". The abstract says "two spin qubits"; all data shown are for Q2's spin-up probability.
- B = 337 mT in plane; fQ1 = 11.564 GHz, fQ2 = 11.622 GHz (p. 1).
- Initialization and readout: energy-dependent tunnelling with the left reservoir and spin shuttling [22] (p. 1).
- EDSR through the central (caption: middle) screening gate; raised-cosine shaped microwave pulse of duration τ (p. 2 caption).
- J tuned by a barrier gate (B1) pulse with plunger compensation to stay at the symmetric point; drive frequencies adjusted "to drive both qubits on resonance" for each exchange amplitude (p. 2).
- J/h from decoupled CZ oscillations [13, 24] (pp. 1, 2).
- Analysis: fit of Eq. (1) (p. 2). Fig. 1b: damped sinusoid fit, ΩQ2 = 1.1 MHz.

Left unstated: number of shots and averaging; readout visibility; microwave pulse edge duration and whether τ includes the edges; exchange-pulse timing relative to the microwave pulse; actual drive frequencies used; how Ω of Q1 was calibrated under simultaneous drive; J calibration data and uncertainty; any uncertainty on τnode, Ω or J; fit ranges and fitted parameters; temperature; simulation details (decay, initial state, detunings).

## 5. Supplementary material

Supplied: none. Referred to: "Supplemental Material for simulated Rabi chevrons in the strong coupling regime" [30]. It is not in the listing's ancillary files, and the source package on arXiv holds only the main text, bibliography and four figures. No published version is listed.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Beating pattern when Rabi frequency exceeds J | abstract, Figs. 1b, 2a | 2 |
| 2 | Beat frequency proportional to J | intro, Fig. 2b | 2 |
| 3 | Two exchange-split chevron patterns when J exceeds Ω | abstract, Fig. 3c | 2 |
| 4 | Effects suppressed when Rabi-frequency difference exceeds J | abstract, Fig. 4 | 2 |
| 5 | Model reproduces the main features | abstract | 2 |
| 6 | Residual J must be below Ω+; fast gates make entangling effects negligible | conclusions | 2 |
| 7 | Unequal Rabi frequencies suppress exchange-induced dynamics that degrade parallel gates | conclusions | 2 |

## 8. Open questions

- Q-1 (p. 2): Does Eq. (2), at the labelled J, predict the node positions of Fig. 2, including the departure from 1/τnode = J/h?
- Q-2 (p. 2): The text places the departure at J/h ≳ Ω. Do any points in Fig. 2b reach J/h ≥ 1.1 MHz?
- Q-3 (p. 2): Does Eq. (1) follow the data near the node (187 kHz trace)?
- Q-4 (p. 2): Is heating shown to cause the faster decay, and does an unchanged Rabi frequency exclude a frequency shift?
- Q-5 (p. 3): J/h = 1.2 MHz and Ω = 0.74 MHz give J/hΩ = 1.6. Is this "≫"?
- Q-6 (p. 3): Do 11.620 and 11.621 GHz differ by J/h = 1.2 MHz?
- Q-7 (p. 4): Is Q1 measured anywhere?
- Q-8 (p. 4): Does the Rabi-difference mitigation reduce the error of finite π and π/2 gates?
- Q-9: Where is the strong-coupling simulation [30]?
- Q-10: No text addressed to a reviewer or AI system was found.
