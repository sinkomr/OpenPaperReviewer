# Phase 0: Extraction

## 1. Bibliographic header

- Title: Laser-induced 90-degree magnetization switching for single-element 2D sensing
- Authors (as printed): Floris J. F. van Riel, Niels F. L. van Kempen, Bert Koopmans, Diana C. Leitao
- Server: arXiv, cond-mat.mes-hall. Identifier: arXiv:2610.36530v1 (submitted 27 Oct 2026; PDF dated 28 October 2026). Publicly available.
- Landing page https://arxiv.org/abs/2610.36530v1 (opened): one version (v1); no comment, withdrawal or correction notice seen; no ancillary files.

## 2. Abstract (verbatim)

"Magnetoresistive sensors with multiaxial sensitivity are interesting for field mapping applications where local measurement of multiple magnetic field components is needed. Existing device designs are often discretized with separate sensing elements for each vector component, or they require complex detection schemes to distinguish the different components. In this work, we showcase a single-element two-dimensional vector sensor with on-demand reprogrammable sensing axis using light and optically switchable materials. Our device is an anisotropic magnetoresistive sensor with 90° togglable sensitivity upon excitation with ultrashort laser pulses. The sensor consists of an optically switchable Co/Gd thin-film bilayer, patterned into a cross shape that stabilizes two orthogonal in-plane magnetization directions. By selectively addressing one diagonal of the cross, a single laser pulses toggle switches the magnetization direction in the center of the cross by 90°. Moreover, the field sensitivity of the device is toggled between the x- and y-axes, which we detected electrically with the planar Hall effect. Our results form a milestone towards optically reprogrammable integrated magnetic vector sensors."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) crossed-ellipse (CE) states and shield; (b) layer stack; (c) micrograph; (d) full-film AMR, I = 10 mA: Δρ/ρ⊥ = 0.66 %.
- Fig. 2 (p. 3): (a) patterned-device AMR field sweeps, I = 1 mA. Read from 300 dpi crop: at H = 0, about 0.0205 % (Hx) and 0.0165 % (Hy), ±0.001 %; at ±5 mT about 0.025 % (Hx) and 0.009 % (Hy). Hswitch = 3.2 mT. (b) angle sweeps at 100 mT: AMR amplitude 0.022 %; PHE peak ±0.017 % (Δρ/ρ⊥ = 0.034 %).
- Fig. 3 (p. 4): simulated ρxx, ρxy for four states. Caption slopes: (1−f)Δρ/√2 (ρxx), fΔρ/2 (ρxy); offset fΔρ/2.
- Eq. 1a, 1b and Table I (p. 5): ρxx = (ρ̄ ± ½fΔρ) ± h(1−f)Δρ/√2; ρxy = ±h·½fΔρ. f = 0.20 ± 0.05.
- Fig. 4 (p. 5): PHE vs µ0Hx, ±1 mT, 100 µA at 579.4 Hz. (a) M→ before pulse, (b) after; (c) M← before, (d) after. Vector data were extracted from the PDF (41 points per panel, 0.05 mT step). Least-squares slopes in 10⁻³ %/mT: (a) +0.09, (b) +0.32, (c) −0.18, (d) −0.40. Dashed reference lines: (b) 0.461, (d) −0.341.
- Fig. S1 (supp. p. 1): MuMax3, 2 nm Py, Msat = 0.8 MA/m, A = 13 pJ/m, K = 0; about 2 ns to settle.
- Fig. S2 (supp. p. 2): macrospin model, Eqs. S1–S7; example ρxx(H) for f = 0.10; HK = 2Hswitch = 6.4 mT.
- Fig. S3 (supp. p. 3), I = 1 mA: (a) R∥ ≈ 561.239 Ω, Rx ≈ 561.228 Ω, Ry ≈ 561.209 Ω, R⊥ ≈ 561.114 Ω (±0.002 Ω); quoted Rx−Ry = 0.020 Ω, R∥−R⊥ = 0.125 Ω, f = 0.16. (b, c) slopes 1.8×10⁻³ %/mT (ρxx, M→) and 4.6×10⁻⁴ %/mT (ρxy, M↑); f = 0.26 and 0.17.
- Fig. S4 (supp. p. 4): parallel-resistor model; bulk ρTa = 12.4, ρPy = 15, ρCo = 9.0, ρGd = 126 µΩ cm; Δρ/ρ⊥ = 0.022 % → 0.69 % in Py.

## 4. Methods

- Stack Ta(7)/Ni80Fe20(2)/Co(2)/Gd(2)/Ta(4) nm, sputtered on Si/SiO2; four e-beam lithography steps; Ta bottom electrode; 50 nm SiO2; Ti(10)/Au(50) contacts and shield (p. 2).
- CE: two ellipses 0.5 µm × 8 µm (p. 2). Supp. p. 4 calls the device "1.0 µm wide".
- Optics: 100 fs, 700 nm, about 2 µJ before an ND filter; 20×/0.60 objective; 12 µm FWHM spot; polarisation along the gold ellipse (pp. 2–3). Pulse fluence 10.8 ± 1.2 mJ/cm² at tips, 15.0 peak (p. 6). Quoted threshold about 10 mJ/cm² (p. 3).
- Transport: Keithley 2400 (film, device d.c.); SR830 lock-in, 100 µA a.c. (Fig. 4). Linear drift "corrected for during data processing" (p. 3).
- Samples: the abstract names one device type; methods "The devices"; results show one full film (Fig. 1d) and a patterned device (Figs. 2, 4, S3); the number of devices is not stated.
- Unstated: number of devices and repeats; drift-correction procedure; averaging or sweep time of Fig. 4; sweep order; how the dashed reference slopes and switched percentages were computed; Ta phase and resistivity; electrode widths; Gilbert damping in the simulation; data behind the 10 mJ/cm² threshold.

## 5. Supplementary material

Supplementary Sections 1–4 are part of the PDF. Nothing referred to is missing. (Main text p. 3 cites Supplementary Section 3 for Oersted-field data; that section contains nothing on Oersted fields.)

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A single pulse toggle-switches the centre magnetization by 90° (abstract) — tier 2.
2. Field sensitivity is toggled between x and y, detected by PHE (abstract) — tier 2.
3. Sensitivity toggles with each successive pulse (conclusions) — tier 2.
4. A single-element 2D vector sensor with reprogrammable axis is showcased (abstract) — tier 2.
5. Both in-plane components are measured at one place with resolution set by the 500 × 500 nm² centre (p. 6, conclusions) — tier 2.

## 8. Open questions

- Q-1: Do the dashed slopes and measured slopes reproduce 88 % and 94 %? (p. 6, Fig. 4)
- Q-2: Are the "flat" responses in Fig. 4a, 4c zero within noise? (p. 5)
- Q-3: Does the factor ½ in Eq. 1b follow from Eqs. S1–S4? (p. 5)
- Q-4: Do the zero-field resistances agree with the model offsets ρ̄ ± fΔρ/2? (Fig. 2a, S3a)
- Q-5: Is a second pulse shown? Is Hy measured after a pulse? (Fig. 4)
- Q-6: How does linear drift correction act on a linear field slope? (p. 3)
- Q-7: Is the comparison of the Py-only magnetoresistance with the full-stack value like for like? (p. 3, supp. p. 4)
- Q-8: Which magnetic thickness gives HK = 4×10⁻³ Msat? (p. 2)
- Q-9: Is there a measurement showing the shielded ellipse does not switch? (p. 6)
- Q-10: The last sentence of the first paragraph of Supp. Sec. 3 is cut off. (supp. p. 3)
