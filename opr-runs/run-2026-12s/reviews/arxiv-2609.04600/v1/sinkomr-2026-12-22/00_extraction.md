# 00 Extraction

## 1. Bibliographic header
- Title: Demonstration of room-temperature, magnetic-field-free, and ultralow-power spin-orbit torque logic device based on composition-uniform van der Waals magnet Fe3GaTe2
- Authors as printed: Zhengxiao Li, Qianbiao Liu, Wenliang Zhu, Lijun Zhu
- arXiv:2609.04600v1 (cond-mat.mtrl-sci), submitted 4 Sep 2026; public. 9 pages.
- Landing page https://arxiv.org/abs/2609.04600v1: no withdrawal, comment or correction notice; no ancillary files listed.

## 2. Abstract (verbatim)
"Van der Waals magnets have received blooming interest in material science and spintronics for the advantages of low magnetization, flexible stacking, strong tunability, and dangling-bond-free interfaces. However, there has been no report of room-temperature magnetic-field-free spin logic device based on a van der Waals magnet. Here, we demonstrate a room-temperature, field-free, low-power, scalable spin-orbit torque in-memory computing logic device utilizing a van der Waals magnet Fe3GaTe2 bit with strong perpendicular magnetic anisotropy and a Pt channel with strong spin Hall effect, high electrical conductivity, and electric asymmetries. Current pulse width-dependent switching measurement reveals a low intrinsic critical magnetic-field-free switching current of 1.8×10^7 A/cm2, a high thermal stability factor of 50, and the potential of an ultralow write power of 1.5 fJ/bit at 1 ns pulse width for a typical industrial-level device dimensions (40 times lower than the industrially optimized W/FeCoB device). These results suggest a great potential of van der Waals magnets in dense, ultralow-power, scalable in-memory computing technologies."
The listing abstract agrees (units written in ASCII).

## 3. Figures, tables, equations
- Fig. 1 (p. 2): a schematic; b-d optical images, double-cross Hall bar, three current geometries; e perpendicular field schematic. f RH vs Hz, three geometries: ΔRH ≈ 3.8 ± 0.1 Ω (±1.9 Ω), Hc ≈ 20 mT (symmetric), ≈ 23-25 mT (asymmetric). g pulse-current loops at several in-plane fields, scale bar 0.1 Ω: loop heights ≈ 0.08-0.17 ± 0.02 Ω; symmetric at 0 mT no loop; left at +1 mT and right at -1 mT no loop. h Ic (mA) vs HL from -200 to 200 mT, ≈ 2.5-3.7 mA (caption calls it current density). i toy-model vectors.
- Fig. 2 (p. 3): a Hz loops at ±1.5 mA DC; field points spaced ≈ 4 mT near switching. b Heff_z vs I, range |Heff| ≤ 0.4 mT; symmetric points mostly -0.2 to 0 mT. c Hc vs I: symmetric ≈ 20 (-1.5 mA), 26 (0), 45 mT (+1.5); left ≈ 17, 23, 40; right ≈ 29, 25, 29 (± 2 mT reading).
- Fig. 3 (p. 5): a AND (left cross), b NAND (right cross): 200 µs loops in normalized RH and 19-step operation sequences; inputs 2.15 mA. b loop: positive current writes "0", negative writes "1". c normalized loops, 10 widths 67-400 µs, both crosses. d Ic vs τ with fits: Δ≈47±5, Ic0=4.6±1.4 mA (left); Δ≈50±5, Ic0=4.0±0.9 mA (right); points ≈ 2.45-3.9 mA.
- Fig. 4 (p. 5): a finite-element current density (colour ≈ 2×10^7 A/cm2 in cross, ≈ 3×10^7 in arms). b write "power" (J/bit) vs channel conductivity: this work 460 pJ (400 µs), 1.5 fJ (1 ns); Fe5GeTe2/Pt, MnPt, TaIrTe4, WTe2 points at 100 µs to 100 ms.
- Eq. (1) (p. 4): Ic = Ic0(1 - Δ^-1 ln(τ/τ0)), τ0 = 1 ns. Eq. (2) (p. 4): P = (Ic/w0)^2 Lwτ/σxx d.
- Text values: Ic ≈ 3.0 mA (1.3×10^7 A/cm2) at 200 µs (p. 3); Heff slopes 0 (symmetric), 0.20±0.03 (left), 0.23±0.03 mT/mA (right) (p. 3); Pt current fraction 37.6 % (pp. 4, 6); jc0 (2.0±0.6) left, (1.8±0.4)×10^7 A/cm2 right (p. 4); Heff ≤ 0.9 mT at 4 mA (p. 4); Tc 349 K (p. 6, SI); W/CoFeB jc0 1.3×10^8, Δ=48 (p. 4).

## 4. Methods
- Samples: self-flux Fe3GaTe2 crystal (Fe:Ga:Te = 1:1:2, 1000 °C, 48 h); exfoliated flake, 37 nm (AFM), on oxidized Si, Ar glove box; 4 nm sputtered Pt (base ~10^-10 Torr); UV lithography and ion milling; Ti 5/Pt 150 nm contacts.
- Sample lists. Abstract: one "Fe3GaTe2 bit". Methods: "A Fe3GaTe2 layer". Results: "the Fe3GaTe2 37/Pt 4 device". Conclusion: "Fe3GaTe2 37/Pt 4". All figures: one double-cross device (two crosses).
- Instruments: Keithley 6221, 2182A. FEM: current continuity; σ(Pt)=3.3×10^6, σ(FGT)=3.4×10^5, electrodes 4.2×10^6 Ω^-1 m^-1.
- Unstated: read current, pulse-to-read delay, switching criterion for Ic, initialization before loops, number of repeats, field calibration and remanence, temperature control, field-sweep step and loop-centre definition, fit procedure for Eq. (1), inputs for the W/CoFeB energy, how the Pt and FGT conductivities were measured, composition analysis.

## 5. Supplementary material
None supplied, none in arXiv ancillary files, no published version found. Referred to: Sec. 1 (no switching without Pt), Sec. 2 (literature switching current densities), Sec. 3 (Joule heating, Tc).

## 6. Data and code availability
"All data are present in the paper." No code statement.

## 7. Headline claims
1. No earlier room-temperature field-free spin logic with a vdW magnet (abstract) - tier 2.
2. Room-temperature field-free SOT switching of the Fe3GaTe2 bit in asymmetric geometries (abstract, pp. 3-4) - tier 2.
3. Field-free AND and NAND logic (pp. 4-5, conclusion) - tier 2.
4. Intrinsic field-free jc0 = 1.8×10^7 A/cm2 (abstract, conclusion) - tier 2.
5. Δ = 50 (abstract, conclusion) - tier 2.
6. 1.5 fJ/bit at 1 ns (abstract, conclusion) - tier 3.
7. 40 times below optimized W/FeCoB (abstract, conclusion) - tier 3.
8. Low-power, scalable, dense in-memory computing potential (abstract, conclusion) - tier 3.

## 8. Open questions
- Q-1 What fraction of the field-driven Hall step does the current switch (p. 2)?
- Q-2 How are 0.1-0.4 mT loop shifts obtained from loops sampled every ~4 mT (p. 3)?
- Q-3 How can 67-400 µs data fix Δ to ±5 (p. 5)?
- Q-4 Does the text's NAND initialization current agree with Fig. 3b (p. 4)?
- Q-5 Why does Hc rise with positive current if Hc is said to be strongly lowered at 4 mA (pp. 3-4)?
- Q-6 Which d, Ic and σ enter Eq. (2) (p. 4)?
- Q-7 Can the Oersted field of the bent current path give the observed Heff (p. 3)?
- Q-8 Are references 2/27 and 16/32 duplicates (pp. 6-8)?
- Q-9 Is composition uniformity measured (title)?
- Q-10 Where do the Fig. 4b comparison points come from (no reference for Fe5GeTe2/Pt) (p. 5)?
No text addressed to a reviewer or AI system was found.
