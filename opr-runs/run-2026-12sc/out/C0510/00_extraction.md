# Extraction

## 1. Bibliographic header

- **Title:** Design Method of Quasi-Lumped Element Bandpass Filters Using Superconducting Coplanar Waveguide for Millimeter-Wave Multichroic Imaging
- **Authors (as printed):** Shinsuke Uno, Kah Wuy Chin, Tai Oshima, Satoshi Ono, Takeshi Sakai, Kazuki Watanabe, Shuhei Inoue, Tatsuya Takekoshi, and Kotaro Kohno
- **Venue:** arXiv astro-ph.IM (cross-list physics.ins-det); listing says accepted for IEEE Transactions on Applied Superconductivity. Crossref record for doi:10.1109/TASC.2026.3707976 gives vol. 36, 1501106 (2026).
- **Identifier / version reviewed:** arXiv:2606.29790v2 (7 Jul 2026); v1 29 Jun 2026. Publicly available.
- **Notices:** none found. arXiv abstract page (https://arxiv.org/abs/2606.29790v2) shows no withdrawal or comment of correction; the Crossref record shows no update-to / updated-by relation. The publisher's page itself was not opened; the published text was not compared with v2.

## 2. Abstract (verbatim; the arXiv listing matches)

"An on-chip band-defining filter coupled with a superconducting photon detector is a promising technology for developing multi-band imaging cameras at millimeter and submillimeter wavelengths. In this paper, we present the design of on-chip bandpass filters based on coplanar waveguide geometry, which can be easily integrated into large-format multi-band detector arrays. A lumped element filter design is suitable not only for achieving a compact footprint but also for suppressing harmonics to reduce band-to-band crosstalk in a multiplexer. However, the coplanar waveguide geometry and the photolithography process rule limit the maximum available inductance and capacitance of lumped elements, which does not sufficiently meet the requirements of filter circuits. To overcome this limitation, we have established a design method for quasi-lumped element filters, in which the maximum element size is relaxed to a quarter wavelength, exceeding the ideal lumped element size. We achieved design solutions for 150, 220, and 270 GHz 8th-order Chebyshev bandpass filters and a triplexer. We also report on the measurement results of a scaled model of the bandpass filter, demonstrating the validity of our proposed filter design."

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** equivalent circuit: π networks Ca, Cb, Cc alternating with series Lr; impedance inverters at input and output.
- **Table I (p. 2):** ideal lumped values, 8th order, 0.2 dB ripple, RA = RB = 90 Ω. f0/BW = 150/45, 220/40, 270/40 GHz; Lr = 50.3, 46.7, 46.7 pH; max Ca12 = 62.6, 27.9, 18.8 fF; Cb01 = Cb12 = 44.1 fF (150 GHz).
- **Eqs. (1), (2) (p. 2):** Lse = Z0 √εeff l / c; Csh = √εeff l / (Z0 c).
- **Fig. 2 (p. 3):** Sonnet layout of the 150 GHz filter (reproduced from thesis [11]).
- **Fig. 3 (p. 3):** π-models of short line and series capacitor.
- **Table II (p. 3):** CPW lines (w+2s, w, s, Z0, εeff, L/l, C/l): (52, 2, 25; 137.0 Ω, 9.9, 1.44, 0.077), (52, 48, 2; 28.6, 8.3, 0.28, 0.336), (28, 2, 13; 123.4, 10.5, 1.33, 0.088), (28, 24, 2; 34.8, 8.8, 0.34, 0.284); units µm, pH/µm, fF/µm.
- **Table III (p. 3):** maxima at 35 µm: Lse 50.3/46.7 pH, Csh 11.8/10.0 fF, Cse ~21/~9 fF.
- **Fig. 4 (p. 4):** substitution of CPW structures into the circuit.
- **Fig. 5 (p. 4):** simulated (Sonnet, no radiation loss) S11, S21 of three filters, 100–350 GHz. Read from a 500 dpi crop: −3 dB edges ≈ 128.5/172.5, 201/240, 252/290 GHz (±1 GHz); highest in-band S11 ≈ −9 to −10 dB (±0.5 dB), other S11 maxima −11 to −22 dB; S21 of the 150 GHz filter rises from below −100 dB at ≈ 349 GHz to ≈ −67 dB at 350 GHz.
- **Table IV (p. 5):** element lengths (µm); lr = 64.7, 48.8, 40.5; totals 1168.8, 993.4, 807.7.
- **Fig. 6 (p. 5):** (a) manifold layout; (b) simulated triplexer S11, S21 (270), S31 (220), S41 (150) with individual-filter transmittance shaded. S31/S21 cross near 246 GHz at ≈ −32 dB (±2 dB); S41 has a narrow feature to ≈ −53 dB at ≈ 114 GHz and rises to ≈ −73 dB at 350 GHz. Caption: Z0 = 89.64 Ω, εeff = 10.46, l1–l4 = 150, 120, 130, 130 µm.
- **Table V (p. 5):** triplexer sizes: [7] microstrip distributed 95/150/220, order 3, 0.7×0.7 λg²; [9] microstrip lumped, order 3, 1.1×0.3 λg²; this work order 8, 3.9×1.8 λg². [7], [9] sizes are "visual estimates from the figures".
- **Fig. 7 (p. 6):** (a) cross-section of scaled chip (β-Ta 50 nm, Nb 200 nm, 1 mm Si, backside Nb); (b) photo; (c) micrograph.
- **Fig. 8 (p. 6):** measured relative transmittance and HFSS simulation, 0–20 GHz. From a 500 dpi crop: passband ≈ 6.5–8.4 GHz; measured in-band values between ≈ +2 and −4.5 dB (±0.5 dB), simulation within ≈ 1 dB of 0; lower stopband measured ≈ −45 dB at 3–5 GHz against ≈ −60 to −70 simulated; above 9 GHz measured ≈ −15 to −50 dB against ≈ −40 to −70 simulated.
- **Text, p. 6:** reference CPW "transmission loss of less than 2% below 10 GHz" (simulated).

## 4. Methods

**Samples.** Methods: "The original filter was designed as an 8th-order Chebyshev BPF fabricated with a Nb film, optimized for f0 = 150 GHz and BW = 40 GHz, and matched to 50 Ω ports. The filter was then scaled by a factor of 20 to create a 7.5 GHz BPF" (p. 4), plus a CPW reference line (w = 20 µm, s = 10 µm). Abstract: "a scaled model of the bandpass filter". Conclusion: "8th-order Chebyshev BPF … experimentally demonstrated using a scaled model at 7.5 GHz". Figs. 7, 8 show one BPF chip. The simulated design set (Table IV) is three filters at Ls = 1 pH/□ (NbTiN), 90 Ω, BW 45/40/40 GHz.

**Procedure (design).** Network synthesis + Nomura–Kobayashi transformation; CPW elements; Sonnet 18.56 element S-matrices, fitted and interpolated, cascaded; exhaustive parameter search; final full-filter Sonnet run. Zero-thickness sheet Ls = 1 pH/□; Si 200 µm, εr = 11.45, lossless; PEC backside; radiation loss omitted; 2 µm minimum feature.

**Procedure (experiment).** Si > 10 kΩ·cm, 1 mm; liftoff β-Ta 50 nm (36 Ω/□ at 4 K) and Nb 200 nm; backside Nb 200 nm; CF4/O2 ICP clean (over-etch up to ~460 nm); diced 40×20 mm; wire-bonded; measured at 4 K with Agilent E8362C VNA calibrated outside the cryostat; BPF transmittance divided by that of the reference line, on a different but nominally identical cable path. Simulation: Ansys HFSS 2022 R1.

**Left unstated.** Dimensions of the scaled-model filter and of its 150 GHz original; HFSS model assumptions; number of chips and cool-downs; VNA power and IF bandwidth; repeatability or uncertainty of the normalization; measured S11; insertion loss; numerical passband edges, ripple and stopband level; how sheet inductance of Nb was modelled; definition of "crosstalk"; optimization cost function, search ranges and run time; comparison of cascaded-matrix and full-EM results.

## 5. Supplementary material

None supplied, none referred to; no arXiv ancillary files listed. Thesis [11] is cited for theoretical details.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | CPW and process rule cannot meet lumped-element requirements | Abstract; Sec. II-C | 1 |
| H2 | A quasi-lumped design method (elements up to λ/4) is established | Abstract; Sec. II-D; Conclusion | 2 |
| H3 | Design solutions for 150/220/270 GHz 8th-order BPFs | Abstract; Sec. III-A | 2 |
| H4 | Triplexer design with < −30 dB crosstalk is feasible | Abstract; Sec. III-B; Conclusion | 2 |
| H5 | Scaled-model measurement demonstrates validity of the design | Abstract; Sec. IV; Conclusion | 2 |
| H6 | CPW filters can be easily integrated into large arrays / simplify fabrication | Abstract; Sec. I; Conclusion | 2 |

## 8. Open questions

- Q-1 (p. 4): Which dimensions did the measured filter have, and how does it relate to the Table IV designs (Nb, 50 Ω, BW 40 GHz against NbTiN, 90 Ω, 45 GHz)?
- Q-2 (p. 6): Does a Nb scaled model test a design whose inductance includes a kinetic part (Ls = 1 pH/□)?
- Q-3 (p. 6): What is the uncertainty of the relative transmittance, given values above 0 dB?
- Q-4 (p. 6): Why is measured out-of-band transmission up to nearly 50 dB above simulation, and does it matter for a detector filter?
- Q-5 (p. 4): What insertion loss or optical efficiency follows with conductor, dielectric and radiation loss included?
- Q-6 (p. 3, 4): How accurate is cascading of element S-matrices against full-filter EM simulation?
- Q-7 (p. 5): Are crossovers or air bridges needed to suppress the CPW slot-line mode at the manifold junctions, and was the triplexer simulated as a whole in EM?
- Q-8 (p. 2): Does the Table I circuit reproduce the stated 0.2 dB Chebyshev response?
- Q-9 (p. 4): What sets the 350 GHz rise of the 150 GHz response, just at the edge of the simulated range?
- Q-10 (p. 4): Is in-band return loss of 9 dB (stated) adequate and "nearly equal-ripple"?
- Q-11 (p. 6): The "20× ideal scaled design" comparison is said to be confirmed by simulations; why is it not shown?

No text addressed to a reviewer or AI system was found.
