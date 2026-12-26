# Phase 0: Extraction map

## 1. Bibliographic header

- Title: Characterizing the Percoll-induced interaction potential of red blood cells from micro- to macro-scale
- Authors (as printed): Felix Maurer, Kirill Korneev, Christoph Haessig, Lars Kaestner, Christian Wagner, Erin Koos, Minne Paul Lettinga, Alexis Darras
- Server: arXiv (cond-mat.soft, physics.bio-ph); listing comment "Submitted to PNAS. Main text 12 pages, 6 figures; Supporting Information 20 pages, 13 figures, 8 tables"
- Identifier / version: arXiv:2612.35635v1, submitted 2026-12-21; publicly available
- Notices: none found on https://arxiv.org/abs/2612.35635v1 (only v1). No ancillary files.
- The paper states "Claude Opus 5.5 (Anthropic) assisted with code and text." This is a disclosure, not an instruction. No text addressed to a reviewer or AI system was found.

## 2. Abstract (arXiv listing; same wording as the PDF up to line breaks and math markup)

Red blood cell (RBC) aggregation is highly sensitive to the composition of the suspending medium. Percoll, widely used as a density-separation medium, acts as a strong aggregation agent for RBCs, and this attraction underlies the band patterns that form in density gradients. A one-dimensional model of the density-gradient instability reproduces these patterns, but the interaction it requires has so far been assumed rather than measured. Here, we combine optical-tweezers disaggregation experiments, which quantify the depth $W_\mathrm{tw}$ of the pair bond, with confocal measurements of the pair distribution in percolating RBC networks, which quantify the coordination number $n_c$. The bond is about three orders of magnitude deeper than the thermal energy, so the aggregated phase is athermal, and the interaction that drives banding is a cohesive binding energy, $n_cW_\mathrm{tw}$ carried over to the density of the aggregated phase. The band spacing is set by a different combination of the same interaction, the ratio of its fourth to its second moment, which acts as a stiffness length. The pair structure fixes the drive but contains no information on the stiffness length, which we obtain from the measured band spacing of 2.3 mm, the fastest-growing mode of the instability frozen into the pattern. Without an adjusted interaction amplitude, the measured energy reproduces the Percoll concentration at which bands appear. This connects the microscopic bond to the macroscopic instability.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): photograph of banded sample (IPS ~81%, Hct 4%), network rendering with g(r), doublet scheme.
- Fig. 2 (p. 3): model illustration (A-C), IPS 90% tube and spectrum (D, E), IPS 76%, 2% spectra (F). E: maxima near 1.6, 1.9, 2.3, 3.1 mm; tallest 3.1 mm (read, +-0.05 mm). Lambda_exp = 2.3 +- 0.2 mm (p. 3).
- Fig. 3 (p. 5): A tweezer images; B force curves IPS 25-50% (first peaks ~1.3-4.4 pN at L/L0 1.1-1.2; later forces 3-5.4 pN); C F_peak = 0.123 IPS - 1.85 pN, R^2 = 0.978, extrapolated above 50% (read points: 1.3, 1.6, 2.65, 3.1, 3.5, 4.4 pN, +-0.1); D-G structure; H n_c vs IPS; I first-shell integral dense vs 3% (80 at IPS 20; 337(22) um^3 at IPS 80 vs 113 and 186 dense).
- Fig. 4 (p. 6): growth rate sketch.
- Fig. 5 (p. 8): A four tubes IPS 0/27/63/90; B band power 2-5 mm: 4, 3, 27, 46%; C simulated end states and band score; D growth rates; E E_int vs IPS with E_buoy = 19.6 aJ and window 16.2-28.2 aJ; F five spectra.
- Fig. 6 (p. 10): schematic state map; hematocrit-IPS plane.
- Figs. S1-S13, Tables S1-S8 (SI, pp. 13-32 of the PDF). Table S1: W_tw, n_c, E_int per condition (E_int 4.5-16.2 aJ unbanded, 28.2-60.7 aJ banded). S5: stiffness-length onset scan. S6: onset times. S7: simulation drive and stiffness. S8: centroids: measured 2.49, 2.24, 2.35, 2.26, 2.73 mm; model 2.50, 2.45, 2.45, 2.45, 2.45 mm.
- Equations: (1) transport; (2) n_c; (3)-(7) gradient expansion, growth rate, Lambda* = 2 pi sqrt2 sqrt(mu/nu); (8) u = -W_tw g; (9)-(11) drive and E_int = (phi_gel/phi_s) n_c W_tw, phi_gel = 0.30, then interaction term divided by phi_bulk; (12) l^2 = mu/nu; (13) l ~ 0.29 R; (14) E_buoy = a V sigma_rho r_c; (15)-(17) force and potential; (18) band score.

## 4. Methods

- Blood: healthy volunteers; venous EDTA for bands, finger prick for tweezers and confocal; washed (p. 10).
- Tweezers (p. 10; SI S11): IPS:PBS 25:75 to 50:50; cells 1:500; 3 um beads; trap step 0.2 um every 3 s; 1064 nm, 473 mW; stiffness "calibrated before every set of experiments". F = k dx; potential = integral of F over moving-trap displacement from the first force minimum; W_tw = l_w F_peak, l_w = 1.13 um.
- Confocal (pp. 10-11; S11): Optiprep density matching; "phi_RBC = 0.18 to 0.3 in IPS:PBS-OP mixtures with volume ratios of 25:75, 35:65, 40:60 and 50:50"; 3D Omnipose segmentation; g(r) from centroids.
- Sample lists: "fifteen conditions, which span hematocrit 15 to 25% and IPS 25 to 87%"; Hct 30% excluded; four conditions from an earlier series. Dilute 3% stacks at IPS 0, 20, 80. Band samples: IPS 0/27/63/90 at 3% (60 min), and 2, 3, 4% (and 1%, unbanded) at IPS ~76%, from Ref. 24.
- Band images (p. 11): 2000 g; IPS series syringes mean density +-0.007 g/mL ("laboratory record"), hematocrit/general protocol +-0.005 g/cm^3; tube diameter 16 mm; column about 5 cm (p. 2).
- Model (pp. 11-12; S1, S9-S13): 256 grid points (spectra 1024), 90 min, ell = 270 um, drive divided by 0.03 (onset) or 0.624<psi> (spectra); noise added at 40 min and numerical diffusion for spectra; sigma_buoy = aVG/zeta = 2.67e-3 s^-1 (S8).
- Left unstated: number of doublets, curves and donors per IPS for tweezers; trap stiffness value and its uncertainty; trap escape force; number of cells/stacks per confocal condition in the dense set; donors for confocal; gradient steepness G used in the solver (not given as a number); hematocrit-series centrifugation time.

## 5. Supplementary material

SI (included in the PDF) supplied and read. Code and data: see section 6.

## 6. Data and code availability

GitHub (github.com/FelixMaurer/percoll-gr) and Zenodo 10.5281/zenodo.25008745 and .25008741; KU Leuven repository 10.48804/VAPVWP and CNL04Y "become public on publication". On 2026-12-26 the DOI handle service returned responseCode 100 (handle not found) for the two Zenodo DOIs; GitHub was not reachable from this session.

## 7. Headline claims (tier)

1. Tweezers quantify the depth of the pair bond (abstract; p. 4) (2)
2. Confocal g(r) quantifies the coordination number (abstract; p. 4) (1)
3. Bond ~3 orders above k_BT, aggregated phase athermal (abstract) (2)
4. Drive is the cohesive binding energy n_c W_tw (abstract; p. 6) (2)
5. Spacing set by mu/nu of the same interaction (abstract) (2)
6. Stiffness length obtained from the 2.3 mm spacing, the frozen fastest-growing mode (abstract; p. 7) (2)
7. Without an adjusted amplitude the measured energy reproduces the onset Percoll concentration (abstract; significance; discussion) (3)
8. The work connects the microscopic bond to the macroscopic instability (abstract; significance) (3)

## 8. Open questions

- Q-1 Are the two cells separated at the first force minimum where the integral stops? (p. 10)
- Q-2 Does a work integrated over trap displacement equal the pair bond depth? (p. 10)
- Q-3 How many doublets and donors per IPS? (Fig. 3)
- Q-4 What justifies dividing the interaction term by phi_bulk, and what happens without it? (p. 7)
- Q-5 What G does the solver use and how does it compare with the experimental gradient? (p. 11)
- Q-6 Which spin time applies to the hematocrit series? (p. 8, Ref. 24)
- Q-7 Would a constant 2.4 mm predict the five centroids as well as the model? (Table S8)
- Q-8 Where do IPS 60-87% confocal conditions come from if media went up to 50:50? (p. 11)
- Q-9 Is the dense-sample n_c applicable at 3%? (SI S12)
- Q-10 Does the measured potential give any millimetre-scale stiffness length? (SI S4, S6)
