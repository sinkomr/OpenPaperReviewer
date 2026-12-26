# Extraction: arXiv:2609.28837v2

## 1. Bibliographic header

- **Title:** Imaging how fluctuations destroy superconductivity in two dimensions
- **Authors as printed:** Logan Bishop-Van Horn, Teng Zhang, Sara Metti, Tyler Lindemann, Michael J. Manfra, Kathryn A. Moler
- **Server and version:** arXiv:2609.28837v2 [cond-mat.supr-con], submitted 23 Sep 2026, v2 13 Oct 2026. Publicly available.
- **Notices:** none found on https://arxiv.org/abs/2609.28837v2 (read 2026-12-26). No ancillary files listed.
- **Data:** Zenodo record doi:10.5281/zenodo.22698999 (open, CC BY 4.0; data, analysis code, CAD). Opened in this run; parts downloaded.

## 2. Abstract (verbatim)

"Two-dimensional superconductors test our understanding of quantum phases. Low-temperature “anomalous metal” states are widely observed where conventional theories predict only superconducting or insulating ground states. In model systems based on proximity-coupled Josephson junction arrays, the critical temperature falls far faster with decreasing normal-state conductance than predicted by existing models. Whether these observations indicate a new quantum phase, a need to refine models of disorder and fluctuations, or both remains unresolved. Using scanning magnetic susceptometry, we image the local superfluid phase stiffness ρs in gate-tunable Josephson junction arrays consisting of epitaxial Al islands on an InAs quantum well. Across six arrays and more than two orders of magnitude in the zero-temperature phase stiffness ρs0, the diamagnetic critical temperature Tc,φ is suppressed more strongly than can be explained solely by thermal phase fluctuations, scaling approximately as Tc,φ ∝ ρs0^0.3. While ρs is remarkably uniform at high carrier densities, at low carrier densities we find that anomalous metal transport emerges together with large-scale inhomogeneity that transport alone cannot directly detect. These results are inconsistent with a classical XY description within standard junction models, instead pointing to quantum fluctuations that suppress superconductivity throughout the superconducting phase and amplify inhomogeneity near the superconductor-insulator transition, producing anomalous metal behavior."

The arXiv listing abstract is the same.

## 3. Figures and tables

| Item | Page | Content and values used |
|---|---|---|
| Fig. 1 | 4 | Device, SEM, b=150 nm map at 0 V, Al film response (Tc,φ^Al = 1.95 K), M′ and Rs(T) for b=200 nm |
| Fig. 2 | 6 | ρs(Vg,T), six arrays; peak ρs0 ≈ 10–19 K |
| Fig. 3a | 9 | ρs(T) at Vg,peak with EJ(T) and classical XY curves (γB=2.75; RN = 242, 500, 1000, 2000 Ω/□). Vg,peak: -0.350, -1.100, -0.225, -0.700, -0.775, -0.540 V for b = 150 … 500 nm |
| Fig. 3b | 9 | ρs0 vs σN, b=200 and 300 nm; two branches |
| Fig. 3c | 9 | Tc,φ vs ρs0; T0=0.55(4) K, α=0.294(6); XY curves plateau ≈1.8 K |
| Fig. 4 | 11 | b=200 nm ρs, Rs(T,Vg); ρs0(Vg); RN, Rs0; temperature scales. Tc,φ defined as highest T with ρs > 0.1 K |
| Fig. 5 | 12 | b=200 nm Rs0, ρs0, σN vs Vg; M′ maps (color scale differs per row) |
| Figs. 6–14 (extended) | 17–22 | Field simulation; sweeps; heating/cooling; individual fits (Fig. 9: α = 0.276, 0.238, 0.264, 0.286, 0.308, 0.303; T0 = 0.61, 0.70, 0.65, 0.60, 0.47, 0.50 K); high-density maps; field-current linearity (Fig. 11, 12); current independence of maps (13, 14) |
| Table 1 | 17 | Capacitances; EC/kB = 0.20 K, ECΣ/kB ≈ 0.40 K |
| Eqs. 1–6 | 7–15 | CPR, induced gap, EJ(T), BCS gap, XY Hamiltonian, helicity modulus |
| SI S1–S7 | S1–S12 | Microscope, background subtraction, conversion (Table S1: A = 2.47–2.81 K/(Φ0/A), +20/−10 %), Monte Carlo checks, thermalization tests |
| SI S8–S25 | 13–26 (second numbering) | SEM; full datasets; T* (S15); linear transport; maps for b = 150, 200, 250, 300, 400, 500 nm |

## 4. Methods

- Six arrays on one die, 50×100 Al islands, a = 1 µm, b = 150, 200, 250, 300, 400, 500 nm; Al 5 nm; Al2O3 20 nm; Ti/Au top gate (p. 3).
- Scanning SQUID susceptometry, IFC = 100 µA rms (50 µA for 400, 500 nm); field coil radii 6/8 µm, pickup 3/3.5 µm (p. 13).
- ρs = A·M′, A from finite-element modelling with room-temperature alignment angle (S6–S7).
- Background measured with the array gated insulating, phase rotated, subtracted (S3–S5).
- Transport on three of six devices (b = 200, 300, 400 nm; p. 13); the main text speaks of complete transport characterization of two (p. 8).
- ρs(T) sweeps at 50 mK/min, 20 mK bins, cooling data shown (p. 13–14).
- Classical XY Monte Carlo, Wolff updates, 20×40 lattice (S8); EJ(T) from short-junction Eqs. 1–3 with Tc,Al = 1.9 K.

Sample lists: abstract "six arrays"; p. 3 "six arrays … b = 150, 200, 250, 300, 400, and 500 nm"; Fig. 2 shows all six; transport: b = 200 (Figs. 4, 5), 300 (S12), 400 (S19, truncated).

Left unstated: that Tc,φ is evaluated with a 0.2 K threshold for b = 400 nm (seen only in the released code); fit method and weights for the power law (in code); how Vg values for scans were chosen.

## 5. Supplementary material

Supplied within the PDF. Zenodo data and code opened.

## 6. Data and code availability

"The source data and analysis code underlying this work are publicly available [80]."

## 7. Headline claims

1. Phase stiffness is imaged in gate-tunable arrays (tier 1).
2. Tc,φ is suppressed more than thermal phase fluctuations can explain (tier 2).
3. Tc,φ ∝ ρs0^0.3 approximately (tier 2).
4. Uniform ρs at high density (tier 1); large-scale inhomogeneity at low density (tier 2).
5. Anomalous-metal transport emerges together with that inhomogeneity (tier 2).
6. Results are inconsistent with a classical XY description within standard junction models (tier 2).
7. Quantum fluctuations suppress superconductivity throughout the superconducting phase (tier 3).
8. Quantum fluctuations amplify inhomogeneity near the SIT and produce anomalous-metal behaviour (tier 3).

## 8. Open questions

- Q-1 (p. 8) Is EJ(T)/kB ≥ ρs(T) ≫ Tc,Al true over nearly all the parameter space, given ρs(T)→0 below Tc,Al on every curve?
- Q-2 (p. 11) Is the 0.1 K threshold applied to all arrays, and does the exponent depend on it?
- Q-3 (p. S12) Does the T*–ρs0 correlation survive a relative instead of absolute 0.2 K threshold?
- Q-4 (p. 8–9) Would a longer-junction EJ(T) reproduce the suppression without phase fluctuations?
- Q-5 (p. 9–10) How large is quantum phase-fluctuation suppression with the paper's own EC?
- Q-6 (p. 10–12) Do stripes that all run transverse to the Hall bar (the fast-scan axis) point to random impurity disorder?
- Q-7 (p. S10) Where is transport versus source-drain current shown?
- Q-8 (p. 5) "(Supplementary Information)" is cited for the second-subband mobility peak; where is it?
- Q-9 (p. 24) The b = 300 nm Vg,peak is −0.700 V in Fig. 3a and −0.775 V in the Fig. S23 caption; which?
- No text addressed to a reviewer or AI system was found.
