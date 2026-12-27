# Phase 0: Extraction

## 1. Bibliographic header

- Title: Small-angle scattering reveals heterogeneous nanoparticle size distributions through Bayesian inference
- Authors as printed: Songhao Yin, Yushiro Mori, Yui Hayashi, Zuolin Meng, Lester Canque Geonzon, Hiroyoshi Nakano, Hiroshi Noguchi, Masato Okada, Koichi Mayumi, Kumiko Hayashi
- Server and identifier: arXiv:2611.16587v1 [cond-mat.soft], submitted 12 Nov 2026; 20 pages, 4 figures. Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2611.16587v1). No ancillary files. No published version found on the listing.

## 2. Abstract (verbatim; the arXiv listing carries the same text)

"Nanoparticles have attracted considerable attention owing to their broad range of applications. Surface functionalization further expands their functionality, making them useful in fields such as biomedicine, catalysis, sensing, and environmental remediation. In such applications, nanoparticles may form clusters through aggregation under high ionic-strength conditions, while biologically derived nanoparticles can be intrinsically heterogeneous in size. In this study, we apply small-angle neutron scattering (SANS) and small-angle X-ray scattering (SAXS) to nanoparticles and use Bayesian inference to analyze their heterogeneous particle-size distributions. Because SAXS and SANS probe the wavevector dependence of the static scattering intensity, they can sensitively resolve two distinct particle sizes even when a small fraction (< 10%) of larger particles is mixed with smaller particles. We construct multimodal particle-size distribution models within a Bayesian framework and demonstrate the importance of model selection for accurately estimating heterogeneous particle-size distributions. This approach should be broadly applicable to nanoparticle characterization across a wide range of applications."

## 3. Figures, tables, equations

- Fig. 1 (p. 15): 0 mM SANS, 1 vol%. a: I(q) with one-Gaussian fit; fit departs from data near q = 0.03-0.05 1/Å. b: posteriors, R = 106.5 Å, sigma ≈ 30.2 ± 0.5 Å, b ≈ 0.106 1/cm, s ≈ 3.007. c: P(R). d: E(theta) plateau ≈ 2.5e3 after ≈ 5000-8000 steps. e: exchange rates ≈ 0.7-0.95.
- Fig. 2a (p. 16): 0 and 100 mM SANS. I at lowest q ≈ 33 vs ≈ 50 1/cm (±5%); at q = 0.02 ≈ 6.2 vs 7.3 1/cm (±5%).
- Fig. 2b: fits of Models 1-3; F ≈ 3200 (Model 1), slightly below 0 for Models 2 and 3; p(Model 2) ≈ 1.
- Fig. 2c: P(R) at 100 mM: main peak ≈ 115 ± 2 Å, height ≈ 0.0197 1/Å (sigma ≈ 20 Å); second peak ≈ 258 ± 3 Å, height ≈ 0.0003 1/Å. Dashed 0 mM curve peaks at ≈ 106 Å, height ≈ 0.0133. Inset x-axis labels do not match the main panel.
- Fig. 2d: DLS. CONTIN peaks ≈ 140 Å (0 mM) and ≈ 190 Å (100 mM); 0 mM has a tail to 1e4 Å. g2-1 curves differ only slightly.
- Fig. 3a (p. 17): SAXS of NP1 (nominal 70 Å) and NP2 (110 Å) with fits. NP1 data turn down below q ≈ 0.01 (≈ 100 vs fit ≈ 180 1/cm at q ≈ 0.005); at q ≈ 0.08-0.09 data fall one to two decades below the fits.
- Fig. 3b: NP1 vs 9:1 mixture; mixture higher by ≈ 20-35% at q ≈ 0.005-0.012.
- Fig. 3c: mixture with two-Gaussian fit; same misfits as 3a.
- Fig. 3d: P(R): peaks 79 Å (height 0.0285) and 121 Å (0.0060).
- Fig. 3e: DLS. CONTIN peaks ≈ 55 (NP1), ≈ 100 (NP2), ≈ 80 Å (mix). g2-1 at 0.1 ms: NP1 ≈ 0.157, NP2 ≈ 0.31, mix ≈ 0.265 (±0.01).
- Fig. 4 (p. 18): calculated I(q) and g2-1 for monodisperse spheres, 70+110 Å and 70+260 Å at 9:1 volume.
- Eqs. (1)-(2) (p. 7): I = phi1 R1^3 P + phi2 R2^3 P; DLS weights phi R^3. Eqs. (9)-(11) (p. 11): P(R) is a number-weighted Gaussian, I = s ∫(V Phi)^2 P dR + b. Eqs. (18)-(21): priors. Eqs. (25)-(28): K-component models and F = -log Z.

## 4. Methods

- Samples: "Silica nanoparticle suspensions (LUDOX TM-50, Sigma-Aldrich, product No. 420778-1L)", diluted to 1 vol% in H2O/D2O with D2O fraction 0.9, at 0 mM and 100 mM NaCl (p. 9). Results: "silica nanoparticles at 1 vol% in D2O" and "NP1 and NP2, with different nominal radii of 70 Å and 110 Å" (pp. 3, 5). Abstract and discussion: silica nanoparticles only. Data shown: TM-50 at 0 and 100 mM (SANS, DLS); NP1, NP2, 9:1 mix (SAXS, DLS).
- SAXS: BL-10C Photon Factory, 1.54 Å, 1.32 m, 420 s, glassy-carbon absolute scale (p. 9).
- SANS: SANS-U, 7.0 Å, 10% spread, 1/4/12 m, 298 K (p. 9).
- DLS: ALV, 632.8 nm, 90°, 25 °C, CONTIN (p. 10).
- Inference: exchange Monte Carlo, L = 40, beta = 2.2^(l-L), 10000 burn-in + 10000 samples; error bars = standard deviation of circular averaging (pp. 10, 12).
- Left unstated: source, product and solvent of NP1; solvent, salt and preparation of all SAXS samples; priors for the K = 2 parameters (weights, second radius, Gamma shape and scale); q range used in fits and number of points; whether resolution smearing was applied; time between salt addition and measurement; pH; replicates; prior on model K.

## 5. Supplementary material

None supplied; the arXiv record has no ancillary files. Referred to and missing: Figs. S1-S3 (posteriors for Models 1-3), S4 (posteriors for NP1 and NP2 fits), S5 (SasView fit).

## 6. Data and code availability

"available from the corresponding authors upon reasonable request"; code "will be made publicly available on GitHub" (ref. 14 reads "It'll be provided via GitHub").

## 7. Headline claims

1. Salt (100 mM NaCl) produces a second, larger size population by aggregation, seen by SANS (pp. 4, 6). Tier 2.
2. Two sizes are resolved even at a small (< 10%, or 10 vol%) fraction of larger particles (abstract, p. 6). Tier 2.
3. The 9:1 mixture analysis recovers radii and mixing ratio (p. 5-6). Tier 2.
4. The mixture result validates the Bayesian analysis (p. 3, 6). Tier 2.
5. Bayesian model selection is important for accurate heterogeneous size estimation (abstract, p. 7). Tier 2.

## 8. Open questions

- Q-1 Is S(q) = 1 justified for salt-free charged silica at 1 vol% (pp. 3, 4)?
- Q-2 Do the Fig. 3d peak areas correspond to 9:1 by volume (p. 17)?
- Q-3 Why does the main peak narrow from sigma ≈ 30 to ≈ 20 Å on adding salt (Fig. 2c)?
- Q-4 Was K = 1 versus K = 2 compared for the mixture and for the 0 mM sample?
- Q-5 Why is NP2 fitted at 139 Å alone and 121 Å in the mixture (p. 5)?
- Q-6 Why do the SAXS data fall far below the fits at high q (Fig. 3a, c)?
- Q-7 Why does the measured mixture DLS follow NP2 when Eq. (2) predicts otherwise (Figs. 3e, 4a)?
- Q-8 Do the 0 and 100 mM SANS curves overlap above q = 0.01 as stated (Fig. 2a)?
- Q-9 What are NP1 and its solvent conditions?
- Q-10 "Sec. 1.2" is cited for the errors but no such section exists (p. 12); "twice as large" for 260 Å (p. 7); inset axis of Fig. 2c.
