# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Atomic-scale spin sensing of a 2D d-wave altermagnet via helical tunneling
- **Authors as printed:** Zhuying Wang, Shuikang Yu, Xingkai Cheng, Xiaoyu Xiao, Wanru Ma, Feixiong Quan, Hongxi Song, Kunming Zhang, Yunmei Zhang, Yitian Ma, Wenhao Liu, Priti Yadav, Xiangbiao Shi, Zhijun Wang, Qian Niu, Yang Gao, Bin Xiang, Junwei Liu, Zhenyu Wang, Xianhui Chen
- **Server and version reviewed:** arXiv:2512.23290v1 (29 Dec 2025), 21 pages, cond-mat.mes-hall; publicly available.
- **Notices:** arXiv abstract page: none (no withdrawal, no ancillary files; comment says Extended Data and Supplementary Notes are available from the corresponding author).
- **Published version:** Nature, doi:10.1038/s41586-026-11257-1, published 13 October 2026. Its landing page showed no correction or retraction notice. It is a later, different text; this review judges v1.

## 2. Abstract (v1, verbatim from the arXiv listing)

"Altermagnetism simultaneously possesses nonrelativistic spin responses and zero net magnetization, thus combining advantages of ferromagnetism and antiferromagnetism. This superiority originates from its unique dual feature, i.e., opposite-magnetic sublattices in real space and alternating spin polarization in momentum space enforced by the same crystal symmetry. Therefore, the determination of an altermagnetic order and its unique spin response inherently necessitates atomic-scale spin-resolved measurements in real and momentum spaces, an experimental milestone yet to be achieved. Here, via utilizing the helical edge (hinge) modes of a higher order topological insulator as the spin sensor, we realize spin-resolved scanning tunneling microscopy which enables us to pin down the dual-space feature of a layered d-wave altermagnet, KV2Se2O. In real space, atomic-registered mapping demonstrates the checkerboard antiferromagnetic order together with density-wave lattice modulation, and in momentum space, spin-resolved spectroscopic imaging provides a direct visualization of d-wave spin splitting of the band structure. Critically, using this new topology-guaranteed spin filter we directly reveal the unidirectional, spin-polarized quasiparticle excitations originating from the crystal symmetry-paired X and Y valleys around opposite magnetic sublattices simultaneously --the unique spin response for d-wave altermagnetism. Our experiments establish a solid basis for the exploration and utilization of altermagnetism in layered materials and further facilitate access to atomic-scale spin sensing and manipulating of 2D quantum materials."

The abstract in the PDF matches. The published (Nature) abstract is worded differently: it says "spin-selective" probe, "real-space patterns consistent with the checkerboard antiferromagnetic order" and "converging evidence for 2D d-wave altermagnetism on the surface".

## 3. Figures, tables, equations

- **Fig. 1 (p. 11):** schematics: d-wave altermagnet; helical-edge-mode tip; bias selects spin.
- **Fig. 2 (p. 12):** (a-d) Bi4Br4 structure, PtIr spectra, edge states at bilayer steps; (e) tip SEM, apex 44 nm; (f) dI/dV on Au(111): bulk-state tip gapped; edge-mode tip falls from about 5.8 a.u. at -0.5 eV to 1.5 at 0 and 1.4 at +0.7 eV (±0.3, read from plot), close to the PtIr curve; (g) Fe1.02Te topography and FT with BiBr tip; (h) dI/dV at ±50 mV, anti-phase line profiles; period about 0.69 ± 0.03 nm (peaks at 0.24, 0.97, 1.63, 2.30, 3.00 nm).
- **Fig. 3 (p. 13):** KV2Se2O topography, spectra, 19 nm gap map, arrow-shaped defects, √2×√2 pattern.
- **Fig. 4 (p. 14):** (a) 46 nm map at 30 mV, more blue (Vx) than red (Vy) dots; (b) FT; (c) calculated Fermi surface; (d) dispersion with DFT line and data ticks; (e) spectra with and without defect; (f) 5 mV map; (g, h) ±7 T spectra of one Vxa and one Vya defect. Peak separations read at 600 dpi (±0.1 meV): (g) 0.83, 0.80, 0.80, 0.58 meV, +7 T below -7 T; (h) 0.63, 0.64, 0.58 meV, +7 T above -7 T.
- **Fig. 5 (p. 15):** (b, c) PtIr M(q) at ±15 mV; (f, h) BiBr FT at +10 and -15 mV; (g, i) linecuts: at +10 mV qx peak about 0.21 vs qy 0.16; at -15 mV qy about 0.32 vs qx 0.23 (±0.02); (e) calculated spin-resolved JDOS at EF; (j, k) M(q) at +10, -15 mV; (l) "spin contrast" for three tips: tip 2 +10 to +18 % for -35 to -5 meV and -3 to -8 % for +5 to +15 meV; tip 1 +6.5 to +12.5 % (negative E), -3.7 to -6 % (positive E); tip 3 +2 to +3 % and -2 to -5 % (±1 %).
- **Definitions (p. 7, 19):** M(q, eV) = (I(q, eV) - Rπ/2 I(q, eV))/I(Q_Bragg, eV). P = (I(q1x) - I(q1y))/(I(q1x) + I(q1y)).
- **TLL expression (p. 17):** ρ(ε,T) ∝ T^α cosh(ε/2kBT), as printed.

## 4. Methods

- **Samples as listed:** Bi4Br4 crystals (vapour transport); Fe1.02Te (also written Fe1+yTe; no growth details; abstract does not list it); KV2Se2O (self-flux); Au(111) for tip calibration.
- **Tips:** FIB-cut Bi4Br4 strip (about 50 x 5 x 5 µm) Pt-bonded to PtIr, Ga-ion sharpened to under 100 nm. More than twenty made; about half calibrated; two used on FeTe; ten on KV2Se2O; "only five of them show clear spin resolution". Switching between tip states by pulses.
- **STM:** CreaTec at 4.8 K; Unisoku USM1300 sub-kelvin; lock-in 987.5 Hz, 0.2-5 mV. Fig. 5 setup Vs = 0.4 V, It = 1 nA, Vmod = 5 mV.
- **Processing:** Lawler-Fujita drift correction; FTs "twofold symmetrized"; Fourier filtering of insets; windows for q1x, q1y moved with energy.
- **Calculations:** VASP, PBE, U = 1 eV chosen for best fit; Wannier model.
- **Transport, XRD, EDS:** EDS composition quoted to three decimals; V-defect concentration 0.5 % by counting.
- **Unstated:** crystal orientation of the Bi4Br4 strip relative to the sample; tip spin axis; which tip took Fig. 5f-k; window coordinates and sizes; how the "single measurement" at both biases (p. 6) was acquired; number of defects measured in field; field and tip for Fig. 4g,h; number of domains and samples behind Fig. 5; uncertainties on P, moment and gap.

## 5. Supplementary material

Not supplied with v1 (no arXiv ancillary files). Referred to: Extended Data Figs. 1-10 and Supplementary Notes 1-8. The Nature version lists Supplementary Information, Extended Data figures and a Zenodo data record; the hosts serving the supplement and figure images were refused by this session's network settings, so none was read. A peer review file listed there was deliberately not opened.

## 6. Data and code availability

"Source data will be provided with this paper"; other data and analysis code on request.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Bi4Br4 helical modes act as a topology-guaranteed spin filter (B-01) | p. 2 | 3 |
| Spin-resolved STM pins down dual-space features (F-01) | abstract | 3 |
| Real-space mapping demonstrates checkerboard AFM and density wave (C-05) | abstract | 3 |
| Momentum-space imaging visualizes d-wave spin splitting (E-07) | abstract | 3 |
| Spin-polarized unidirectional excitations from X and Y valleys (E-08) | abstract | 3 |
| Results unambiguously demonstrate 2D d-wave altermagnetic order (F-02) | p. 7 | 3 |

## 8. Open questions

- Q-1: Does M(q) = I - Rπ/2 I have opposite signs on x and y for any anisotropy, magnetic or not? (p. 7)
- Q-2: Why is the sign of Fig. 5l opposite to P computed from Fig. 5f-i? (p. 15, 19)
- Q-3: How does "±12 %" relate to +18/-8 % in Fig. 5l? (p. 7)
- Q-4: How can a time-reversal-symmetric tip have a net spin polarization at a given energy? (p. 2-3)
- Q-5: If the tip spin is "horizontal" and KV2Se2O moments out of plane, why is there any contrast? (p. 18)
- Q-6: Is the Zeeman shift of a bound state a measure of the V moment? (p. 5)
- Q-7: Where is the real-space magnetic map of the checkerboard order? (abstract)
- Q-8: Does the edge-mode-tip spectrum on Au resemble the bulk crystal edge spectrum? (p. 3, Fig. 2b,f)
- Q-9: Is the TLL expression complete as printed? (p. 17)
- Q-10: What is the control for Fe1.02Te contrast reversal (non-topological tip at both biases)? (p. 4)
- Q-11: Why is the Fig. 2h period shorter than twice the Te lattice constant? (p. 12)
- No text addressed to a reviewer or an AI system was found.
