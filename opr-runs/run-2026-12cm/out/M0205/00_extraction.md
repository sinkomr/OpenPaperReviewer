# Extraction

## 1. Bibliographic header

- Title: Two-dimensional confinement governs the size evolution of in-vitro biomolecular droplets
- Authors as printed: Michio Tateno, Youxing Xu, Sam Wilken, M. Cristina Marchetti, Omar A. Saleh
- Venue: arXiv preprint, cond-mat.soft; arXiv:2612.19589v1, submitted 12 Dec 2026 (PDF dated December 15, 2026)
- Publicly available: yes
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.19589v1), opened in this run, shows one version and no withdrawal or correction notice and no ancillary files.
- 18 pages: 9 main, 9 supplementary (SI).

## 2. Abstract (verbatim, line breaks removed)

Biomolecular droplets (‘condensates’) in laboratory experiments tend to grow in size over time, but their growth is often substantially slower than predicted by classical coarsening models, which yield power-law exponents of −1 and 1/3 for, respectively, the droplet number density 𝑁 and mean radius ⟨𝑅⟩. The physical origin of this longstanding discrepancy has remained unclear. Here, we show that it can be explained by a simple geometric effect: when droplets sediment onto a substrate, their Brownian motion is confined to two dimensions (2D) while individual droplets retain a 3D shape (typically spherical). Through experiments, simulations, and theory, we demonstrate that this dimensional mismatch fundamentally alters growth dynamics. Specifically, 𝑁 and ⟨𝑅⟩ exhibit slower power-law exponents of, respectively, approximately −0.6 and 0.2, while the dropletsize distribution becomes nearly symmetric, in contrast to the positively skewed distribution predicted for the classical 3D theory. Our findings establish a framework for understanding the effects of geometric confinement on droplet-size statistics, with relevance to a wide range of experimental and industrial settings where droplets are large enough to appreciably sediment. Particularly, our results show that slower-than-classical growth typically observed in microscopy-based condensate experiments need not indicate anomalous mobility or additional coarsening mechanisms.

The arXiv listing's abstract has the same wording (with TeX markup).

## 3. Figures, tables, equations

Values marked "vector" were read from the vector paths inside the PDF (poppler `pdftocairo -svg`, axes calibrated on the printed ticks). Their reading error is below the line width, about 1%.

- Fig. 1 (p. 2): schematic; micrographs of two runs, (phi_v, Lz) = (1.8%, 30 um) and (8.2%, 127 um); area fraction labels 11.1 to 4.2% and 52.0 to 28.9%.
- Fig. 2 (p. 3): <R>(t), N(t), l(t) for ten runs; guide slopes 0.2, -0.6, 0.3. Vector: over 100 min to the end, nu = 0.14 to 0.20 (mean 0.17), mu = 0.49 to 0.68 (mean 0.56), lambda = 0.24 to 0.34. l = N^-1/2 to within 0.3%.
- Fig. 3 (p. 4): A, rho(R,t) for three runs at 60, 225, 900 min, x axis labelled R [um]; B, <R>^4 rho vs R/<R>; C, all runs at t = 900 min divided by phi_v A Lz, with simulation and Smoluchowski curves for 3D-3D and 2D-3D and an "Asymptotic 2D3D" curve. Vector: mean R in A is 1.515 to 1.519 times <R> in Fig. 2A for every checked run and time (e.g. 7.03 vs 4.64 um at 60 min, run 0.018,30).
- Fig. 4 (p. 6): F23(N(t)) - F23(N(t1)) against (t - t1)/tau0, t1 = 60 min, gamma = 2, tau0 fitted.
- Fig. 5 (p. 6): D vs R for ten runs and three dilute samples; lines of slope -1 and -2 and Eq. 10. Vector: dilute data reach R = 2.0 um; fitted gamma per run 1.2 to 2.5 (0.1 for run 0.082,127), dilute 2.0 to 2.7; pooled gamma without run 0.082 = 1.70 with the dilute samples, 1.59 without them; local slope of the Eq. 10 curve 1.75 (4 um) to 1.35 (20 um).
- Eqs. 1-10 (pp. 4-7): scaling ansatz; Smoluchowski equation; 3D and 2D kernels; D = D0 (R0/R)^gamma; asymptote <R> ~ (t/log t)^(1/(gamma+3)) (Eq. 8); F23 (Eq. 9); wall-drag average (Eq. 10).
- Fig. S1 (SI p. 2): phi_v(t) per run; values fall by roughly 10 to 25% over the runs; lever rule.
- Fig. S2 (SI p. 3): intensity profiles, threshold 1.3, radius detection.
- Fig. S3 (SI p. 4): fitted nu(t0), mu(t0), lambda(t0) with 95% intervals; nu spans about 0.07 to 0.37, mu up to about 1.2.
- Fig. S4 (SI p. 5): coacervates, three gaps. Vector, 10 to 100 min: N slope -0.75 (127 um), -0.61 (200 um), -0.57 (400 um); <R> slope 0.19, 0.22, 0.23.
- Fig. S5 (SI p. 8): simulated f for gamma = 1, 2, 3; residual sum of squares (RSS) vs gamma, about 0.160 (gamma = 1), minimum about 0.131 near 2.2, within the shaded range of R/<R>.
- Fig. S6 (SI p. 9): simulated <R>, N, l, phi_a; dashed slopes at nu = 0.18; gamma of the runs not stated.
- Fig. S7 (SI p. 9): MSD vs lag time for six runs.
- Table S1 (SI p. 1): sequences of the X-shaped nanostar.
- Eqs. S1-S15 (SI pp. 6-8): theory and simulation. S11 has beta = (4 pi/3 phi_v Lz)^(1/3).

## 4. Methods

Samples, as listed: main text, ten trajectories with phi_v = 1.2 to 8.5%, Lz = 30 or 127 um, PAM or PEG coating; SI S1, eight with X-shaped nanostars and PAM, two with H-shaped particles and PEG (legend entries 0.012,127 and 0.027,127); Methods, three further dilute samples phi_v about 0.002, 0.005, 0.01 (PAM, 30 um) for D(R); SI S4, three protamine/citrate runs (0.0028,127; 0.0030,200; 0.0025,400). Conclusion: no list.

Imaging: spinning-disk confocal, 10x, 0.66 um per pixel, 2048x2048, 32 planes, 2.6 um step, frames every 3 or 10 min; radius from threshold 1.3 crossing in four directions, mean of the two shortest; edge droplets (32 px) excluded. MSD = 4 D t', t' = 15 min (dilute: frames every 10 s, t' = 1 min). Simulation: overdamped Langevin, N particles, gamma = 1 to 3, initial area fraction 0.9 to 15%, 50 trajectories.

Left unstated: number of replicate runs per condition; uncertainties on phi_v, radius, exponents (except S3 fit intervals) and gamma; radius calibration against a standard; drift subtraction in MSD; whether tau0 is fitted per run and its values; how the "Smoluchowski" curves of Fig. 3C were computed; gamma used in Fig. S6; density and viscosity of the coacervate phases.

## 5. Supplementary material

Supplied: SI sections 1-7, Figs. S1-S7, Table S1. Referred to and not available: "Supplementary Movies" (SI S1, on PEG pinning); none are among arXiv ancillary files. No headline claim depends on them alone.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. The discrepancy with classical coarsening is explained by 2D confinement of 3D droplets (abstract). Tier 2.
2. The dimensional mismatch fundamentally alters growth dynamics (abstract, conclusion). Tier 2.
3. N and <R> follow exponents of about -0.6 and 0.2 (abstract, conclusion). Tier 2.
4. The size distribution is nearly symmetric, unlike the positively skewed 3D prediction (abstract). Tier 2.
5. The distribution obeys a time- and mass-independent scaling function (conclusion). Tier 2.
6. The trends are quantitatively reproduced by the 2D-3D Smoluchowski theory (conclusion). Tier 2.
7. Slower-than-classical growth need not indicate anomalous mobility or other mechanisms (abstract). Tier 2.

## 8. Open questions

- Q-1 (pp. 3-4): Why are the radii in Fig. 3A about 1.5 times those of Fig. 2A?
- Q-2 (SI p. 6-7): Should beta contain a factor 1/2, given that the logarithm is ln[r_cut/(2<R>)]?
- Q-3 (p. 5): Is the logarithm weak enough for nu = 1/(gamma+3)?
- Q-4 (pp. 5-6): Is gamma = 2 needed when the measured D(R) is used?
- Q-5 (p. 6): Are the 3D-3D and 2D-3D curves of Fig. 3C different in skewness?
- Q-6 (p. 8): Is the printed scaling function (exponential of -(Wz)) the plotted one?
- Q-7 (SI p. 5): Does the 127 um coacervate run have N ~ t^-0.6?
- Q-8 (SI p. 4): Why do the Fig. S3 exponents exceed the log-log slopes of Fig. 2?
- Q-9 (p. 7): Are the cited slow-coarsening studies ones with sedimented droplets?
- Q-10 (p. 2): Does the PEG versus PAM comparison also change the particle?
- Q-11 (SI p. 9): Do the simulations cover the experimental area fractions (4 to 52%)?

No text addressed to a reviewer or an AI system was found.
