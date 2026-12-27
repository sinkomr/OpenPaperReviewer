# Phase 0: Extraction

## 1. Bibliographic header

- Title: Preformed excitons in the excitonic density-wave state of monolayer 1T'-MoTe2
- Authors as printed: Fei Yang, Keyu Wei, Dekun Yang, Kenji Watanabe, Takashi Taniguchi, Yong Zhang, Xuefeng Wang, Fucong Fei, Fengqi Song, Binghai Yan, Xiaoxiang Xi, Junwei Liu
- Server: arXiv:2611.22536v1 [cond-mat.str-el], 17 Nov 2026. Publicly available. 23 pages including Supplementary Materials (pp. 8-23).
- Notices: none found on https://arxiv.org/abs/2611.22536v1 (no comments, withdrawal or erratum; no ancillary files).
- Scope check: experimental paper (new Raman, transport and tunneling data), with theory. Reviewed.

## 2. Abstract (arXiv listing, which matches the paper)

Phase-incoherent preformed excitons have long been anticipated in excitonic insulators, yet their characteristic signatures and underlying physics remain elusive, as the electrical neutrality of excitons hinders direct probes of condensate phase coherence. Here we exploit the emergent excitonic density wave driven by phase-coherent pairings in systems hosting momentum-separated electron and hole Fermi pockets, such as monolayer 1$T'$-MoTe$_2$, as an experimentally accessible probe of excitonic phase coherence. We observe in 1$T'$-MoTe$_2$ that the density-wave order and its associated emergent collective excitations, as revealed by Raman spectroscopy, vanish above $T_c\approx80~$K, whereas the excitonic-insulator state, characterized by a single-particle gap in transport and tunneling measurements, persists up to $T_g\approx100~$K, revealing an intermediate pseudogap-like regime of preformed excitons without long-range phase coherence. Theoretically, we attribute this intriguing separation to two distinct processes governing the loss of excitonic order by its own emergent excitations: boson-driven phase decoherence and fermion-driven pair breaking. Specifically, we identify an emergent low-lying collective excitation as a lattice-pinned phason (phase mode), whose heating-induced gap softening enhances phase fluctuations and drives condensate phase decoherence above $T_c$, while thermal excitations of fermionic quasiparticles gradually suppress and ultimately destroy pairing amplitude at the higher $T_g$. The self-consistent microscopic calculation quantitatively captures our key observations, establishing an excitonic realization of preformed-pairing physics.

## 3. Figures, tables, equations

- Fig. 1a (p.2): DFT bands; hole pocket at Gamma, electron pockets at +-Qe = (0, pi/3b). 1b: DFT phonons and LL/LR Raman at 10 K; M1 (~50 cm^-1), M2 (~150 cm^-1).
- Fig. 2a (p.2): R(T), one trace; R ~5.2 kOhm at 250 K, minimum ~3.15 kOhm near 90 +- 5 K, ~11 kOhm at 20 K; arrow at ~100 K. Inset: dI/dV minus 140 K spectrum, 70-130 K, offset.
- Fig. 2b: Raman c(bb)c-bar, 10-100 K. M1 faint at 70 K, not visible at 80 K. 2c: M1 frequency S1: 50.05 (10 K), 49.8 (30 K), 49.2 +- 0.3 (50 K), 48.35 +- 0.5 (60 K), 47.5 +- 0.8 (70 K) cm^-1 (read at 350-600 dpi). 2d: M1 at 10 K: S1 50.0, S2 52.0, S3 52.5 cm^-1, no error bars. 2e: M1 intensity of S1-S3 normalized at 5 K; 0.2-0.3 at 70 K, 0 at 80 K.
- Fig. 3a schematic. 3b (p.4): |Delta(T)| from 19.0 meV to 0 at 104 K; 18.5 (30 K), 17.4 (50 K), 16.5 (60 K), 15.0 (70 K), 13.1 (80 K), 12.1 (84 K) +- 0.2 meV. 3c: phason gap, 50 cm^-1 at 0 K, ~48.6 (50 K), 46.6 (70 K), 41 (80 K), falls through ~30 at ~84 K to 0; inset II phason velocities c_y/v_F ~0.63, c_x/v_F ~0.26 at low T. 3d: rho_Q(T)/rho_Q(0): 0.89 (50 K), 0.83 (60 K), 0.74 (70 K), 0.59 (80 K), ~0.4 just before jumping to 0 at ~84 K (+-0.01-0.03); inset: M1 intensity against rho_Q^4.
- Eqs. (1)-(9) (pp.3-4): Hamiltonian, order parameter, density wave with factor exp[-<dtheta^2>/2] (4), gap equation (6), phason dispersion (7), gap m^2 = (4 l^2 lambda/D) exp[-l^2<dtheta^2>/2] with l=5 (8), thermal fluctuations (9).
- Fig. SI Fermi surfaces; SII phason dispersion; SIII (p.15) dI/dV differences: 70 K dip minimum near -35 mV, spanning roughly +-75 mV about it; SIV (p.16) spectra of S1-S3 and Ag4, Ag5 linewidths; SV (p.17): (a) M2 frequency 150.1 cm^-1 from 10 to 80 K, (b) M2 for S1-S3, (c) dI/dV 10-50 K, broad dip, minimum near 0 to -15 mV, (d) folded phonon; SVI (p.18) M1 against lattice-CDW amplitudon with gap closing at 100 K; SVII (p.20) intensity against rho_Q^4; SVIII (p.21) q0, |Delta(T)|/|Delta(0)| and rho_Q(T)/rho_Q(0) on one axis.

## 4. Methods

- Samples: monolayer flakes exfoliated from self-flux crystals. Raman: hBN-encapsulated on SiO2/Si; S1 pristine, S2 after 150 C, S3 after further 200 C anneal (5 min each, N2): one flake annealed twice (p.22-23), called "three samples" in the text. Transport: one four-probe device (graphite electrodes). Tunneling: one device, "previously reported in Ref. [59]" (SI numbering: Qiu et al.).
- Raman: 532 nm, < 0.05 mW, 40x, c(bb)c-bar, closed-cycle cryostat; linear baseline, least-squares peak fits.
- Transport: 1 uA, 17.77 Hz. Tunneling: 0.1 mV ac.
- Theory: VASP PBE+SOC; isotropic parabolic bands Eg = 210 meV, mc = 0.40 me, mv = 0.46 me, mu = -40 meV; 2|Delta(10 K)| = 38 meV "experimentally estimated" [Fig. SV(c)]; sqrt(4 l^2 lambda/D) = 50 cm^-1; q parallel to Qe.
- Left unstated: how 38 meV was read off; momentum cutoff of the gap equation and g; values of D and f_ij; current direction relative to b in transport; fit uncertainty definition; line shape and linewidth of M1; independent measure of disorder; which sample the linewidths come from.

## 5. Supplementary material

Supplied (inside the PDF). No item referred to is missing. "Fig. 1(f) of the main text" (Fig. SVII caption) does not exist.

## 6. Data and code availability

No statement found.

## 7. Headline claims

1. The density wave is excitonic, driven by phase-coherent electron-hole pairing (abstract) - tier 3.
2. EI state with single-particle gap persists to Tg ~ 100 K - tier 2.
3. Density-wave order and collective modes vanish above Tc ~ 80 K - tier 2.
4. M1 is a lattice-pinned phason - tier 3.
5. Thermal softening of the phason gap drives decoherence above Tc; fermions destroy pairing at Tg - tier 3.
6. The self-consistent calculation quantitatively captures the observations - tier 2.
7. There is an intermediate regime of preformed excitons without long-range phase coherence - tier 3.
8. This establishes an excitonic realization of preformed pairing - tier 3.

## 8. Open questions

- Q-1: What measurement shows the density wave is excitonic rather than a conventional CDW? (p.1, p.2)
- Q-2: How was 2|Delta| = 38 meV obtained from Fig. SV(c)? (p.21)
- Q-3: Do Fig. 3d / SVIII follow Eq. (4) with the fluctuation that Fig. 3c implies? (p.4, p.21)
- Q-4: Why does M2 have a frequency at 80 K if both modes emerge below 80 K? (p.17)
- Q-5: Why is the dI/dV dip centred near -35 mV at 70 K and near 0 mV at 10 K? (p.15, p.17)
- Q-6: Is the onset near 100 K in R(T) the same across devices and current directions? (p.2)
- Q-7: The cited companion [40] calls the mode P_A, a collective mode of the CDW order parameter; why a phason here? (p.2)
- Q-8: Are Tg, Tc from different flakes comparable at the 20 K level? (p.22)
- Q-9: With D and f as computed, does the loop reproduce Tc = 84 K? (p.4)
