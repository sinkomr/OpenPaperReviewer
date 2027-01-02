# Phase 0: Extraction

## 1. Bibliographic header

- Title: Ultrahigh-Q resonances from stabilized exceptional points
- Authors (as printed): Haydar Sahin, Fatih Ozaydin, Zhuo Bin Siu, Shuhan Yang, Md. Saddam Hossain Razo, S. M. Rafi-Ul-Islam, Ramy El-Ganainy, Hyunsoo Yang, Jian Feng Kong, Ronny Thomale, Şahin K. Özdemir, Mansoor B. A. Jalil, Ching Hua Lee
- Server: arXiv:2611.38155v1 [cond-mat.mes-hall], submitted 27 Nov 2026; 66 pages, Supplementary Information included in the PDF. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2611.38155v1) shows no withdrawal, correction or retraction notice, and only version 1.

## 2. Abstract (verbatim)

"Resonances with high quality factors (Q) underpin precision clocks, lasers, filters and sensors [1, 2]. Because loss, disorder and noise broaden resonances, ultrahigh-Q resonances have mainly been pursued through tightly controlled ultrapure materials, cryogenic cooling or extreme shielding [3–6]. Here, we instead uncover a universal mechanism that increases Q by orders of magnitude despite unavoidable noise and disorder. This is accomplished through a unique symbiosis between exceptional points (EPs) [7–9] and band topology, by coupling two topological lattices, one with gain and one with loss, in a parity–time (PT)-symmetric arrangement. Through its characteristic EP structure, the topological band gap suppresses linewidth broadening induced by dynamical gain fluctuations, diverting their effects into resonance-frequency shifts and thereby enabling an unprecedented degree of linewidth stability. Exploiting this protection, a room-temperature circuit of standard discrete components reaches Q = 3.2 × 10^5, the highest Q reported, to our knowledge, for a macroscale discrete-element network, compared with Q = 88 for a passive resonator built from the same type of components. This makes ultrahigh-Q resonances a matter of network band structure design rather than material perfection or environmental control, with topology protecting the sharpness of a resonance rather than a boundary state. The mechanism applies to electrical, acoustic, mechanical and photonic networks alike and offers a route towards integrated ultrahigh-Q resonators operating at GHz and higher frequencies."

The listing abstract is the same apart from the reference marks and math markup.

## 3. Figures, tables and equations

- Fig. 1 (p.2): sketch of four resonator types and their Q orders (1e2, 1e3, 1e4, 1e5).
- Fig. 2 (p.5): clean-limit spectra; EPo1,2 at κ ≈ 4.48 nF, EPc at 4.727 nF; Fig. 2h Q plateau about 6e4 with 269/270 Ω imbalance, the same for the dimer (p.7).
- Fig. 3 (p.9): η vs κ and vs 1/R; |η| = 0.24 at EPc, 1/2 dimer, 1 single node; gapless about 1.1.
- Fig. 4 (p.11): simulated disorder; |Z| medians 10^3.3, 10^4.1, 10^4.6 Ω and top 1% 10^4.6, 10^5.5, 10^6.2 Ω for single node, dimer, lattice (p.10).
- Fig. 5 (p.12): c, measured |Z(f)|: single node Q = 0.78e3, dimer 1.82e4 (200.5 kHz), lattice 3.2e5 near 198545 Hz, peak about 3.8e7 Ω. Points in the lattice panel are 0.5 Hz apart (read from a 900 dpi crop); one point lies above peak/√2. d, e: κ and V_Amp sweeps, Qmax = 1.24e5 at (4.18 nF, 88 mV); 5001 points over 197–200 kHz, step 0.6 Hz (p.21).
- Extended Data Fig. 1 (p.16): voltage spectra; Allan deviations; fractional Allan deviation of log(V17/V16) about 0.06 at κc and 0.15–0.3 elsewhere near τ = 1 s (read ± 0.02).
- Extended Data Fig. 2 (p.17): measured pseudo-spectra (a.u.); loss bulk modes at Re λ ≈ +0.003, gain bulk modes at about −0.007 to −0.02 (read ± 0.002).
- Extended Data Figs. 3–5 (pp.18–20): amplitude shift, board, measurement configurations.
- Figs. S1–S4 (pp.29–35): single node Q = 88 and 782; dimer Q = 1.82e4, 750 Hz "spectral cloud"; outer-EP spectra; reconstructed impedance.
- Fig. S5 (p.36): waveforms. Fig. S6 (p.38): measured fluctuation power: (a) 1 V at N16: N17 ≈ 1.13 V², N16 ≈ 0.21; (b) 0.2 V at N17: N32 ≈ 0.068, N17 ≈ 0.018 (read ± 0.002).
- Figs. S7–S18, Table S1 (pp.39–66): setup, tuning, simulations, topology, analytics.
- Eqs. (3), (4): Q ≃ ω0cΣ/|Re λ|, Q ≥ 2ω0cΣ/ΔW. Eq. (5): ΔW = |η|ΔWg. Eqs. (7), (9), (10), (12), (13), (20).

## 4. Methods

Samples: three built circuits (1-node LC, 2-node PT dimer, 2 × 16-node SSH PT lattice). The abstract names the lattice and a passive resonator; the results and conclusion name the three circuits, plus a gapless PT lattice that exists only in simulation. One board of each.

- Components (p.19): c1 = 1.005 nF, c2 = 2.212 nF, cg = 333 nF, L = 1.915 µH; preselected to about 2%; node resonances trimmed with ferrites and magnets to 0.05% around 198.35 kHz.
- Gain: AD8057 negative-impedance converters with 180 Ω; loss: 270 Ω; parasitic series resistance about 12 mΩ per node, equivalent to about 2 mS (p.19).
- Coupling: 4.0–5.1 nF from 11 varactors plus fixed capacitors; −κ compensation by LM6171 converters (p.20). Dimer uses 6 varactors, 2.9–3.5 nF (p.30).
- Two-point impedance (pp.21): single-ended generator, 1 MΩ shunt from the extraction node to ground, cable shields not grounded; Z ≈ Rshunt Va/Vb. ADP5250 for Fig. 5c, ADP3450 for Fig. 5d,e. Q from Lorentzian fits (5c) or the sharpest peak (5d,e).
- Allan deviation: 5 min at 500 Hz (p.15).
- Spectra: 32 × 32 voltage-transfer matrix, grounded, 21 frequencies (p.16).

Not stated: the κ, V_Amp and step of the Fig. 5c lattice sweep; sweep duration; number of repeats of any spectrum; uncertainty of any Q; fit model and fit window; drive frequency of the Allan records; gain-converter effective conductance as measured.

## 5. Supplementary material

Supplied (in the PDF, Sections S1–S11). No item referred to is missing.

## 6. Data and code availability

"All simulation and experimental data supporting this study will be made available in a Zenodo repository upon publication." Code is not mentioned.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Universal mechanism raises Q by orders of magnitude despite noise and disorder | Abstract | 3 |
| Band gap suppresses gain-fluctuation broadening, diverting it into frequency shifts | Abstract | 2 |
| Unprecedented linewidth stability | Abstract | 3 |
| Circuit reaches Q = 3.2e5 | Abstract, Fig. 5c | 3 |
| Passive resonator Q = 88 | Abstract, S1 | 1 |
| Highest Q for a macroscale discrete-element network | Abstract | 3 |
| Band gap is the origin of the effect | Discussion | 3 |
| Design rather than material or environment sets Q | Abstract | 3 |
| Applies to acoustic, mechanical, photonic networks; route to GHz | Abstract | 2 |

## 8. Open questions

- Q-1: Is a 0.6 Hz linewidth resolved by points 0.5 Hz apart, and what is its uncertainty? (p.12)
- Q-2: At what κ and V_Amp was Fig. 5c taken, and why does it differ from Qmax = 1.24e5 of Fig. 5d,e? (pp.12, 21)
- Q-3: Do η = 0.24 against 0.5 and the measured Q ratio of 18 agree? (pp.8–12)
- Q-4: Was linewidth or peak frequency ever measured against time? (pp.13, 15)
- Q-5: Do 270 Ω, 180 Ω and a 2 mS parasitic give a balanced, slightly gain-favoured circuit? (p.19)
- Q-6: Does the measured fluctuation profile (Fig. S6b) support the α = 10 profile of the simulations? (pp.38, 43)
- Q-7: Are the two sweeps of Fig. 5d,e separate acquisitions at their shared point? (p.13)
- Q-8: Does the 1 MΩ shunt define the current, given about 82 pF per probed node? (pp.21, 41)
- Q-9: Is κc = 4.18 nF, below all clean-limit EPs, on the EPc branch? (p.13)
- Q-10: Do refs. 99–101 show that active elements are the main source of time-dependent disorder? (p.4)

No text addressed to a reviewer or an AI system was found.
