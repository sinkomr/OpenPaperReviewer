# Phase 0: extraction

## 1. Bibliographic header

- Title: Towards a monolithic platform for coupling superconducting circuits to low-loss microwave phonons in AlScN on 4H-SiC
- Authors as printed: Yuanchen Deng, William W. Roberts, Sueli Skinner-Ramos, Dalton Anderson, Katherine Hewey, Xingyu Du, Michael Miller, Brandon Smith, Hwijong Lee, Pingping Chen, Charles Thomas Harris, Roy H. Olsson III, Lisa Hackett, Rupert Lewis, Matt Eichenfield
- arXiv:2607.14319v1 [quant-ph], submitted 15 July 2026 (paper dated 17 July 2026). 11 pages. Publicly available.
- Notices: the listing (https://arxiv.org/abs/2607.14319v1) shows none. No ancillary files.

## 2. Abstract (from the PDF)

> Hybrid superconducting-phonon quantum information processing is promising for cavity QED, measurement-based quantum computing, and many other quantum applications. This is because phonons, relative to microwave photons at the same frequency, can in principle provide ultra-compact footprints, extremely low losses, and higher degrees of connectivity. Moreover, phonons can be strongly coupled to superconducting circuits through the piezoelectric effect. However, this promise rests on finding scalable platforms that can achieve all these benefits without degrading super- conducting circuit performance. This strongly motivates a material platform that monolithically combines low phononic loss, strong electromechanical coupling, and superconducting-circuit com- patibility, without requiring suspended phononics for low loss. Here, we propose and characterize a monolithic quantum acoustic platform that combines aluminum superconducting circuits on exposed silicon carbide (SiC) with piezoelectric aluminum scandium nitride (AlScN) on SiC for integrated phononics. This architecture is enabled by the selective removal of AlScN from designated regions of the chip, allowing aluminum superconducting microwave resonators to be fabricated directly on the SiC while preserving adjacent AlScN-on-SiC regions for phonon transduction. The resulting Al-on- SiC resonators exhibit a coherent lifetime of 2.9 µs, demonstrating the compatibility of exposed SiC regions with aluminum superconducting quantum devices. In parallel, cryogenic surface acoustic delay-line measurements on the retained AlScN-on-SiC regions possess low phononic propagation loss at 4.05 GHz, corresponding to an estimated phonon lifetime of 7.6 µs. Together with the previ- ously demonstrated electromechanical coupling coefficient of approximately 4.3 % and a theoretical upper bound of 8% in this frequency range, these results establish Al-on-SiC/AlScN-on-SiC as a promising monolithic platform for integrating superconducting microwave circuits with piezoelectric phononic components for quantum acoustic networking and hybrid quantum systems.

The listing abstract differs in wording: it says "Here, we characterize a monolithic quantum acoustic platform" where the PDF says "Here, we propose and characterize", "quantum processing" for "quantum information processing", and "show low phononic propagation loss" for "possess low phononic propagation loss". No value differs.

## 3. Figures, tables, equations

- Fig. 1 (p. 4): (a) fabrication flow; (b) optical image of the resonator chip, six CPW resonators and two dark retained squares; scale bar 200 um.
- Fig. 2 (p. 5): read at 300 dpi.
  - (a) Qi against photon number, five resonators. R4: about 76e3 at 0.1 photon to 81e3 at 7e3; R5: 64e3 to 69e3; R1: 37e3-43e3, lowest photon number about 2; R3: 33e3-38e3, lowest about 5; R2: about 13e3 at 0.17, about 16.5e3 from 0.7 upward. Reading uncertainty about 1e3.
  - (b) Qi of R4: "AlScN on SiC" 76e3-81e3; "overtreated SiC" 38e3 (about 15 photons) to 58e3 (1e4); "untreated SiC" about 15e3-16e3, flat.
  - (c) single-photon Qi (1e4), points not labelled by resonator: untreated 6.0, 2.0, 1.8, 1.6, 1.5; AlScN on SiC 7.6, 6.7, 4.1, 3.4, 1.7; overtreated 3.8, 3.4, 1.9, 0.9, 0.4 (+-0.1). The x-axis order (1 untreated, 2 AlScN, 3 overtreated) differs from the numbering of treatments in the text.
- Table I (p. 6): designed/measured frequency (GHz), centre/gap (um), Qc: R1 4.178/3.95, 40/17, 1e6; R2 4.432/3.96, 40/17, 1e5; R3 4.837/4.00, 11/5, 1e6; R4 5.105/4.175, 11/5, 1e5; R5 5.404/4.21, 4/2, 1e6.
- Fig. 3 (p. 7): (a) delay-line chip photo; (b) 500 um delay line; (c) S21, Rayleigh near 2.69 GHz, Sezawa near 4.05 GHz; (d) impulse response. Green (Sezawa) markers at about 0.14, 0.31, 0.49, 0.67 us; pink (Rayleigh) markers at about 0.23, 0.42, 0.61 us (+-0.005).
- Fig. 4 (p. 7): (a) Rayleigh echoes, 500 um line: about -64, -71, -76, -81, -85, -89, -91, -95 dB at 0.17, 0.41, 0.66, 0.91, 1.16, 1.40, 1.65, 1.89 us. (b) plane fit, Rayleigh, echoes 0-6, distances to about 50 mm. (c) Sezawa echoes: about -37.5, -53, -63, -71.5, -76 dB at 0.14, 0.31, 0.49, 0.67, 0.83 us. (d) plane fit, Sezawa, echoes 0-2, distances to about 45 mm; in the 3D view, groups of points at longer distance plot no lower than groups at shorter distance.
- Fig. 5 (p. 8): concept sketch of a boson-sampling circuit.
- Eqs. (1)-(2) (p. 6): echo power T^2 R^(2n) exp(-alpha L), L = (2n+1) L0. Eq. (3) (p. 6): Q = omega/(v_g alpha_lin).
- Values in text: Sezawa 1.02 +- 0.49 dB/cm, Rayleigh 3.16 +- 0.18 dB/cm; v_g 5629 and 4004 m/s; Q 190000 and 58000; tau 7.6 and 3.4 us (p. 6); R_Rayleigh 0.47, R_Sezawa 0.071 (p. 8).

## 4. Methods

- Film: sputtered 1 um AlScN, 42 % Sc, on 4H-SiC ("same recipe" as refs 31, 35); AlN seed layer (p. 8). "High resistivity" SiC (p. 2); resistivity, doping type and polarity not stated.
- Etch: 300 nm PECVD SiO2 hard mask, ICP CF4/O2/Ar, 25 % TMAH 80 C 25 min, 5 % HF 3 min (p. 3).
- Resonators: AZ5214 lithography, descum, 100 nm e-beam Al, lift-off; lambda/4 hanger CPWs, 50 ohm design; dilution refrigerator below 20 mK; mu-metal; S21 fit after Probst et al.
- Samples for resonators: one chip with five working resonators of six (p. 4); for surface treatment, three chips (etch process; untreated SiC; TMAH-only SiC), "The same CPW resonator designs" (p. 5).
- Delay lines: lambda = 1.6 um, Al IDTs (0.8 um pitch), e-beam, 14 x 11 mm chip, L0 from 500 to 10000 um; 7 mK; Keysight P9373B VNA, -80 dBm input; HEMT 40 / 39.5 dB; estimated on-chip power -100 dBm (Rayleigh), -92.5 dBm (Sezawa) (p. 6). Time gating; plane fit in (L, n, P).
- Sample lists: abstract names Al-on-SiC resonators and delay lines "on the retained AlScN-on-SiC regions"; Sec. III describes delay lines "on a 14 by 11 mm AlScN-on-SiC chip"; the conclusion says "the same AlScN-on-SiC chip can simultaneously support" both. Figures show one resonator chip (Fig. 1b) and one delay-line chip (Fig. 3a).
- Not stated: number of delay lines and their lengths; gate windows and filters; fit residuals; whether the delay-line chip went through the etch process; measured Qc; uncertainties on any Qi; photon-number calibration; chips per treatment beyond one each; group-velocity uncertainty; surface characterisation after etching.

## 5. Supplementary material

None supplied and none referred to by the paper.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Selective AlScN removal lets Al resonators be made directly on SiC (abstract, Sec. II) - tier 2.
2. Adjacent AlScN regions are preserved for phonon transduction (abstract) - tier 2.
3. Qi up to 8.0e4 (many-photon) and 7.5e4 (single-photon) (Sec. I, V) - tier 2.
4. Resonators exhibit a coherent lifetime of 2.9 us (abstract) - tier 2.
5. The selective process is compatible with superconducting quantum circuits (Sec. V) - tier 2.
6. Low phononic loss at 4.05 GHz on the retained regions (abstract) - tier 2.
7. Sezawa loss 1.02 +- 0.49 dB/cm and lifetime 7.6 us (abstract, Sec. III) - tier 2.
8. Rayleigh loss 3.16 +- 0.18 dB/cm (Sec. I, III) - tier 2.
9. The same chip can support high-Q resonators and long-lived phonons (Sec. V) - tier 2.
10. Al-on-SiC/AlScN-on-SiC is a promising monolithic platform (abstract) - tier 2.

## 8. Open questions

- Q-1 Were the delay lines made on the chip, or on etched-process wafer, that carries the resonators? (pp. 3, 5, 9)
- Q-2 Can delay lines up to 10 mm lie on the retained patches of Fig. 1b? (pp. 4, 5)
- Q-3 How is 7.6 us affected by the +-48 % uncertainty on alpha? (p. 6)
- Q-4 Does device-to-device scatter in Fig. 4d exceed the propagation signal? (p. 7)
- Q-5 Is the loss power dependent, and what is the phonon occupation at the stated power? (p. 6)
- Q-6 Does R = 0.071 follow from the echo decay of Fig. 4c? (pp. 7, 8)
- Q-7 Why do the Rayleigh markers of Fig. 3d differ in spacing from the echoes of Fig. 4a? (p. 7)
- Q-8 Do the geometry trends exceed the scatter between resonators of the same geometry? (p. 4)
- Q-9 Can bulk dielectric loss make wider CPWs worse, given their similar substrate participation? (p. 4)
- Q-10 Does Fig. 2b show a factor of 4 over both other treatments? (p. 5)
- Q-11 Do "all the resonators" show the same trend in Fig. 2c, whose points are unlabelled? (p. 5)
- Q-12 Why are measured resonator frequencies 5-22 % below design and compressed into 0.26 GHz? (p. 6)
- Q-13 Where does the 8 % upper bound on K^2 come from, and was 4.3 % measured? (p. 1)
- Q-14 Does ref. 47 report a demonstrated suspended LiNbO3 cavity with that coupling? (p. 8)
- Q-15 Does ref. 38 support the statement that silicon has no piezoelectric radiation channel? (p. 4)

