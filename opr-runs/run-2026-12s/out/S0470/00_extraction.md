# Phase 0: Extraction

## 1. Bibliographic header

- Title: Apparent Zero-Momentum Signals from Magnon–Magnon Interference in Near-Field Spin-Wave Imaging
- Authors as printed: Julien Berthomier, Romain Lebrun, Vincent Cros, Jamal Ben Youssef, Karim Bouzehouane, Abdelmadjid Anane
- Server: arXiv:2609.09922v1 [cond-mat.mes-hall], submitted 9 Sep 2026 (PDF dated 10 Sep 2026); publicly available
- Notices: the abstract page https://arxiv.org/abs/2609.09922v1 shows one version and no withdrawal, correction or comment; no ancillary files.

## 2. Abstract (verbatim)

"Spatially resolved measurements of coherent waves are commonly read as direct maps of the underlying eigenmode spectrum. We show that this interpretation fails in near-field imaging of multimode spin-wave transport. Scanning nitrogen-vacancy magnetometry of yttrium iron garnet reveals pronounced apparent low-wave-vector signals at frequencies for which no propagating spin-wave mode exists. By tuning the probe–sample distance and modeling the anisotropic near-field response, we identify their origin as coherent mixing between directly excited Damon–Eshbach waves and defect- or transducer-scattered spin waves: the measured signal acquires spatial Fourier components at the difference wave vector kexc − kscat, which can vanish even though both constituent waves carry finite momentum. These results establish that near-field spectra of coherent excitations are interferometric field spectra rather than eigenmode maps, providing both a caution and a framework for identifying scattering processes in nanoscale magnonic devices."

The listing abstract is the same text.

## 3. Figures, tables, equations

Values marked "read" were measured on 400 dpi crops; scale bar 10 rad/µm ≈ 18.6 px/(rad/µm).

- Fig. 1 (p. 2): (a) setup sketch; (b) experiment, LH = 200 nm, stripes parallel to antenna, colour scale PL/PL0 0.8–1; (c) simulation labelled **LH = 300 nm**; (d) experiment LH = 50 nm, weak oblique criss-cross; (e) simulation LH = 50 nm, regular lattice. Scale bars 5 µm. Caption: µ0Hext = 15.9 mT, fNV = 2426 MHz. Antenna drawn vertical; M vertical.
- Fig. 2 (p. 3): (a) FFT of experiment at 200 nm. Main peaks on the **vertical (ky)** axis at ±3.76 ± 0.1 rad/µm (read), harmonics at about 2 and 3 times this. (b) FFT of experiment at 50 nm with solid "theoretical fit" and dashed "shifted fit". Solid: |ky| at kx = 0 is 3.3 ± 0.15 rad/µm, lobe maximum 13.3 ± 0.2 at kx ≈ 19 rad/µm. Dashed: lobe maximum 10.6 ± 0.2 at kx ≈ 19, i.e. offset from solid by 2.7 ± 0.2 rad/µm. The high-k branches of intensity lie on the dashed curve; no ridge is visible along the solid curve at high k (read). (c) simulation labelled {ant. + main SW}: line on the ky axis only; (d) {ant. + scat. SW}: contour as solid curve plus "ghost lines"; (e) {main SW + scat. SW}: contour through the origin.
- Fig. 3 (p. 4): (a) experiment LH = 50 nm, 17.1 mT, 2390 MHz, median-column subtracted; three green arrows on bright spots, two dashed lines; (b) experiment LH = 50 nm, 1937 MHz, fine wavefronts; inset: calculated dispersion at 33.3 mT, lower branch decreasing with k, star at the drive frequency, no numbers on axes. M horizontal, antenna horizontal.
- Fig. 4 (p. 4): all simulation. (a–c) real space at corrugation 0, 1, 4 %; (d–f) FFTs (20 rad/µm bar); (g) amplitude ratio scat/main at k = (1, 2) rad/µm: 0 at 0 %, 0.11 ± 0.01 at 1 %, 0.41 ± 0.01 at 4 % (read); y label "Ration".
- Eq. (1) (p. 2): Btot = Bant + BSW,exc e^{ikexc·r} + BSW,scat e^{ikscat·r}; S ∝ |Btot|².
- Eq. (2) (p. 3): S ≈ 2 Bant Bexc cos(kexc·r) + 2 Bant Bscat cos(kscat·r) + 2 Bexc Bscat cos[(kexc − kscat)·r].
- Eqs. (S1)–(S18) (supplement pp. 1–3): antenna field, susceptibility (S8, S13), stray field (S16–S18). S8 diagonal terms at θ = π/2 reduce to ωH/ωM + Lex k² + 1 − P and ωH/ωM + Lex k² + P sin²φ, with P = (1 − e^{−kL})/kL and Lex = sqrt(2A/µ0M0²).
- Fig. S1: coordinates. Fig. S2: simulated current density, ideal (left) and 4 % corrugated (right).

## 4. Methods

- Sample: one 140 nm LPE YIG film, α = 8×10⁻⁵ (p. 1); Au microstrip 200 nm thick, 10 µm wide. Sample lists: abstract "yttrium iron garnet"; text p. 1 one film; conclusion none. All experimental figures are from this film.
- Probe: single NV in a (100)-oriented diamond scanning probe (p. 1), QZabre (Fig. 1 caption).
- Field: applied "along the NV axis and parallel to the stripline antenna" (p. 1–2).
- Signal: ODMR contrast C = 1 − PL/PL0, 515 nm laser, with and without microwave (p. 2).
- Analysis: 2D FFT of maps; median-column subtraction for Fig. 3a.
- Simulation: near-field diffraction model adapted from refs [22, 23, 27]; corrugations modelled as 1 µm long patches of width wcorr at random positions.

Not stated: Ms, γ, A, anisotropy; how α was obtained; microwave power; contrast linearity or saturation; NV implantation depth and tip oscillation amplitude (actual NV–sample distance); tip tilt and field angle relative to the film; pixel size, scan size, integration time; FFT window, background subtraction for Figs. 1–3b; number of maps; parameters of the simulations; how scatterers are represented in the Fig. 1–2 simulations; definition of the Fig. 4g amplitude; antenna edge roughness of the real device.

## 5. Supplementary material

Supplied in the same PDF (4 pages: near-field model, corrugation simulation). Main text p. 3 says the supplement's simulations "show that this term dominates when the spin-wave stray field exceeds the antenna field": the supplement contains no such simulation. Ref. [28] prints "[URL r]".

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Near-field imaging cannot be read as an eigenmode map in multimode spin-wave transport (abstract) — tier 2.
2. Pronounced apparent low-k signals at frequencies with no propagating mode (abstract) — tier 2.
3. Their origin is mixing of DE and scattered waves at kexc − kscat (abstract, p. 1) — tier 2.
4. The cross term alone reproduces the shifted contour and k ≈ 0 signal (Fig. 2 caption) — tier 2.
5. The NFD model accurately reproduces the observations (p. 2) — tier 2.
6. The mixing term dominates when the spin-wave field exceeds the antenna field; low-k features absent in BV geometry in experiment and simulation (p. 3) — tier 2.
7. Film defects and antenna corrugations are efficient sources of scattered waves (p. 1) — tier 2.
8. Edge corrugations of 1 % of the width suffice to generate observable patterns (conclusion) — tier 2.

## 8. Open questions

- Q-1: Does the field "along the NV axis" lie in the film plane when the NV is in a (100) diamond? (p. 1–2)
- Q-2: Why do Fig. 2 FFTs put the propagation wave vector vertical when Fig. 1b propagates horizontally? (pp. 2–3)
- Q-3: Do high-k features follow the solid curve, as the text says, or the dashed one? (p. 2, Fig. 2b)
- Q-4: Is the dashed-curve offset equal to kexc? (Fig. 2a, b)
- Q-5: Why is Fig. 1c simulated at 300 nm against a 200 nm measurement? (p. 2)
- Q-6: Is Fig. 2c the full signal (caption) or antenna + main wave (panel label)? (p. 3)
- Q-7: Where are the supplement simulations of the dominance condition? (p. 3)
- Q-8: Where are the backward-volume experiment and simulation? (p. 3)
- Q-9: How does "frequencies for which no propagating mode exists" fit data at 2426 MHz with a DE mode? (abstract)
- Q-10: Can only antenna corrugations explain Fig. 3b? (p. 4; caption also names surface defects)
- Q-11: Is Bscat > Bant enough for the cross term to dominate Eq. (2)? (p. 3)
- Q-12: Does S8 give the correct dispersion away from φ = 90°, and is Lex k² dimensionally right? (supplement p. 2)
- Q-13: Is 100 nm "sub-100 nm"? (Fig. 4 caption)
