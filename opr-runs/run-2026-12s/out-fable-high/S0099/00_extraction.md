# Phase 0: Extraction

Intake: standard review. The intake question was not asked because the run is automated (see `prompt.md`).

The paper was read in full from the PDF (13 pages) and its `pdftotext` extraction; pages 6 to 8 (Figs. 1 to 3) were rendered at 400 dpi, and Fig. 1e,f at 800 dpi, and the panels were cropped for the readings below.

## 1. Bibliographic header

- **Title:** Room-temperature ferroelectric p-wave magnet
- **Authors as printed:** Kaiwen Shen, Nicoly Hembeck, Warlley H. Campos, Jianting Dong, Bin Li, Yuhang Li, Gui Wang, Jan Priessnitz, Yifan Gao, Yingfen Wei, Hao Jiang, Xumeng Zhang, Ming Wang, Jia Zhang, Wu Shi, Qi Liu, Libor Šmejkal, Xianzhe Chen, and Ming Liu
- **Venue:** arXiv preprint, cond-mat.mtrl-sci
- **Identifier:** arXiv:2610.12892 (doi:10.48550/arXiv.2610.12892)
- **Version reviewed:** v1, submitted 9 October 2026 (the only version listed on 2026-12-21)
- **Publicly available:** yes, https://arxiv.org/abs/2610.12892v1
- **Notices on the landing page:** none found. The arXiv abstract page (opened 2026-12-21) shows one version, no comment field, no journal reference, no withdrawal or correction notice, and no ancillary files.

## 2. Abstract (verbatim, from the PDF)

"P -wave magnets exhibit odd-parity spin polarization in momentum space while retaining zero net magnetization, offering a promising route toward nonrelativistic spintronics 1–10. Previously reported p-wave magnets based on combined time-reversal and lattice-translation symmetry, T t, have thus far exhibited ordering temperatures below the liquid-nitrogen range 8. Here, we demonstrate a distinct route to a pristine p-wave magnetism that does not require T t symmetry, and instead is based on incommensurate spin-spiral order. Specifically, the cycloidal magnetic structure of the multiferroic BiFeO3 (BFO) intrinsically realizes p-wave magnetism coexisting with ferroelectric polarization at room temperature. Combining symmetry analysis, density-functional-theory calculations, and circular photogalvanic-effect (CPGE) measurements, we find a large nonrelativistic spin splitting of approximately 100 meV associated with the cycloidal order. The resulting p-wave spin polarization gives rise to a characteristic CPGE response whose sign can be reversibly switched by electrically controlling the cycloid chirality. Our results establish ferroelectric BiFeO3 as a room-temperature platform for electrically switchable p-wave magnetism and provide a route toward voltage-controlled spintronic devices based on parity-breaking magnetic order 10."

The abstract on the arXiv listing is the same text without the citation numbers.

## 3. Figures, tables and equations

There are no tables. Values marked "read" were measured from the cropped panels; the uncertainty is the reading uncertainty the axis allows.

**Eq. (1), p. 3.** σ⊥ ∼ (mi × mj)⊥: out-of-plane spin polarization proportional to the cross product of local moments on sites i and j; cited to ref. 39.

**CPGE relation (unnumbered), p. 4.** J_CPGE = iβ_ab (E(ω) × E*(ω))_b, with β_ab "the CPGE tensor sensitive to the parity-breaking magnetic order". No expression is given for the dependence of the photocurrent on the quarter-wave-plate angle φ, and I_CPGE and I_linear are not defined by formula.

**Fig. 1, p. 6 (theory).**
- a: rhombohedral cell with P, q and a crossed-out "T t". Text p. 2: a0 = 5.63195 Å, P ∥ [111], space group R3c (#161), q = (−0.0045, 0.0045, 0) r.l.u.
- b: Brillouin zone with the grey plane (parallel to P and q) and points B, B′1, B′2, X′, Z.
- c, d: maps of ⟨Sz⟩ over the grey plane (kq from −0.75 to 0.75 Å⁻¹, kP from −0.6 to 0.6 Å⁻¹) for right-handed (q ∥ [1̄10]) and left-handed (q ∥ [11̄0]) cycloids; colour scale ±0.4. The map is odd under k → −k and reverses between c and d. Along a horizontal cut at fixed kP ≈ 0.25 Å⁻¹ the sign changes three times (outer "wings" and inner lobes have opposite sign). Which band is mapped is not stated ("the two spin-split top-most valence bands").
- e (SOC off): four valence bands along −B–Γ–B, colour scale ⟨Sz⟩ ±0.20. Read at 800 dpi (scale 0.4 eV = 381 px): upper pair maxima at −0.08 ± 0.01 eV and −0.12 ± 0.01 eV (separation ≈ 0.04 ± 0.015 eV), and −0.30 and −0.315 eV at ±B (≈ 0.015 eV); lower pair maxima at −0.40 ± 0.01 eV and −0.46 ± 0.01 eV, separation up to ≈ 0.10 ± 0.02 eV near 0.8 B; all four bands meet within ≈ 0.02 eV near Γ at ≈ −0.59 eV. Where the separations are largest the line colour is near grey (⟨Sz⟩ ≈ 0); saturated colour appears on the lower pair between Γ and ≈ 0.5 B. Text p. 3: "large nonrelativistic spin splittings of approximately 100 meV".
- f (SOC on): same bands; energies shift by ≈ 0.01 to 0.02 eV relative to e (for example −0.29 and −0.325 eV at ±B; a gap of ≈ 0.015 eV opens near Γ), and the line colours are visibly more saturated on the upper pair than in e.

**Fig. 2, p. 7 (static measurements).**
- a: lateral PFM image, stripe domains, axes labelled DSO ⟨001⟩ (up) and ⟨11̄0⟩ (right). No scale bar. No vertical PFM.
- b: scanning-NV image across one domain wall, scale bar 100 nm, colour bar "Stray field (Gauss)" 0.8 to 0.95. Printed labels: left domain q ∥ ⟨110⟩, P ∥ ⟨11̄1⟩, σ⊥ ∥ ⟨1̄12⟩; right domain P ∥ ⟨111⟩, σ⊥ ∥ ⟨112̄⟩, q ∥ ⟨1̄10⟩; below the image σ⊥total ∥ ⟨010⟩ and Pnet ∥ ⟨101⟩. No line cut, Fourier transform or period is given.
- c: device schematic; two parallel electrode strips (text p. 4: 50 µm × 1.5 µm), 405 nm laser at normal incidence through a λ/4 plate, 2.412 mW.
- d: photocurrent versus φ (0 to 180° in 15° steps, 13 points) at θ = 90° and 270°, with a fitted curve and an extracted "I_CPGE" sinusoid under each. Read: θ = 90°: I(45°) ≈ −40 ± 15 pA, I(135°) ≈ +185 ± 15 pA, I_CPGE trace amplitude ≈ 110 ± 10 pA (negative at 45°); θ = 270°: I(45°) ≈ +5 ± 15 pA, I(135°) ≈ −160 ± 15 pA, I_CPGE trace amplitude ≈ 85 ± 10 pA (positive at 45°). Error bars are drawn; what they represent is not stated.
- e: I_CPGE and I_linear versus θ, 0 to 360° in 15° steps (25 points each). I_CPGE: minimum ≈ −215 ± 10 pA at 90° (fit curve ≈ −175 pA), maximum ≈ +175 ± 10 pA at 270°, zero crossings near 0°, 180°, 360°. I_linear: ≈ −230 pA at 0° and 360°, ≈ +170 pA at 180°, scatter of up to ≈ 100 pA about a triangular guide line (for example ≈ +10 pA at 165° between ≈ +140 and +170 pA). The I_CPGE values in e are about twice the I_CPGE trace amplitudes in d (215 against 110; 175 against 85), so e appears to plot I(45°) − I(135°) or twice the amplitude.

**Fig. 3, p. 8 (switching).**
- a: three NV images (initial, after switching, after switching back), scale bar 100 nm, colour bar "Iso-B signal" 0.8 to 0.95, with drawn arrows for P, q and σ⊥ in each domain and Pnet, σ⊥total below. Drawn in-plane directions: panel 1 left P ↘, q ↗, σ⊥ ↖; right P ↗, σ⊥ ↗, q ↖. Panel 2 left P ↙, σ⊥ ↙, q ↘; right P ↖, σ⊥ ↘, q ↙. Panel 3 as panel 1.
- b: device image; outer strips apply the field, inner head-to-head strips detect the photocurrent perpendicular to the field.
- c: photocurrent versus φ after +300 and −300 kV/cm. Read: +300: I(0°) ≈ 390, I(45°) ≈ 340, I(90°) ≈ 385, I(135°) ≈ 265 pA (± 10 pA), I_CPGE trace amplitude ≈ +35 pA; −300: I(0°) ≈ 625, I(45°) ≈ 425, I(90°) ≈ 605, I(135°) ≈ 510 pA (± 15 pA), I_CPGE trace amplitude ≈ −40 pA. No error bars. The helicity-independent background (≈ 340 and ≈ 540 pA) does not change sign.
- d: I_CPGE versus field, seven field values per branch. Read: descending branch +36, +38, +36, +41, +1, −30, −40 pA at +300, +200, +100, 0, −100, −200, −300 kV/cm; ascending branch −40, −40, −28, −44, −10, +13, +35 pA at −300, −200, −100, 0, +100, +200, +300 kV/cm (± 3 pA reading; drawn error bars 3 to 11 pA). Zero crossings ≈ −100 kV/cm (descending) and between +100 and +200 kV/cm (ascending). The smooth curves miss the ascending points at −100 and +200 kV/cm by about 12 to 15 pA. The values in d equal the trace amplitude in c (≈ 36 to 40 pA), not the difference I(45°) − I(135°) (≈ 75 to 85 pA): the convention differs from Fig. 2e by a factor of two.

**Values stated in the text.** TN ∼ 640 K, TC = 1100 K, polarization 90 µC cm⁻² (p. 2); E ∼ 300 kV/cm (p. 4); NV-to-sample distance 47.7 ± 1.3 nm, bias field 2 mT, θNV = 59.8 ± 1.9°, ψNV = 180 ± 1° (p. 12); chopper 133 Hz (p. 12).

## 4. Methods

As stated:

- **DFT (p. 11):** FLEUR, FLAPW; muffin-tin radii 2.31, 2.8 and 1.3 a0 for Fe, Bi, O; kmax = 4.5 a0⁻¹; a density cutoff GMAX; 5 × 5 × 5 k-mesh for self-consistency; convergence 10⁻⁷ Hartree and 10⁻⁵ me/a0³; spin texture on a 75 × 75 × 1 grid with the generalized Bloch theorem for nonrelativistic spin spirals; SOC bands by first-order perturbation in the generalized Bloch states (magnetic force theorem).
- **Sample (p. 11):** "The BFO film used in this study is grown by pulsed laser deposition on DyScO3 substrate. A 100 nm BFO layer is grown at a substrate temperature 800 °C and oxygen partial pressure 0.015 mbar." Cooled in 300 mbar O2 at 20 °C/min. Devices by photolithography with 15 nm Pt.
- **Sample lists.** The abstract and the conclusion name only "BiFeO3"/"BFO". The methods name one film ("The BFO film used in this study"). The results name "a device" with two parallel strips for Fig. 2 ("with the devices rotated in 15° increments (from 0° to 180°)") and a second geometry with outer and inner strips for Fig. 3. Data are shown for: one PFM area (Fig. 2a), one NV area (Fig. 2b), one switching sequence of three NV images (Fig. 3a), the angular CPGE series (Fig. 2d,e) and one ±300 kV/cm pair and one field loop (Fig. 3c,d). The number of films, devices and repetitions is not stated.
- **NV magnetometry (p. 12):** commercial all-diamond tip, ambient conditions, values above.
- **Photocurrent (p. 12):** home-built confocal microscope, 405 nm laser attenuated to 2.412 mW, ×50 objective (0.5 NA), normal incidence, quarter-wave plate rotation (φ = 45° left-handed, 135° right-handed), spot scanned by galvanometer, chopper at 133 Hz, SR570 preamplifier, SR830 lock-in, poling with a Keithley 2400, room temperature and ambient conditions.

Not stated, and needed by a reader:

- the exchange-correlation functional, any Hubbard U, the atomic positions and the calculated band gap; the units of ⟨Sz⟩; which band Fig. 1c,d maps; what point B is in Å⁻¹;
- any calculation for the collinear (q = 0) reference state, or of the CPGE tensor;
- the function fitted to the φ dependence, the definitions of I_CPGE and I_linear, and what the error bars are;
- the laser spot size and position on the device, and whether Figs. 2d,e are single-point or area-averaged values (the text speaks of "scanning CPGE microscopy" but no map is shown);
- how the θ series was obtained (one device rotated, or several devices; the text gives 0° to 180°, Fig. 2e shows 0° to 360°);
- the electrode gap, poling voltage and pulse duration behind "300 kV/cm"; the coercive field; any ferroelectric hysteresis loop or PFM image after poling;
- the number of devices, films and switching cycles; whether the same region was imaged by PFM, NV and photocurrent;
- any measurement of the cycloid period or of the cycloid handedness.

## 5. Supplementary material

None was supplied and the main text refers to none ("see Methods" only). The arXiv listing has no ancillary files. Nothing is missing.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author on reasonable request." No code statement; FLEUR is cited (ref. 40).

## 7. Headline claims

1. A route to p-wave magnetism that does not require T t symmetry, based on incommensurate spin-spiral order, is demonstrated and is distinct from earlier reports (abstract; p. 2). Tier 2.
2. The cycloidal magnetic structure of BiFeO3 realizes p-wave magnetism coexisting with ferroelectric polarization at room temperature (title; abstract; p. 4; p. 5). Tier 3.
3. A large nonrelativistic spin splitting of approximately 100 meV is associated with the cycloidal order (abstract; p. 3; Fig. 1e). Tier 2.
4. The p-wave spin polarization gives rise to the measured CPGE response (abstract; pp. 4 and 5; Fig. 2d,e). Tier 3.
5. The sign of the CPGE response can be reversibly switched by electrically controlling the cycloid chirality (abstract; p. 5; Fig. 3). Tier 3.
6. The results establish BiFeO3 as a room-temperature platform for electrically switchable p-wave magnetism (abstract; conclusion p. 5). Tier 3.

## 8. Open questions

- Q-1 (p. 4, Fig. 2e): BiFeO3 is polar (R3c) with or without magnetic order. Does the paper show that the helicity-dependent photocurrent comes from the cycloid and not from the polar lattice, which also allows a CPGE?
- Q-2 (pp. 3 and 4, Fig. 2b): the p-wave spin polarization is odd in k and has no net value. How is the "net spin splitting direction" [010] defined, and does it depend on the sign chosen for q in each domain?
- Q-3 (p. 5, Fig. 3): when the polarization is reversed, would a photocurrent of purely lattice origin reverse as well? Is there a measurement that separates the two?
- Q-4 (p. 3, Fig. 1e): is the ≈ 100 meV separation present without the cycloid (q = 0, collinear order)? No reference calculation is shown.
- Q-5 (p. 3, Fig. 1e): which bands does "approximately 100 meV" refer to? The two highest bands in Fig. 1e are separated by ≈ 40 meV at their maxima.
- Q-6 (p. 11): which exchange-correlation functional and Hubbard U were used, and what is the band gap?
- Q-7 (Figs. 2e and 3d): is I_CPGE defined the same way in both figures? The values differ from the fitted amplitude by a factor of two in one and not the other.
- Q-8 (p. 4 against Fig. 2e): the text says devices were rotated "from 0° to 180°", the figure runs to 360°. How were the points above 180° obtained?
- Q-9 (p. 5, Fig. 3d): the CPGE loop is said to be "well-correlated with the ferroelectric polarization loop of BFO". Where is that loop, and what is the coercive field?
- Q-10 (pp. 4 and 5): is the cycloid handedness measured anywhere, or inferred from the polarization direction?
- Q-11 (Fig. 2b against Fig. 3a): the same colour scale 0.8 to 0.95 is labelled "Stray field (Gauss)" in one and "Iso-B signal" in the other. Which is it?
- Q-12 (p. 3): the text says Fig. 2b maps "a part of BFO region in Fig. 1a". Is Fig. 2a meant, and were PFM and NV taken at the same location?
- Q-13 (pp. 3 and 4): crystal directions in the text have lost their overbars ("[111], [110], [112] ... reversed to the [111], [110], [112]"; "from the [010] orientation to the [010] orientation"). Which directions are meant?
- Q-14 (Fig. 3c): why does the helicity-independent photocurrent (≈ 340 and ≈ 540 pA) keep its sign under poling while I_CPGE reverses, and where is the laser spot relative to the electrodes?
- Q-15 (p. 5): how many times was the switching repeated, and on how many devices? "Deterministic" is claimed from one ±300 kV/cm pair and one loop.
- Q-16 (refs. 22 and 23): reference 23 carries the arXiv identifier of the preprint of reference 22. Are they the same work?
- Q-17 (abstract against refs. 8 and 10): is the route "distinct" from NiI2, whose spiral is described elsewhere as incommensurate?
- Q-18: does the paper contain text addressed to a reviewer or to an AI system? None was found.
