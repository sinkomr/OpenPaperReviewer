# Extraction

## 1. Bibliographic header

- Title: Atomic-Scale Phonon Engineering for Enhanced Thermal Transport in Wafer-Scale-Bonded β-Ga2O3/SiC Heterostructures
- Authors as printed: Jiaxin Liu, Ruilin Mao, Zhetong Liu, Yuan Yin, Sheng Li, Fangyuan Sun, Bingyao Liu, Zhenzhong Wang, Peng Gao
- Server: arXiv:2611.05810v1 (cond-mat.mtrl-sci), submitted 4 Nov 2026; 29 pages with Supporting Information. Publicly available.
- Landing page https://arxiv.org/abs/2611.05810v1: no correction, concern or withdrawal notice seen; no ancillary files listed.

## 2. Abstract (verbatim)

"Bonding semiconductors to substrates with high thermal conductivity is a promising way to solve the heat-dissipation problem of materials that transport heat poorly, and it avoids the lattice-matching constraints of conventional epitaxy. However, the lattice mismatch remains, leaving the two materials with mismatched phonon states, while poor interface quality scatters phonons even more. Together, these effects block phonon transport across the bonded interface and make interfacial thermal resistance a critical bottleneck, calling for careful interface engineering. Here, β-Ga2O3/SiC serves as a model system for a phonon-bridging strategy. A nanoscale crystalline Si interlayer is designed and fabricated by wafer bonding to bridge the mismatched phonon states of β-Ga2O3 and SiC. Spatially resolved electron energy-loss spectroscopy and molecular dynamics simulations show that this Si layer opens new channels for phonon transport across the interface. The engineered interface raises the interfacial thermal conductance to 165 MW m-2 K-1—the highest value yet reported for β-Ga2O3/SiC interfaces. These results offer an effective way to manage heat in β-Ga2O3 devices and point to a general approach for building phonon-bridging interfaces that improve heat dissipation in heterogeneous systems."

The arXiv listing abstract agrees.

## 3. Figures and tables

- Fig. 1 (p.17): a schematic; b calculated PDOS; c cumulative overlap (below 60 meV: direct 31.3, Si/Ga2O3 41.5, Si/SiC 33.0 %; at 120 meV the curves end near 43, 38.5 (direct), 34.5 (Si/SiC), read ±0.5); d wafer photo; e SEM; f HAADF, 4.4 nm interlayer.
- Fig. 2 (p.18): a, b HRTEM (Si-A: 4.2 nm, labelled c-Si; A: 3.1 nm amorphous); c, d EDS; e low-loss EELS; f εyy (A: +2.2 % at plane 1, about -1.1 % at planes 4-6; Si-A between -1.2 and -0.2 %).
- Fig. 3 (p.19): a-d vibrational EELS maps and spectra (A: Ga2O3 peak ≈31, interface peak ≈21.5; Si-A: Ga2O3 peak ≈28.5, interface ≈29 and ≈53.5 meV; SiC peaks ≈42/100 in b and ≈37/97 in d; ±1 meV); e calculated PDOS, Si-A only; f spectral ITC (A, Si-A) with model insets.
- Fig. 4 (p.20): a ITC bars 86, 165, 162 [25], 133 [24], 105 [24], 21 [22]; b one TDTR curve (Si-A), TBR 6.061 m2K/GW, ±20 % curves; c FEM maps; d ΔTmax vs power (at 4 W/mm: A ≈175 K, Si-A ≈122 K, ±4 K).
- Fig. S1 (p.21): rocking curves FWHM 0.746° (as bonded), 0.563° (annealed); 2θ insets; Williamson-Hall fits with three points each (slopes 5.25e-4, 2.86e-3; intercepts 0.0018, 0.00055).
- Fig. S2 (p.23): tensile fracture photos; table 5.2, 5.6, 6.3, 5.9 MPa (P, A, Si, Si-A).
- Fig. S3 (p.24): HRTEM of unannealed Si and P. Fig. S4 (p.25): O K-edge, P and A. Fig. S5 (p.26): GPA maps. Fig. S6 (p.27): EELS maps, unannealed. Fig. S7 (p.28): MD phonon maps; heat flow 1.00 (A) and 1.16 eV/ps (Si-A).
- Equations (pp.10-12, SI p.22): VACF PDOS, NEMD J and G, spectral heat current, heat equation, Q = P/(LG tGaO), Williamson-Hall.

## 4. Methods (pp.9-12)

- Wafers: 6-inch 4H-SiC <0001>, 2-inch β-Ga2O3 (100); polish < 0.5 nm; Ar fast-atom-beam 120 s; Si deposited on SiC for Si-assisted bonding; 10000 N, 150 s; anneal 450 °C, 6 h, N2.
- Samples: "Four representative samples were prepared ... pristine bonded GaOSiC-P, annealed GaOSiC-A, Si-assisted bonded GaOSiC-Si and Si-assisted bonded plus annealed GaOSiC-Si-A" (results, p.4). Abstract: one Si-interlayer interface. Conclusion: GaOSiC-Si-A and GaOSiC-A. TDTR and EELS main text: A and Si-A only. P and Si appear in S2, S3, S4 (P), S6.
- STEM/EELS: Titan 300 kV; Nion 60 kV, 35/25 mrad, 0.0005 eV/channel for phonons.
- MD: GPUMD, NEP89; NVE 100+100 ps; NEMD Langevin 500/300 K, 0.5 ns + 1 ns.
- FEM: 2D, 50 nm channel, 10 µm substrate, LG 0.3 µm, "Thin Layer" 5 nm with TDTR ITC, base 293.15 K.
- TDTR: 1064/532 nm, 80 MHz, 1 MHz modulation, 100 nm Al; "each sample is measured at three or more distinct locations".

Not stated: thickness of the Ga2O3 layer at TDTR (and any thinning step); thermal properties used in the TDTR and FEM models; spot sizes; spread over locations; uncertainty on ITC; Si deposition method and as-deposited thickness; EELS spectrum processing (background, deconvolution, integration regions), off-axis or on-axis geometry, lamella thickness; definition of the overlap factor; MD cell size, interlayer thickness, number of independent structures, MD ITC values.

## 5. Supplementary material

Supporting Information included in the PDF (Figs. S1-S7). No item referred to is missing.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims

1. Crystalline Si interlayer fabricated by wafer bonding (abstract) — tier 2.
2. MD shows the Si layer opens new transport channels (abstract) — tier 2.
3. EELS shows interfacial modes near 28 and 55 meV that bridge (abstract, conclusion) — tier 2.
4. Spectral overlap rises from 41.7 to 56.0 % (conclusion) — tier 2.
5. ITC 165 MW m-2 K-1 (abstract) — tier 2.
6. ITC roughly double that without Si (intro, conclusion) — tier 2.
7. Phonon bridging by Si is why ITC rises (abstract, conclusion) — tier 2.
8. Highest value reported for β-Ga2O3/SiC (abstract) — tier 3.
9. Effective way to manage heat in β-Ga2O3 devices (abstract) — tier 2.

## 8. Open questions

- Q-1 How thick is the Ga2O3 above the interface in TDTR? (p.11)
- Q-2 What are the uncertainties on 86 and 165? (p.20)
- Q-3 Does "highest yet reported" agree with "among the highest" (p.8) and with the literature?
- Q-4 Do the bulk EELS reference spectra agree between the two samples? (p.19)
- Q-5 Do the calculated spectral ITC curves support "absent" and "markedly enhanced"? (p.7)
- Q-6 Does the MD ITC agree with TDTR? (p.28)
- Q-7 Is 421 K consistent with Fig. 4d? (p.8)
- Q-8 Do [5-7] report a 4-6 MPa cleavage strength? (p.23)
- Q-9 Why do the as-bonded and annealed 2θ scans show different peak sets? (p.21)
- Q-10 Is a rocking curve of 0.56° consistent with preserved single-crystal quality? (p.21)
- Q-11 Can a phonon softening of this size come from the measured strain? (p.6)

No text addressed to a reviewer or AI system was found.
