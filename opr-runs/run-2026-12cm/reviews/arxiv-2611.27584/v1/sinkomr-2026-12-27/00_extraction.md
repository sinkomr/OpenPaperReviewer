# Phase 0: Extraction

## 1. Bibliographic header
- Title: Bayesian Quantum Thermometry of Ultracold Gases with Non-Equilibrium Single-Atom Probes
- Authors: Julian Feß, Luca Granert, Sabrina Burgardt, Silvia Hiebel, Alexander Guthmann, Mohammad Mehboudi, Martí Perarnau-Llobet, Artur Widera
- Server: arXiv, cond-mat.quant-gas; arXiv:2611.27584v1, dated 20 November 2026; publicly available; 23 pages.
- Notices: the abstract page (https://arxiv.org/abs/2611.27584v1) shows one version (v1), no withdrawal and no ancillary files.

## 2. Abstract
Precise thermometry is essential for experiments with ultracold quantum gases, but conventional techniques such as time-of-flight thermometry are destructive and lose sensitivity at low atomic densities. Quantum probes provide an alternative route by encoding temperature information in accessible internal degrees of freedom. Here, we implement Bayesian thermometry with non-equilibrium spin-based single-atom probes immersed in an ultracold atomic bath. Temperature-dependent spinexchange collisions map the bath temperature onto the internal spin populations of the probe atoms. Measurements of these populations are then used to iteratively update a Bayesian temperature estimate. We connect the information gained at different measurement settings to the underlying spin dynamics, identifying intersections of temperature-dependent population trajectories as a source of thermometric ambiguity. Using the expected information gain to optimize measurement settings, we experimentally compare unoptimized, a priori optimized, and adaptively optimized protocols. Both optimized protocols accelerate convergence, with the adaptive protocol reducing the average number of measurements required to reach a prescribed precision by a factor of 2.5 compared with the unoptimized protocol. In the many-measurement regime, we further characterize the protocols through their asymptotic error scaling and the accumulation of Fisher information, while testing consistency with the expected Cramér-Rao bound (ECRB) and the Bernstein-von Mises theorem. These results connect the microscopic dynamics of a quantum probe to efficient measurement design and establish Bayesian spin thermometry as a practical approach for ultracold-gas experiments.

## 3. Figures and tables
- Fig. 1 (p. 3): schematic of the loop, probe and bath, level scheme.
- Fig. 2 (p. 4): Cs atom number per mF vs tau at 975(30) and 630(24) nK; 15 images per point; rate-model lines; inset rates vs T.
- Fig. 3 (p. 8): (a) K vs tau per mF for a flat prior; |+3> maximum about 0.081 at 220 ms, |-3> about 0.087 at 340 ms (deposited data: 0.0812, 0.0875); (b,c) q3, q0 vs tau; (d) intersection-time histogram.
- Fig. 4 (p. 11): example estimate traces, TOF 975, 976, 795 nK, finals 1046, 1010, 952 nK; (d) log error, exponents -1.02, -1.04, -0.99, threshold 1e-4; (e) K, exponents -1.89, -1.96.
- Fig. 5 (p. 12): final estimate vs TOF; 9 unoptimised, 8 a priori, 11 adaptive datasets; adaptive points at TOF 1345 and 1421 nK sit at 1500 nK.
- Fig. 6 (p. 12): k_t per dataset (9, 10, 11).
- Fig. 7 (p. 15): mean log error and ECRB vs k, averaged over 8, 9, 9 datasets.
- Fig. 8 (p. 16): (a) inverse posterior variance at k = 190 vs TOF; (b) against accumulated Fisher information (9, 9, 9).
- Figs. 9-14 (SM, pp. 20-23): TOF image and fit (579(5) nK, N_b 6960(30), t_TOF 7 ms); chi-square fit 968(11) nK; bimodal posterior; q0 trajectories; laboratory time; K vs Fisher information.
- Equations: 1 (exchange), 2 (rates), 3-4 (rate equations), 7 (Poisson likelihood), 11-15 (log error, estimator, gain), 18-20 (protocols), 22-31 (bounds), 32 (BvM), 33-51 (SM).

## 4. Methods
- Samples: about 40 133Cs probes (p. 2, p. 20; Fig. 2 totals in the deposit are 29 and 27); 87Rb bath N_b = 6.6(3)e3, T = 500-1500 nK, density (0.54-1.58)e12 cm^-3, sigma_z 24-42 um, radial 1.6-2.9 um. B = 460 mG. Initial |F=3, mF=+3>, about 95 % purity, measured per dataset. Data shown: bath temperatures from 580 to 1421 nK.
- Procedure: immerse for tau, push out the bath, state-selective removal, fluorescence count of one mF. TOF absorption imaging for T and N_b; N_b re-measured every 50 probe shots in adaptive runs.
- Inference: flat prior 500-1500 nK; Poisson likelihood with mean mu*q; estimator exp(E[log theta]). Unoptimised: 20 tau values 0-1200 ms times 7 states, evaluated in one fixed random order; a priori: fixed argmax of K (mF=+3, tau 200-280 ms); adaptive: tau re-optimised each step, mF=+3.
- Left unstated: trap frequencies; how <n_b> is computed; three-body loss correction in the likelihood; number of datasets excluded from Figs. 5, 7, 8 and why; repetition times; code; value of mu per dataset.

## 5. Supplementary material
Printed in the PDF (Sec. V); nothing missing.

## 6. Data and code availability
Data at https://doi.org/10.5281/zenodo.24390998 (13 spreadsheets, one per figure, CC-BY-4.0; downloaded and read in this run). No code statement; raw per-shot counts and images are not deposited apart from one TOF image.

## 7. Headline claims
C-01 (tier 2), A-01 (1), B-02 (2), C-02 (2), C-03 (2), D-01 (2), E-01 (2), E-03 (2), F-01 (2).

## 8. Open questions
- Q-1: Why do two adaptive estimates equal 1500 nK, the prior limit (Fig. 5c, p. 12)?
- Q-2: Which datasets make up Figs. 5, 6, 7 and 8, whose counts differ (pp. 12-16)?
- Q-3: Is three-body loss in the likelihood (p. 4, p. 5)?
- Q-4: Why is the |-3> gain above |+3> in Fig. 3(a) (p. 8)?
- Q-5: Does the factor 2.5 survive per-temperature comparison (p. 1, p. 12)?
- Q-6: Is the posterior variance a test of accuracy (Fig. 7)?
- Q-7: How was the density range obtained (p. 2)?
- Q-8: Is the bath destroyed in each shot, against the claim of minimal destruction (p. 20, p. 16)?
- Q-9: Are the Fig. 2 error bars Poissonian (p. 4)?
No text addressed to reviewers or AI systems was found.
