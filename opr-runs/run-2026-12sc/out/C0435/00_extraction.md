# Extraction

## 1. Bibliographic header
- Title: Domain wall motion in a polycrystalline vortex lattice
- Authors as printed: Malcolm Durkin, Emily Waite, Taylor L. Hughes, Nadya Mason
- Server: arXiv:2607.18592v1 [cond-mat.supr-con], 20 Jul 2026; public. Comments field: "17 pages (9 main text, 8 supplemental), 12 figures (4 main text, 8 supplemental). Replacement of arXiv:1708.03082".
- Notices: none found on the arXiv abstract page (checked 2026-12-26). No ancillary files. No journal reference.
- Scope check: experimental (new transport measurements), so the review proceeds.

## 2. Abstract (verbatim; the listing matches the paper)
"Disorder fundamentally reshapes how crystalline systems respond to external forces, yet it remains unclear whether disorder drives interacting lattices toward glassy states or instead fragments them into domains separated by mobile interfaces. Here, we investigate vortex motion in superconducting island arrays, where disorder is introduced in a controlled manner by tuning the magnetic field away from commensurate vortex fillings. By driving vortices with an applied current, we observe a two-step depinning transition at incommensurate fillings. Comparison with molecular vortex model simulations shows that this intermediate regime is consistent with domain wall motion in a polycrystalline vortex lattice. While two-step depinning has been explored theoretically in driven periodic systems, direct experimental evidence linking this behavior to interface-dominated vortex motion has been lacking. Our results demonstrate that disordered, interacting vortex systems with strong periodic pinning can favor interface physics over homogeneous glassy dynamics."

## 3. Figures, tables, equations
- Fig. 1(a), p.3: R(T)/R(10 K); inset of 4-point geometry. Zero resistance below ≈0.7 ± 0.05 K, steps near 1.1 and 1.55 K, onset ≈8 K.
- Fig. 1(b), p.3: (dV/dI)/Rn vs f ≤ 0.2 at 1 µA steps, 0–9 µA; fit Rff/Rn = 2.9 f.
- Fig. 1(c), p.3: same vs f ≤ 0.52 at 0.5 µA steps. Low-current dips: near 0.262 ± 0.005, 0.175 ± 0.005, 0.50 ± 0.003; f = 1/12 dip weak.
- Fig. 1(d), p.3: (dV/dI)/Rff vs I, f = 0.20 (black) and 0.25 (red). f = 0.20: ≈0.03 at I = 0, first rise centred ≈0.5 µA, plateau ≈0.43–0.44 from ≈1.5 to 2.8 µA, gradual further rise to ≈0.87 ± 0.01 at 8 µA without saturating. f = 0.25: onset ≈1.3 µA, rise to ≈0.94 at 8 µA.
- Fig. 2, p.5: d²V/dI²(f, I), 0–10 Ω/µA. Arrows labelled 1/12, 1/6, 1/4, 1/3, 1/2 sit at f ≈ 0.088, 0.175, 0.265, 0.347, 0.507 (±0.005). Dashed lines f ≈ 0.21 (circle I ≈ 0.6, X ≈ 3.85 µA) and f ≈ 0.315 (circle ≈ 0.92, X ≈ 6.15 µA). Yellow box: f ≲ 0.215, I ≲ 2.7 µA.
- Colour-scale readout of Fig. 2 (median of 3×3 pixels, inverted through the colour bar; ±1 Ω/µA): at f = 0.20, 9.8 at 0.6 µA, minimum ≈0.3–0.4 at 2.1–2.4 µA, broad 2.4–2.7 at 3.3–4.5 µA, 1.5–2.0 at 5–8 µA. At f = 0.15, monotonic fall above 0.9 µA to ≈1.4 at 3.85 µA.
- Eq. (1), p.5: Langevin equation with periodic potential, noise and pair repulsion.
- Fig. 3, p.6: 1D simulation, f = 0.50, 0.52, 0.54: I–V and dV/dI in units of I_d0. Two steps for 0.52 and 0.54; sharp peak at f = 0.50.
- Fig. 4(a), p.7: 2D simulated d²V/dI², f ≤ 0.21. Arrows f = 1/8, 1/6. At f ≈ 0.205 markers I/I_d0 ≈ 0.33, 0.60, 0.83. Colour bar has no numbers.
- Fig. 4(b), p.7: one snapshot pair, f = 0.2, I = 0.6 I_d0; 190 vortices counted by colour segmentation of the embedded image.
- Fig. S1: repulsion forms. Fig. S2: 1D dV/dI(f, I), B/A = 2 and 6. Fig. S3: 1D vortex positions, f = 0.54, 0.9. Fig. S4: 1D with history-dependent dissipation. Fig. S5: 2D potential. Fig. S6: 2D flux-flow snapshot, I = 2.2, f = 0.20.
- Fig. S7, p.16: zero-field-cooled vs field-cooled dV/dI(I), 550 nm device, f = 0.22–0.27, 0–20 µA.
- Fig. S8, p.17: field-sweep-direction dependence, same device. S8(c): f = 0.25, from above minus from below, down to ≈ −0.3 near 14–18 µA.

## 4. Methods
- Devices (p.2): Si with 500–1000 nm SiO2; 1 nm Ti / 10 nm Au; 70 nm Nb islands, 260 nm diameter, triangular, 490 nm edge-to-edge (750 nm lattice parameter).
- Measurement (pp.3–4): four-point, dilution refrigerator at 17 mK, DC current sweep; dV/dI "obtained by taking the derivative of an I-V measurement"; maximum field 8.5 mT "which corresponds to a filling factor of f = 0.525"; current ≤ 9 µA.
- Samples by section: abstract, "superconducting island arrays"; results, one 750 nm array; supplement S5, "a similar sample" with 550 nm lattice constant (S7, S8; 30 mK); conclusion, "superconducting island arrays". Figures 1 and 2 show the 490 nm-spaced array; S7 and S8 the 550 nm one.
- Simulation (pp.10–12): 1D, 50 wells, B/A = 2 or 6, exponential noise, Euler method; 2D, "240 wells", B/A = 8, C1 = 150, C2 = 2/250, σ = 0.2, Nshape = 4.
- Unstated: current step, excitation, smoothing and derivative method for dV/dI and d²V/dI²; Rn; field calibration and offset; device dimensions; simulation temperature, time step, η, run lengths, averaging.

## 5. Supplementary material
S1–S5 and Figs. S1–S8 are in the PDF. Ref. [41] is a placeholder ("[URL will be inserted by publisher]"). Nothing referred to is missing.

## 6. Data and code availability
None stated.

## 7. Headline claims (tier)
1. Two-step depinning at incommensurate fillings (abstract; 2)
2. Commensurate fillings de-pin in one step (p.2; 1)
3. Intermediate regime consistent with domain wall motion in a polycrystalline vortex lattice (abstract; 2)
4. Strong periodic pinning can favor interface physics over glassy dynamics (abstract; 3)
5. Direct experimental evidence has been lacking, implying this work supplies it (abstract; 2)

## 8. Open questions
- Q-1 (p.4): 8.5 mT for f = 0.525 with a 750 nm lattice?
- Q-2 (p.5): Is there a distinct second d²V/dI² peak, and at which fillings?
- Q-3 (p.4): Do two curves visibly diverge from f = 1/6 in Fig. 2?
- Q-4 (p.4, S5): Is Fig. 2 independent of field history, given S8(c)?
- Q-5 (p.6, S2): Where is the "higher disorder" amorphous simulation?
- Q-6 (p.7): How were domains identified in Fig. 4(b)?
- Q-7 (p.11): 240 wells against ≈190 vortices at f = 0.2?
- Q-8 (abstract): What observation would distinguish glassy from interface dynamics?
- Q-9 (p.3): Are the 100 µA and 20 µA critical currents in ref. [29]?
- Q-10 (p.4): Does ref. [16] report peak reversals?
- Q-11 (p.12): S4 text cites Fig. S5 where Fig. S6 is meant.
No text addressed to a reviewer or AI system was found.
