# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Spin–position locking in a reciprocal non-Hermitian system
- **Authors (as printed):** Shashwat Chakraborty, Samuel Panjwani, Yoonseok Hwang, Gaurav Bahl, Taylor L. Hughes
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier / version:** arXiv:2612.06422v1, 3 Dec 2026. 24 pages: main text p. 1–11, supplement (SM) from p. 12.
- **Public:** yes
- **Notices:** none found on the arXiv abstract page (v1 only; no journal reference, no withdrawal).
- **Scope check (batch):** the paper reports new measurements (two-point impedances and driven voltage maps of a 32-node circuit board), so it is in scope.

## 2. Abstract (verbatim)

"Internal degrees of freedom such as spin, valley, and orbital provide distinct channels for encoding and manipulating information in solid-state systems. In Hermitian settings, this control is usually achieved by carefully designing bands or applying external fields. Here, we show that a reciprocal non-Hermitian system can map distinct internal sectors onto spatially resolved outputs. We experimentally realize this effect in a topolectrical circuit that implements a commuting-spin Rashba (CSR) model. The mechanism originates from the mixed charge–spin anomaly of the Hermitian CSR model. A local charge-like drive excites the commuting spin sectors, which the non-Hermitian skin effect routes to distinct corners. We term this one-to-one correspondence between the spin sector and its localization corner spin–position locking. In our topolectrical circuit, the resulting spatially separated, spin-resolved corner responses provide an experimental manifestation of the mixed anomaly through real-space demultiplexing. Additionally, we extend the CSR model to an arbitrary number of mutually commuting internal degrees of freedom with independently prescribed routing directions, establishing a design principle for reciprocal non-Hermitian demultiplexers and demonstrating its application to pattern recognition using a passive circuit."

The listing's abstract is the same text.

## 3. Figures, tables, equations

- **Fig. 1 (p. 3):** model schematic: Im E over the Brillouin zone, sector velocities, four corners.
- **Fig. 2 (p. 5):** reduction from 4 to 2 nodes per cell, coupling pattern, board photograph, grounding schematic.
- **Fig. 3 (p. 6):** (a) impedance measurement; (b) measured |Z_ij|, colour scale 0 to about 750 Ω; (c) 32 eigenmodes reconstructed "from the symmetrized complex impedances and the nominal boundary shunt admittances". Caption: 19 of 32 peak in the upper-left or lower-right corner cell. y = 1 is the bottom row.
- **Fig. 4 (p. 7):** measured amplitude (normalized, 0–1) and phase, 4×4 cells with A and B side by side, row labels 1 (top) to 4 (bottom). (a) (+,+) and (−,−) injected at cell (column 2, row 2 from top); (b) at cell (column 3, row 3); (c) node A only, both cells. Values read from the embedded panel images by inverting the colour map (uncertainty about ±0.02): driven cell 1.00; other responding nodes 0.16–0.52; top-left corner cell for (+,+) 0.46–0.51 in (a), 0.33–0.37 in (b); bottom-right corner cell for (−,−) 0.35–0.36 in (a), 0.49 in (b); non-responding nodes ≤ 0.04.
- **Fig. 5 (p. 9):** simulations: (a,b) 12-output "clock" router, R = 14, time evolution to t_f ≃ 19.2; (c,d) pattern recognition, 16×16 cells, 7×7 pixels per cell, steady state.
- **Eqs.:** (1)–(5) Hermitian CSR model; (6) non-Hermitian model H = H_lat + iγ m(k); (7) dispersion at M; (8) dipole moments; (9)–(10) generalized model; (11)–(12) pattern recognition.
- **Fig. S1 (p. 13–14):** bond wiring. **Fig. S2 (p. 14):** measured and calculated |Z|. **Fig. S3 (p. 16):** time-evolution simulations on 4×4. **Fig. S4–S5 (p. 21):** clock router. **Fig. S6 (p. 23):** pattern recognition with H+V, H+D+, V+D+.

## 4. Methods

- **Sample:** one custom PCB, 4×4 unit cells, 2 nodes each (32 nodes); through-hole R = 1470 Ω (±1%), C = 22 nF (±1%), L = 47 mH (±5%); boundary ground connections on breadboards wired to the board. Main text (Sec. III) and Methods give the same lattice; no sample list beyond this one board. All of Figs. 3 and 4 show this board.
- **Drive frequency:** 4.94 kHz in all experiments.
- **Impedance:** Methods (p. 10): "A sinusoidal voltage source was applied in series with a 1470 Ω reference resistor and the circuit under test", current from the drop across the resistor. SM S3 (p. 16) instead describes "applying equal and opposite AC voltage inputs" from two sources and measuring the current between the two nodes.
- **Driven response:** two synchronized voltage outputs (NI cDAQ-9174 with NI-9264), phase difference ±π/2; readout with Keysight U2331A; MATLAB.
- **Model point:** γ = 1; SM S1 states the Laplacian "sits at an exceptional point of the model".
- **Unstated:** number of boards and repeats; inductor series resistance; sampling rate, demodulation method and channel-skew correction; source amplitude; normalization of Fig. 4; how Z was "symmetrized"; how J was reconstructed from Z; any uncertainty.

## 5. Supplementary material

Supplied in the same PDF (S1–S5). Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims (registry ids)

F-01 reciprocal system maps internal sectors to spatially resolved outputs (tier 2); C-01 sector-dependent direction measured (tier 2); C-04 non-Hermitian skin effect routes sectors to distinct corners (tier 2); A-05 sector-to-corner correspondence in the model (tier 2); D-01 experimental manifestation of the mixed anomaly (tier 2); D-03 demultiplexer (tier 2); E-05 generalization and design principle (tier 2); E-06 pattern recognition with a passive circuit (tier 2); F-02 route without non-reciprocal couplings (tier 2).

## 8. Open questions

- Q-1 (p. 7): is the measured signal largest at the corner, or at the driven cell?
- Q-2 (p. 6): how many independent eigenvectors does the designed Laplacian have at γ = 1, and what sets the other reconstructed modes?
- Q-3 (p. 6): how much of the reconstructed modes comes from the nominal shunt values put in by hand?
- Q-4 (p. 10 vs p. 16): which of the two impedance-measurement descriptions was used?
- Q-5 (p. 6–8): are agreement with theory and sector separation quantified anywhere?
- Q-6 (p. 7 vs p. 6, 16): row numbering in Fig. 4 runs opposite to Fig. 3(c) and the SM convention?
- Q-7 (p. 7–9): does the passive router circuit's steady state reproduce the time-evolution result of Fig. 5(b)?
- Q-8 (p. 9, 22–23): is pattern recognition simulated only, and does the SM circuit implement the full P⊥ of Eq. (12)?
- Q-9 (p. 1–2): how does the route differ from the known Z2 (reciprocal) skin effect?
- Q-10 (p. 2): the sentence on the anomalous bulk current appears twice in succession.

No text addressed to a reviewer or AI system was found.
