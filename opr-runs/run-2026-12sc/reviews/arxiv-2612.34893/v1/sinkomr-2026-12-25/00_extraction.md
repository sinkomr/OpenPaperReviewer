# Extraction

## 1. Bibliographic header

Recombination of non-equilibrium quasiparticles in disordered superconductors. Steven A. H. de Rooij, Kian Syaifoel, Thomas Rugers, Kevin Kouwenhoven, Tonny Coppens, David J. Thoen, Jochem J. A. Baselmans, Pieter J. de Visser. arXiv:2612.34893v1 [cond-mat.supr-con], 21 December 2026 (dated 22 December 2026). Public. Landing page https://arxiv.org/abs/2612.34893v1 lists v1 only; no correction or withdrawal notice seen.

## 2. Abstract

Disordered superconductors promise to improve superconducting microwave circuits, such as
qubits and radiation detectors, but typically show an unexplained excess microwave loss. Nonequilibrium quasiparticles are a prime suspect for this excess loss, and their dynamics dictate the response of microwave kinetic inductance detectors (MKIDs). This calls for a thorough understanding
of the quasiparticle dynamics in disordered superconductors. We measure non-equilibrium quasiparticle recombination in disordered β-Ta by using it as photon absorber of an MKID, and find a strong
non-exponential single photon response decay. We vary both the photon wavelength (402 nm to
1545 nm) and quasiparticle occupation volume (1.4 µm3 to 68 µm3 ) to test the quasiparticle dynamics model, which includes diffusion and self-recombination, where the photon-induced quasiparticles
recombine among themselves. Contrary to common belief, we show that the non-exponential decay
is not caused by self-recombination, but by an additional mechanism, which is independent of photon
energy. We hypothesize that disorder induces localization of the photon-generated quasiparticles
while they relax in energy, such that they recombine fast within localization sites. These results
shed light on the non-trivial quasiparticle dynamics in disordered superconductors and uncovers a
trade-off between signal-to-noise ratio and photon absorption efficiency in MKIDs.

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) R at 980 nm against ρN; this study ≈ 11 and 12.5 at ρN ≈ 205 µΩcm. (b) Al and β-Ta pulses, 673 nm, 120 mK; τtail = 82 µs; dotted Eq. (2). β-Ta is captioned as the substrate device.
- Eqs. (1)–(3) (pp. 3): Rothwarf–Taylor, analytic solution, initial density. R = 50 µm³/s, τ0 = 81 ns, τpb = 0.82 ns (0.81 in Fig. 3), τesc = 2.3 ns, n0qp(120 mK) = 10 µm⁻³; text values n0qp = 160 µm⁻³ and δnqp(0) = 380 µm⁻³.
- Eqs. (4), (5), Fig. 2 (pp. 4–5): extended model with τtail term and diffusion; D = 0.74 cm²/s, Dph = 0.65 cm²/s, Teff = 100 mK, initial width 0.67 µm.
- Fig. 3 (p. 8): membrane device, four wavelengths, −99 dBm, 20 mK; peaks 0.85, 0.52, 0.36, 0.23 rad (read from vector paths, ±2%); model curves.
- Fig. 4 (p. 9): four volumes (67.7, 11.5, 2.4 or 3.36, 1.4 µm³), 402 nm; measured and model.
- Fig. 5 (p. 11): sketch of the hypothesis.
- Fig. A1 (p. 13): tail and fluctuation times against temperature at −98 and −94 dBm. At 120 mK about 75 and 110 µs against about 20 µs.
- Fig. B1 (p. 15): amplitude and phase against temperature and read power.
- Fig. C1 (p. 16): membrane against substrate, 673 nm; legend and caption disagree on line style.
- Fig. D1, Eqs. (D1)–(D3) (pp. 16–17): R ≈ 7–20 (substrate), 10–20 (membrane); J = 4.0 and 2.3.

## 4. Methods

β-Ta inductor (6 µm × 44 nm for the volume set), NbTiN capacitors; membrane, SiN/Si substrate and sapphire (volume) devices (pp. 6). Dilution refrigerator, box-in-box, lasers 402/673/986/1545 nm, about 100 photons/s per MKID, homodyne readout at 1 MHz, typically 8 dB below bifurcation; 40 × 1 s streams (p. 6). Pulse finding by prominence > 10σ, pile-up rejection (−100/+400 µs), ±3σ prominence window, upsampled alignment, averaging (pp. 6–7). Tail fit range (p. 13). Optimal filter and KDE for R (p. 16).

Samples: abstract gives wavelengths 402–1545 nm and volumes 1.4–68 µm³; Figs. 1 and 3 use the two designs of Ref. 18; Fig. 4 four volume devices.

Unstated: number of pulses per trace; number of devices per design; responsivity values and uncertainty; Al pulse count; uncertainties on τtail and R; solver code.

## 5. Supplementary material

None referred to; appendices A–D are in the PDF.

## 6. Data and code availability

"All data and analysis scripts used in this study have been deposited" at doi:10.5281/zenodo.25483903. The record could not be opened here (host not reachable from this session).

## 7. Headline claims

- Strong non-exponential decay (abstract; tier 2).
- Shape independent of photon energy (Sec. V A; tier 2).
- Decay not caused by self-recombination; another mechanism (abstract; tier 3).
- Any type of self-recombination excluded (Sec. VI; tier 3).
- Self-recombination induced at smallest volumes (Sec. VI; tier 2).
- Localisation hypothesis (abstract; tier 3).
- Trade-off between signal to noise and absorption (abstract, Sec. VI; tier 2).

## 8. Open questions

- Q-1 (p. 8): Are normalised pulse shapes the same across wavelengths?
- Q-2 (p. 9): Is the volume trend ordered, and is it 2.4 or 3.36 µm³?
- Q-3 (p. 11): Do τtail and the fluctuation time agree at the measurement temperatures?
- Q-4 (p. 11): How many resident quasiparticles are available as partners?
- Q-5 (p. 3): Do 380 and 160 µm⁻³ follow from the inputs?
- Q-6 (p. 2, 8): Which device is in Fig. 1(b)?
- Q-7 (p. 16): Which line in Fig. C1 is the membrane?
- Q-8 (p. 5): Is 3.3 fs right?
- Q-9 (p. 11): Is ref. 69 the intended reference?
