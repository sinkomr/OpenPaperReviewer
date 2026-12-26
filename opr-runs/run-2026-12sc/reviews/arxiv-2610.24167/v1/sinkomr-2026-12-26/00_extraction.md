# Extraction: C0178

## 1. Bibliographic header

- Title: Probing wetting and solidification dynamics of neon thin films with a high-Tc superconducting circuit
- Authors as printed: Brennan Dizdar, Yueheng Shi, David I. Schuster, Christopher S. Lang
- Server: arXiv:2610.24167v1 [quant-ph], submitted 16 October 2026 (title page dated 20 October 2026). Public, CC BY 4.0.
- Landing page https://arxiv.org/abs/2610.24167v1, opened in this run: no correction, withdrawal or replacement notice; one version; no journal reference; no ancillary files.

## 2. Abstract (verbatim)

"Integrating condensed noble gases with superconducting circuits offers new opportunities for operating hybrid quantum devices. In particular, electrons on solid neon have recently emerged as exceptionally coherent charge qubits, however the growth of the underlying neon films on patterned devices remains poorly controlled. We monitor neon films near the triple point using a multimode resonator fabricated from high-Tc YBCO, which remains superconducting at temperatures where the liquid phase exists and whose geometry sets a thickness-sensing window near 1 µm. In the liquid state we observe rich film dynamics: uniform wetting that saturates near 20 nm, drainage of thicker films, and spontaneous thickness oscillations, reflecting the extreme sensitivity of thick films in this regime. A galvanic connection to our sensing volume enables in-situ electrostatic tuning of the liquid film thickness. Statistics of freezing the neon across various liquid levels reveal variations of the solid film thickness by approximately an order of magnitude. We also observe a two-fold increase in the quality factor of the resonators at the level of 10^3 with added neon and rule out dielectric loss as the limiting factor. Our results demonstrate that hermetic packaging facilitates the investigation of both rich non-equilibrium fluid dynamics and the impact of condensed noble gas films on microwave loss in superconducting circuits, but may not be the best modality for growing solid neon films with precisely controlled thickness."

## 3. Figures and tables

- Fig. 1 (p. 2): cell, device layout, cross section. YBCO 300 nm, CeO2 40 nm, sapphire. Gap width s is marked but no value is given.
- Fig. 2a (p. 3): differential-mode frequency against time during dosing at 26 K, four spliced segments. Read at 700 dpi:
  - I (0 to 90 min): 5347.5 to 5346.0 MHz. Inset: three doses, steps of about 0.4, 0.55 and 0.5 MHz (±0.1).
  - II (from about 110 min): starts at 5317 MHz; dips to 5284 to 5287; settles at 5309 to 5311.
  - III (from about 220 min): starts at 5320; oscillates between about 5279 and 5308, period of a few minutes.
  - IV (from about 315 min): starts at 5302; lower level 5280, upper envelope 5293 falling to 5281.
- Fig. 2b (p. 3): simulated Δf/Δfmax against t. Differential points (±1.5 %): 0.02 µm 0; 0.05 µm 6; 0.1 µm 10; 0.25 µm 20; 0.5 µm 38; 1 µm 65; 2.5 µm 91; 5 µm 98.5; 10 µm 100. Common: 1 µm 61; 2.5 µm 82; 5 µm 93; 10 µm 98.
- Fig. 2c (p. 3): quadratic voltage coefficient α against liquid thickness, 0.5 to 4 µm; α from about 0 to 34 kHz/V^2. Inset: one sweep, about -0.8 MHz at ±6 V.
- Fig. 3a (p. 4): Δf through freezing: liquid about -68 to -66 MHz (24.7 to 26 K), solid about -17 MHz (23 to 24.2 K). The histograms have no frequency labels of their own.
- Fig. 3b (p. 4): solid against liquid average thickness, two cooling rates. Liquid 0.8 to 100 µm only; solid 0.001 to 100 µm; points pile at 100 µm (both axes) and at 0.001 µm. At liquid about 1 µm, solid values run from 0.001 to 1.3 µm; at about 10 µm from 0.02 to 100 µm; most lie within about 1 to 1.5 decades.
- Fig. 4 (p. 5): loaded Q against thickness. Differential: 0.46×10^3 at 0.02 µm (solid) to 0.89×10^3 near 3 µm (±0.01). Common: 0.27×10^3 to 0.37-0.39×10^3. Liquid (square) points exist only above about 0.8 µm: differential 0.81 to 0.90×10^3 without a trend (0.84 at 0.9 µm, 0.83 at 30 µm), common flat at 0.37×10^3. Black line: CeO2-only model, 0.50 to 0.53×10^3, 0.02 to 10 µm.
- Fig. 5 (p. 6): temperature dependence of f and QL, 4 to 26 K. Differential: 5345.5 MHz at 26 K, about 5354 at 23 K (slope about -2.5 MHz/K); QL about 0.68×10^3 at 23.5 to 26 K. Common: QL about 0.265 to 0.27×10^3.
- Fig. 6 (p. 6): 2D cross section and change of participation ratios relative to 20 nm neon: surface +25 to +58 %, buffer about -3 to -8 %, substrate about -3 %, vacuum down to -100 %.
- Table I (p. 6): Δfmax in MHz, simulated/measured: differential liquid 66.96/67.99, solid 83.78/80.28; common liquid 73.53/70.92, solid 92.00/82.13.
- Eq. 1 (p. 4): 1/Q = 1/Qother + Σ pi/qi.

## 4. Methods

As stated:
- One device: a YBCO-on-sapphire coplanar stripline resonator (STAR Cryoelectronics), differential λ/4 and common 3λ/4 modes, DC-connected centre pins, transmission measurement (pp. 2-3).
- Hermetic cell on the mixing chamber of a Bluefors LD250; heater at the 4 K stage (p. 2).
- Doses from a 10 cm^3 volume at 1 to 3 bar; cell at 26 K (p. 3).
- Thickness from Ansys Maxwell 2D capacitance simulation, uniform film; εr 1.194 liquid, 1.244 solid; shifts scaled to the measured maximum for each phase (pp. 3, 6).
- Freezing: cooling from 26 K at about 1 and 5 K/hr; averages over 24.75-26 K (liquid) and 23-24.2 K (solid) (p. 4).
- Participation ratios: CeO2 40 nm ε 26, surface layer 10 nm ε 10, sapphire ε 10 (p. 6).

Samples: one resonator throughout; a separate cooldown with a hybrid is mentioned (p. 2), with no data shown.

Not stated: centre-strip and gap widths; microwave drive power; how resonances are fitted; how the zero-neon frequency f0 and its temperature dependence are handled; amount of neon per dose reaching the cell and cell volume; thermometer position and temperature record; number of freezing trials and cooldowns; definition of the error bars in Figs. 2c and 3b; how the DC sweeps were timed.

## 5. Supplementary material

None supplied and none referred to; the appendices are in the paper.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Geometry sets a sensing window near 1 µm (abstract). Tier 1.
2. Uniform wetting in the liquid (abstract, III). Tier 2.
3. Wetting saturates near 20 nm (abstract, III). Tier 2.
4. Drainage of thicker films (abstract, III). Tier 2.
5. Spontaneous thickness oscillations (abstract, III). Tier 2.
6. In-situ electrostatic tuning of liquid thickness (abstract, III). Tier 2.
7. Solid thickness varies by about an order of magnitude (abstract, IV, VI). Tier 2.
8. Two-fold increase in Q with added neon (abstract, V). Tier 2.
9. Dielectric loss ruled out as the limiting factor (abstract, V, VI). Tier 2.
10. Hermetic packaging facilitates study of both phenomena (abstract). Tier 1.
11. It may not be best for growing precisely controlled solid films (abstract). Tier 1.

## 8. Open questions

- Q-1 (p. 3): Do the three regime-I doses show any saturation at 20 nm?
- Q-2 (p. 3): What happened between regime I (5346 MHz) and regime II (5317 MHz)?
- Q-3 (p. 3): Is df/dt really largest at 1 µm in Fig. 2b?
- Q-4 (p. 4): Which liquid thickness range is measured most precisely?
- Q-5 (pp. 4, 6): Are thicknesses of 10 to 100 µm and near 1 nm resolvable?
- Q-6 (p. 4): Is f0 corrected for its temperature dependence of about 2.5 MHz/K?
- Q-7 (pp. 5, 6): Why does the differential QL of Fig. 5 (0.68×10^3) differ from the thin-neon value of Fig. 4 (0.46×10^3)?
- Q-8 (p. 5): Do the liquid data show Q rising with thickness?
- Q-9 (p. 2): Where are the data showing Qtot ≈ Qint?
- Q-10 (p. 6): Why is measured solid/liquid Δfmax 1.16 to 1.18 when the permittivities give 1.25?
- Q-11 (p. 4): Were any regime-I films frozen?
- Q-12 (all): What was the microwave drive power?
