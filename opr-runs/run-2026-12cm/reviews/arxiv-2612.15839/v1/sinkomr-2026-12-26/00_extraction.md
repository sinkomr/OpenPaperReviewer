# Phase 0: Extraction

## 1. Bibliographic header
- Title: Free-lunch probabilities under linear and minimum-work protocols in an optical trap
- Authors (as printed): Ariel Hertz, Thalyta T. Martins, Sérgio R. Muniz, Pedro V. Paraguassú
- Server: arXiv:2612.15839v1 [cond-mat.stat-mech], 9 Dec 2026; 9 pages, 4 figures; public
- Landing page https://arxiv.org/abs/2612.15839v1: no correction, withdrawal or retraction notice; no ancillary files.

## 2. Abstract (verbatim)
"Single trajectories of a driven small system can require less work than the free-energy difference, w < ΔF. We measure the probability of these events, known as free lunches, for a silica microsphere in an optical trap of time-varying stiffness. We compare a linear ramp with the protocol of Schmiedl and Seifert that minimizes the mean work, in compression and expansion, for several durations and stiffness ratios. Free lunches occur in up to about 60% of the compression trajectories and in at most about 30% of the expansion trajectories, consistent with the Crooks relation, which forbids them from being the majority in both directions. In this system the probability of free lunches is thus set mainly by the direction and amplitude of the driving, and only weakly by the protocol shape."
The listing abstract is the same.

## 3. Figures, tables, equations
- Fig. 1 (p. 2): linear and optimal protocols, compression only.
- Fig. 2 (p. 3): work histograms, Δλ=λi, τP=0.21 τR; legend P_exp/P_sim = 0.590/0.604 (linear), 0.597/0.602 (optimal).
- Fig. 3 (p. 5): P(w<ΔF) against τP/τR, r = 1.97, 3.89, 11.96 (±0.06, ±0.11, ±0.5). Compression data about 0.56–0.61 (r=1.97), 0.50–0.53 (3.89), 0.38–0.48 (11.96); expansion 0.24–0.33, 0.16–0.27, 0.09–0.18 (±0.005 reading).
- Fig. 4(a) (p. 6): P_opt − P_lin at r=11.96; expansion data 0.009–0.033 ± 0.002 against simulation up to 0.055 at τP=2 τR; inset skewness.
- Fig. 4(b) (p. 6): P against r at τP=0.145 τR. Compression data lie above the simulation curves at r ≈ 3.2–10 by about 0.02–0.035 (±0.005); expansion data below; optimal-expansion point at r≈3.2 ≈ 0.095.
- Eq. (3) ΔF = (kBT/2) ln(λf/λi); Eqs. (6), (7) quench limits (p. 2); Eq. (8) Crooks bound (p. 3).

## 4. Methods
- Sample: one kind of bead, silica, 2 µm, water, T stated as 293 K (p. 3). Trap 1064 nm, 63×, NA 1.32; AOD modulation; photodetector intensity monitor; QPD with 785 nm probe at 100 kHz.
- Cycle: thermalization at λi (20 ms, τR ≃ 12 ms), forward, thermalization at λf, time-reversed protocol; N ≃ 10^4 (p. 3).
- Conditions: nominal Δλ/λi = 1, 3, 10 at nine durations 0.1–2 τR; scan Δλ/λi = 1–10 at 0.145 τR; λi ≃ 1.5 pN/µm (p. 3). Abstract: "several durations and stiffness ratios"; Sec. IV: three ratios (Fig. 3) and the scan (Fig. 4b); conclusion: no list.
- Work from discretized Eq. (2) with measured x and λ(t). Calibration "in Refs. [48, 50]".
- Simulations: exact OU steps, ≥600 steps, 2×10^5 (10^6 for Fig. 2), measured r, ideal protocols.
- Error bars: binomial plus ΔF calibration shift; no correction of the data for the radiation-pressure calibration error (p. 4).
- Not stated: per-run stiffness calibrations (in the deposit), the drag wall correction, how the ratios 1.97, 3.89, 11.96 and the scan ratios were obtained, the QPD calibration.

## 5. Supplementary material
None referred to as such. Data and code on Zenodo (doi:10.5281/zenodo.24961934), downloaded and read in this run (136 work files, 136 calibration files, README, notebooks).

## 6. Data and code availability
Per-trajectory works, calibrations, simulation code and notebooks on Zenodo; position time series on request.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Free lunches up to about 60% (compression), at most about 30% (expansion) | Abstract | 2 |
| H2 | Consistent with the Crooks bound | Abstract, Concl. | 1 |
| H3 | Probability set mainly by direction and amplitude, only weakly by protocol shape | Abstract | 2 |
| H4 | Protocol choice changes P by a few points at most | Concl. | 2 |
| H5 | Data agree with parameter-free simulations except expansion at large amplitude | Concl. | 2 |
| H6 | Optimal gives fewer free lunches than linear in compression | Concl. | 2 |
| H7 | Deficit in expansion is from position-calibration error | Concl. | 2 |

## 8. Open questions
- Q-1 (p. 3): Is the expansion "optimal" protocol the minimum-work protocol for expansion, or the time reversal of the compression one?
- Q-2 (p. 3, 5): Which stiffness ratios set ΔF, and do they agree with the per-run calibrations?
- Q-3 (p. 6): Why do compression points of the amplitude scan lie above the simulations?
- Q-4 (p. 6): What caused the r≈3.2 optimal-expansion outlier?
- Q-5 (p. 3): Is T = 293 K the temperature used in the analysis?
- Q-6 (p. 3): Is 20 ms long enough to equilibrate the variance at λi?
- Q-7 (p. 7): Do the paper's own quench limits allow protocol shapes that change P more than amplitude does?
- Q-8 (p. 6): Does the attribution of the sign to skewness separate it from other non-Gaussian features?
- Q-9 (p. 3): The acknowledgements mention use of an AI system; no text addressed to reviewers was found.
