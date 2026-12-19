# Phase 0: Extraction

Work folder (not committed): `$HOME/opr-work/S0099/`. Paper text from `pdftotext -layout`; figure values read from panels rendered at 300 dpi and cropped. Page numbers are PDF pages (13 pages: main text pp. 1-5, figures pp. 6-8, references pp. 9-11, methods pp. 11-12).

## 1. Bibliographic header

- **Title:** Room-temperature ferroelectric p-wave magnet
- **Authors as printed:** Kaiwen Shen, Nicoly Hembeck, Warlley H. Campos, Jianting Dong, Bin Li, Yuhang Li, Gui Wang, Jan Priessnitz, Yifan Gao, Yingfen Wei, Hao Jiang, Xumeng Zhang, Ming Wang, Jia Zhang, Wu Shi, Qi Liu, Libor Šmejkal, Xianzhe Chen, Ming Liu (first five marked as equal contributors)
- **Server and identifier:** arXiv:2610.12892v1 [cond-mat.mtrl-sci], submitted 9 Oct 2026. https://arxiv.org/abs/2610.12892v1
- **Version reviewed:** v1 (the only version listed on 2026-12-19).
- **Publicly available:** yes (arXiv PDF).
- **Landing page check (opened 2026-12-19):** no correction, expression of concern or retraction notice; no ancillary files listed; no journal reference or DOI other than the arXiv-issued one.

## 2. Abstract (verbatim, from the PDF)

"P-wave magnets exhibit odd-parity spin polarization in momentum space while retaining zero net magnetization, offering a promising route toward nonrelativistic spintronics [1-10]. Previously reported p-wave magnets based on combined time-reversal and lattice-translation symmetry, T t, have thus far exhibited ordering temperatures below the liquid-nitrogen range [8]. Here, we demonstrate a distinct route to a pristine p-wave magnetism that does not require T t symmetry, and instead is based on incommensurate spin-spiral order. Specifically, the cycloidal magnetic structure of the multiferroic BiFeO3 (BFO) intrinsically realizes p-wave magnetism coexisting with ferroelectric polarization at room temperature. Combining symmetry analysis, density-functional-theory calculations, and circular photogalvanic-effect (CPGE) measurements, we find a large nonrelativistic spin splitting of approximately 100 meV associated with the cycloidal order. The resulting p-wave spin polarization gives rise to a characteristic CPGE response whose sign can be reversibly switched by electrically controlling the cycloid chirality. Our results establish ferroelectric BiFeO3 as a room-temperature platform for electrically switchable p-wave magnetism and provide a route toward voltage-controlled spintronic devices based on parity-breaking magnetic order [10]."

The arXiv listing abstract is the same text without the reference numbers.

## 3. Figures and tables

There are no tables and no numbered equations except Eq. (1) on p. 2: σ⊥ ∼ (m_i × m_j)⊥. The text has no supplementary figures.

**Fig. 1 (p. 6): DFT and symmetry.**
- 1a: rhombohedral BFO cell with P, q and the broken T t symmetry (schematic). 1b: Brillouin zone with the cycloid plane shaded (schematic).
- 1c,d: spin textures of the right-handed (RC, q ∥ [1̄10]) and left-handed (LC, q ∥ [11̄0]) cycloids, with a colour map of ⟨S_z⟩ in the k_P–k_q plane; k_q axis −0.75 to 0.75 Å⁻¹, k_P axis −0.6 to 0.6 Å⁻¹; colour scale ±0.4 (units not given); the map is odd in k_q and changes sign between RC and LC.
- 1e (SOC off), 1f (SOC on): bands along −B…Γ…B, E−E_F from −0.8 to 0 eV, colour = ⟨S_z⟩ (scale ±0.20). Text (p. 2): "two highest spin-split valence bands, which exhibit large nonrelativistic spin splittings of approximately 100 meV." Read from the 300-dpi crop of 1e: top pair at the band maximum ≈ −0.08 and −0.12 eV, splitting ≈ 40 ± 10 meV; second pair ≈ −0.40 and −0.47 eV, splitting ≈ 65 ± 10 meV; both pairs nearly merge at Γ and at ±B (≈ 20 meV). (These are differences between the band maxima, a first-pass reading; Phase 7 re-measured the splitting at fixed k: ≈ 45 meV for the two highest bands and ≈ 104 meV for the second pair, see 07_verification.md.) No band is plotted above E_F (no conduction band, no gap value). 1f looks nearly identical to 1e.
- q in the text (p. 2): "q = (−0.0045, 0.0045, 0) in reciprocal-lattice units"; a_0 = 5.63195 Å. My conversion (assuming ideal α = 60° rhombohedral primitive cell, a_c = √2 · 5.632 Å = 7.96 Å): |q| = 0.0045·2√2 · 2π/a_c, wavelength ≈ a_c/0.0127 ≈ 63 nm, direction [1̄10]. The paper does not state the wavelength or whether the DFT used this q.

**Fig. 2 (p. 7): PFM, SNVM, CPGE geometry and angular dependence.**
- 2a: lateral PFM of the film on DyScO3 (110); stripes with alternating contrast and arrows for in-plane P projections; no scale bar.
- 2b: SNVM map, 100 nm scale bar; colour bar labelled "Stray field (Gauss)", range 0.8-0.95; image ≈ 600 nm wide with ≈ 13 nm pixels (estimated from the scale bar). Overlaid arrows: left domain P ∥ <11̄1>, q ∥ <110>, σ⊥ ∥ <1̄12>; right domain P ∥ <111>, q ∥ <11̄0>, σ⊥ ∥ <112̄> (overlines read from the 300-dpi crop; the text extraction drops them). Net: P_net ∥ <101>, σ⊥,total ∥ <010>. Caption: "The magnetic chirality is clockwise in the left domain and counter-clockwise in the right domain."
- 2c: schematic of the CPGE device (laser, λ/4 plate, two electrode strips, current detected between them).
- 2d: photocurrent vs λ/4-plate angle φ (0-180°) for θ = 90° and θ = 270°. At θ = 90°: I_total(45°) ≈ −40 ± 15 pA, I_total(135°) ≈ 185 ± 15 pA; I_CPGE trace min ≈ −115 ± 10 pA (φ ≈ 45°). At θ = 270°: I_total(45°) ≈ +5 ± 15 pA, I_total(135°) ≈ −155 ± 20 pA; I_CPGE trace max ≈ +85 ± 10 pA (φ ≈ 45°). With I_CPGE(φ) = [I(45°) − I(135°)]/2 these numbers reproduce the traces; the paper does not state this definition.
- 2e: I_CPGE vs θ (0-360°, ≈ 15° steps): fitted sinusoid min ≈ −175 pA at θ ≈ 90°, max ≈ +175 pA at θ ≈ 270°, ≈ +15 pA at θ = 0° and 360° (reading ± 10 pA); individual points reach ≈ −215 pA near 90°. I_linear vs θ: a piecewise-linear (triangle) fit from ≈ −165 pA (θ = 0°) to ≈ +170 pA (θ = 180°) and back; points scatter about this line by up to ≈ ±100-150 pA, much larger than their error bars (≈ ±10-20 pA).
- Text (p. 3-4): device "rotated in 15° increments (from 0° to 180°)"; laser 405 nm, 2.412 mW; "two parallel 50 µm × 1.5 µm detector electrode strips".

**Fig. 3 (p. 8): electrical switching.**
- 3a: three SNVM maps (before, after a field pulse, after reverse pulse), colour bar "Iso-B signal" 0.8-0.95 (dimensionless; compare the "Gauss" label in 2b), arrows for σ⊥, q, P per domain, and net P_net, σ⊥,total below each map. Net arrows: map 1 P_net → right, σ⊥,total ↑; map 2 P_net ← left, σ⊥,total ↓; map 3 as map 1. Domain wall (dotted line) shifts between maps.
- 3b: device schematic (outer electrodes for the field, inner pair for photocurrent).
- 3c: photocurrent vs φ after +300 and −300 kV/cm. +300 kV/cm: I_total ≈ 265-395 pA, I_CPGE ≈ +35-40 pA at φ ≈ 45° (I_total(45°) ≈ 345, I_total(135°) ≈ 265). −300 kV/cm: I_total ≈ 420-640 pA, I_CPGE ≈ −40 pA at 45°. The I_total mean differs by ≈ 200 pA between the two states.
- 3d: I_CPGE vs E, 7 field points per branch. Down-sweep (blue): +41 ± 6 (0), +36 ± 5 (100, 200, 300), +1 ± 5 (−100), −30 ± 4 (−200), −40 ± 10 pA (−300). Up-sweep (orange): −40 ± 4 (−300, −200), −28 ± 3 (−100), −44 ± 10 (0), −10 ± 8 (100), +13 ± 3 (200), +36 ± 5 pA (300) (values read from the plot, ± 3-5 pA reading uncertainty plus the plotted bars). Sign changes near −100 kV/cm (down) and near +90 to +110 kV/cm (up). The drawn sigmoids are not fits with stated functional form; several points lie 10-15 pA off them (orange at −100 and +200).
- Field value: "E ∼ 300 kV/cm" for pulses; the electrode gap is not given.

## 4. Methods (as stated)

- **Sample (p. 11):** BFO film, 100 nm, PLD on DyScO3 (DSO) substrate, 800 °C, 0.015 mbar O2, cooled in 300 mbar O2 at 20 °C/min. Devices by photolithography; 15 nm Pt electrodes by physical vapour deposition. (The abstract, text and figures speak of "a BFO film" / "the BFO sample"; no number of films or devices is given.)
- **DFT (p. 11):** FLEUR (FLAPW) [40]; muffin-tin radii 2.31, 2.8, 1.3 a0 (Fe, Bi, O); k_max = 4.5 a0⁻¹; G_max = 10 a0⁻¹ [as printed: "10 me/a0³"-type unit garbled in text extraction]; SCF on 5×5×5 mesh; spin texture on a 75×75×1 grid; generalized Bloch theorem for nonrelativistic spirals [41]; SOC added perturbatively by projection on the spiral eigenstates (force theorem) [42].
- **SNVM (p. 12):** commercial all-diamond tip (CIQTEK), single NV, ambient; NV-to-sample distance d = 47.7 ± 1.3 nm; bias field 2 mT along the NV axis; NV axis at θ_NV = 59.8 ± 1.9° and ψ_NV = 180 ± 1° from the surface normal.
- **Photocurrent (p. 12):** home-built confocal microscope; 405 nm solid-state laser; power attenuated to 2.412 mW; ×50 objective, NA 0.5; λ/4 plate (circular at φ = 45° and 135°); galvanometer scanning for maps; chopper 133 Hz with SR830 lock-in, SR570 preamplifier; poling through a Keithley 2400; room temperature, ambient.

**Not stated (needed by a reader):**
- the exchange-correlation functional, any Hubbard U on Fe, the Fe moment and the collinear-parent magnetic order used, the crystal structure used in the DFT, whether the DFT used the physical q, the unit of ⟨S_z⟩, any gap value, and any conduction bands;
- the cycloid wavelength seen by SNVM, and any quantitative analysis of the SNVM images (FFT, line cuts, noise level, acquisition time per pixel, which MW frequency the Iso-B map was taken at);
- the number of films, devices, domains, and repeated runs behind any figure; what the error bars are;
- the functional form used to extract I_CPGE, I_linear and the offset D from I_total(φ); how I_CPGE is normalised;
- the electrode gap, and so the field in the film; contact type; dark current; laser spot size and position on the device; power dependence;
- temperature dependence of any signal; any control on a film or condition without the cycloid; any measurement above T_N;
- a polarization loop or any PFM after switching; the coercive field of this film;
- how the 180-360° half of Fig. 2e was obtained when devices were rotated "from 0° to 180°".

## 5. Supplementary material

None supplied; the main text does not point to supplementary figures or notes. The arXiv listing shows no ancillary files. A published version does not exist yet (preprint only), so there was no publisher page to check.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author on reasonable request." No code statement.

## 7. Headline claims (with tiers)

1. Title/abstract: BFO is a room-temperature ferroelectric p-wave magnet (tier 3).
2. Abstract: "the cycloidal magnetic structure of the multiferroic BiFeO3 (BFO) intrinsically realizes p-wave magnetism coexisting with ferroelectric polarization at room temperature" (tier 3).
3. Abstract: "a large nonrelativistic spin splitting of approximately 100 meV associated with the cycloidal order" (tier 2).
4. Abstract: "The resulting p-wave spin polarization gives rise to a characteristic CPGE response whose sign can be reversibly switched by electrically controlling the cycloid chirality." (tier 3).
5. Abstract: "a distinct route to a pristine p-wave magnetism that does not require T t symmetry, and instead is based on incommensurate spin-spiral order" (tier 2).
6. p. 4: CPGE peak positions at 90° and 270° "match exactly" the p-wave spin polarization direction [010], "confirming the coexistence of ferroelectricity and p-wave magnetism at room temperature" (tier 3).
7. p. 5: polarization reversal flips the cycloid handedness, seen by NV imaging (tier 2).
8. p. 5: CPGE sign reversal "directly manifests the reversal of the p-wave spin polarization direction" (tier 3).
9. Abstract: "Our results establish ferroelectric BiFeO3 as a room-temperature platform for electrically switchable p-wave magnetism" (tier 3).
10. Abstract/p. 1: previous Tt-based p-wave magnets have ordering temperatures below the liquid-nitrogen range (tier 1).

## 8. Open questions

- Q-1 (p. 4-5, Figs. 2e, 3): The same CPGE geometry, polarity switching and sign pattern could arise from the polar lattice of ferroelectric BFO without any magnetic order. Which measurement here separates the two (temperature across T_N ≈ 640 K, a film without a cycloid, wavelength dependence)?
- Q-2 (p. 5): "the CPGE current is linearly dependent on the spin polarization orientation": where is this derived, and for a nonrelativistic p-wave magnet, in which the light couples to orbital motion, what is the mechanism by which helicity selects a spin?
- Q-3 (p. 3, Fig. 2b): What in the SNVM maps shows handedness? A single NV axis gives a scalar map; the clockwise/counter-clockwise labels look assigned from P, not measured.
- Q-4 (p. 3, Fig. 2b vs 3a): The same colour range (0.80-0.95) is "Stray field (Gauss)" in Fig. 2b and a dimensionless "Iso-B signal" in Fig. 3a. Which is it, and what is the cycloid contrast relative to pixel noise?
- Q-5 (p. 1, 2, Fig. 1e): The abstract and text say ≈ 100 meV; the plotted bands show ≈ 45 meV (two highest bands) and ≈ 104 meV (second pair) maximum splitting at fixed k along the plotted path (corrected in Phase 7; the first draft compared band maxima, giving ≈ 40 and ≈ 65 meV). Which pair does the 100 meV refer to?
- Q-6 (p. 2, 11): What functional, U, magnetic order and q were used in the DFT, what is the gap, and how does the splitting scale with |q|? (a ≈ 2° rotation between neighbouring Fe moments is small for a 100-meV effect).
- Q-7 (Fig. 2d vs 2e): I_CPGE at θ = 90° and 270° is ≈ −115 and +85 pA in 2d but ≈ −175 and +175 pA (fit) in 2e. Are these the same quantity?
- Q-8 (p. 3 vs Fig. 2e): The text says the device was rotated 0° to 180°; Fig. 2e shows θ from 0° to 360°. Are the points beyond 180° independent measurements?
- Q-9 (Fig. 2e): The I_linear fit is a triangle wave and the data scatter far outside their error bars. What model is fitted?
- Q-10 (p. 5): "well-correlated with the ferroelectric polarization loop" and "precisely when the electric field crosses the coercive field": no polarization loop or coercive field is shown.
- Q-11 (p. 4-5, Fig. 3a): P reversal is described as a "full and reversible flip" but the SNVM maps and text describe 71° reorientation; P after switching was not imaged by PFM. Is net P reversed?
- Q-12 (Fig. 3c): The mean photocurrent changes by ≈ 200 pA between the two poled states while I_CPGE is ≈ 40 pA. What does this polarity-dependent background do to the extraction?
- Q-13 (all figures): How many devices, films and regions? Fig. 3d has one loop, one device.
- Q-14 (abstract vs p. 2 vs ref. 8): NiI2 [8] is an incommensurate spin helix; is the claimed "distinct route" new relative to [8]?
- Q-15 (ref. 28): A reference the paper cites for BFO electric-field control (Wang et al., ref. 28, arXiv:2601.06738) reports CPGE from the pristine BFO spin cycloid that does not reverse with field polarity. Why does the cycloid state flip here?
- Q-16 (p. 3): "a part of BFO region in Fig. 1a" refers to the wrong figure (Fig. 2a is the PFM image).
- Q-17 (ref. 23): reference 23 cites arXiv:2411.00717 under a title that the arXiv record for that identifier does not carry.
- Q-18 (p. 4): "The measured peak positions (at 90° and 270°) match exactly": what is the uncertainty on the fitted phase?
- Text addressed to a reviewer or to an AI system: none found.
