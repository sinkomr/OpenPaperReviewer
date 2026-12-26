# Extraction

## 1. Bibliographic header

- Title: Distributed coupling of two-level systems to phonons governs glassy low-temperature behavior
- Authors: M. Molina-Ruiz, T. J. Dauer, H. C. Jacks, M. R. Abernathy, T. H. Metcalf, X. Liu, J. Jiang, H.-P. Cheng, F. Hellman
- Venue: arXiv preprint (cond-mat.dis-nn; cond-mat.mtrl-sci), arXiv:2612.36565v1, submitted 22 Dec 2026, dated 23 December 2026; 29 PDF pages (23 pages main text and references, then 6 pages of supplemental material).
- Publicly available: yes. Landing page https://arxiv.org/abs/2612.36565v1: no correction, concern or withdrawal notice; no ancillary files.

## 2. Abstract (verbatim, from the PDF; line-break hyphenation as extracted)

Amorphous solids exhibit universal anomalous properties at low temperatures that are commonly attributed to tunneling two-level systems (TLSs), yet the microscopic origin of these excitations and their coupling to phonons remain unresolved. In the standard tunneling model, the TLS–phonon coupling constant is usually treated as a single material-dependent parameter. Here, we combine low-temperature specific heat, mechanical loss, sound-velocity measurements, and atomistic simulations to test this assumption in amorphous silicon films whose atomic density, and thereby TLS density, can be systematically tuned by growth conditions. We find that the TLS density inferred from specific heat varies by more than three orders of magnitude with atomic density, whereas the acoustic response, quantified by the mechanical-loss plateau, saturates within the universal glassy range. This breakdown of proportionality between thermal and acoustic observables with increasing TLS density cannot be explained by a single coupling constant. Instead, our results show that TLS deformation potentials are broadly and non-uniformly distributed, so different experimental techniques probe different moments and regions of the TLS population and infer different effective TLS–phonon coupling constants. Atomistic simulations support a log-normal distribution of deformation potentials. We further extend previously observed correlations linking tunneling TLSs to excess vibrational states and thermally activated processes, suggesting a deeper connection among these different low-energy excitations in disordered solids. This distributed-coupling framework reconciles long-standing discrepancies between TLS densities extracted from thermal and acoustic measurements, suggests an explanation for the universal glassy range, and provides microscopic constraints for theories of amorphous materials.

The arXiv listing abstract matches apart from typesetting.

## 3. Figures, tables, equations

- Eqs. 1-4 (pp. 2-3): n0 from c1; n0 = (1/2) ln(4t/tau_min) P; tau_min from gamma, v, rho, T; Q0^-1 = pi P gamma^2/(2 rho v^2). Eq. 5 (p. 3): sound-velocity slope beta. Eq. 6 (p. 11): combination of Eqs. 2 and 4, solved at T = 2 K. Eq. 7 (p. 17): tau_min with gamma_max.
- Fig. 1 (p. 7-8): Cp/T^3 of six films (19, 24, 35 nm new; 112, 278, 310 nm previous), 2-200 K; inset heat capacity of 24 and 35 nm films.
- Fig. 2 (p. 9): n0 versus c_ex, eight points, line n0 = a c_ex^2 (24 nm excluded from fit). Error bar of the 400 C point spans from below 1e45 to about 9e45 J^-1 m^-3 (read, +-30%), around 2e45.
- Fig. 3 (p. 10): (a) Q^-1(T), 11 films, plateau values 4e-6 to 3.3e-4; (b) sound-velocity change and linear fits 2-20 K; (c) beta versus Q0^-1, alpha = 0.24 +- 0.01 K^-1.
- Fig. 4 (p. 12): versus atomic density, (a) n0 (8 films) and Q0^-1 (11 films; other films); (b) gamma, 8 points, 0.026-0.21 eV; (c) P, 8 points, about 1.8e44 to 3.7e47 J^-1 m^-3 (read, +-10%).
- Fig. 5 (p. 15): simulated histograms of gamma_i,l and gamma_i,t with log-normal fits; means 1.5 and 0.9 eV.
- Fig. 6 (p. 15-16): schematic distributions; inset gamma versus P with gamma ~ P^-1/3.
- Table SM1 (p. 28): samples 1-19, growth temperature, rate, thickness, n_at, G, v_l, v_t, Q0^-1. Samples 1-8 have no Q0^-1; samples 9-19 have no calorimetry. v_t is absent for samples 1-4 and 6.
- Table SM2 (p. 28): samples 1-8, c1, c_D, c_ex, c5, gamma_t, gamma.

## 4. Methods (as stated, pp. 6-7 and supplement)

- Growth: e-beam evaporation, 99.999% Si, 50-425 C, 0.05-2.5 A/s, < 3e-9 Torr, 19-319 nm; profilometry with AFM roughness correction; RBS areal density; O < 0.1 at.%, H < 0.01 at.%.
- Specific heat: membrane nanocalorimeters, relaxation method, 2-300 K, masses down to 35 ng; fit 2-10 K of c1 T + c3 T^3 + c5 T^5 (supplement) with c_D computed from n_at, v_l, v_t.
- Mechanical loss and v_t: double-paddle oscillators, anti-symmetric shear mode, f ~ 5500 Hz, 0.3-100 K. v_l: picosecond ultrasonics at room temperature.
- Simulation: 1,000-atom Tersoff a-Si, 27.2 A cube, 4.98e22 cm^-3, melt-quench MD; 1,989 TLSs by bisection and ridge methods, no limits on asymmetry or tunneling.
- Sample lists. Main text: growth 50-425 C. Fig. 1: 19, 24, 35, 112, 278, 310 nm. Fig. 2: those plus 153 and 319 nm (200 C). Fig. 3: 21, 24, 30, ~107, 317 nm (50 C), 60 and 300 nm (225 and 425 C). Tables SM1/SM2: samples 1-19 / 1-8. Abstract and conclusions name no samples.
- Left unstated: which acoustic film (Q0^-1, v_t, rho) is paired with which calorimetry film in Eq. 6; where v_t comes from for samples without it; which of gamma or gamma_t enters Fig. 4(c); uncertainty propagation for gamma and P; TLS selection criteria and strain protocol of the simulation; how many TLSs have thermally relevant splittings.

## 5. Supplementary material

Supplied in the same PDF (sections A-D, Tables SM1, SM2). Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. n0 varies by more than three orders of magnitude with atomic density (abstract; conclusions). Tier 2.
2. Q0^-1 saturates within the glassy range / varies modestly (abstract; conclusions). Tier 2.
3. The breakdown of proportionality cannot be explained by a single coupling constant (abstract). Tier 3.
4. TLS deformation potentials are broadly and non-uniformly distributed; techniques probe different moments and regions (abstract). Tier 3.
5. Atomistic simulations support a log-normal distribution (abstract). Tier 2.
6. The log-normal form consistently describes thermal and acoustic measurements (conclusions). Tier 3.
7. The framework reconciles thermal and acoustic TLS densities; discrepancy is not a breakdown of the STM (abstract; conclusions). Tier 3.
8. gamma ~ P^-1/3 suggests an explanation of the universal glassy range (abstract; conclusions). Tier 3.
9. Correlations to excess vibrational states and thermally activated processes (abstract; conclusions). Tier 2.
10. Title: distributed coupling governs glassy low-temperature behaviour. Tier 3.

## 8. Open questions

- Q-1 (p. 11 vs p. 28): "both CP and Q-1 on the same materials", yet no sample number has both. How are films paired?
- Q-2 (p. 11-12): are the 26-211 meV values transverse, as the text says, or polarization averages (Table SM2)?
- Q-3 (p. 12): which gamma and velocity give Fig. 4(c)?
- Q-4 (p. 9 vs p. 28): 23 nm or 24 nm film for the Q0^-1 comparison?
- Q-5 (p. 9): proportionality n0 ~ c_ex (text) or n0 ~ c_ex^2 (fit)?
- Q-6 (p. 29 vs p. 28): 400 C sample: c1 known to 10% but gamma = 182 +- 362 meV?
- Q-7 (p. 27): fit with or without c5 T^5 (two statements)?
- Q-8 (p. 14 vs p. 12): simulated mean 0.9-1.5 eV versus inferred 0.02-0.2 eV.
- Q-9: how do these results relate to the proportionality of n0 and P reported in ref. [49]?
- Q-10 (p. 16): does gamma ~ P^-1/3 give saturation of Q0^-1?

No text addressed to a reviewer or an AI system was found.
