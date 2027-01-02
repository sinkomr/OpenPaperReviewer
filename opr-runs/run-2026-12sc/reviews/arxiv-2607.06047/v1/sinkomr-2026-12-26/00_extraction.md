# Extraction

## 1. Bibliographic header
- Title: Single-photon polarization tomography with an integrated metal-superconductor nanowire array
- Authors as printed: Pierre Brosseau, Jiawei Wang, Giorgio Adamo, Anton N. Vetlugin, Cesare Soci
- Server and identifier: arXiv:2607.06047v1 [physics.optics], submitted 7 Jul 2026; publicly available; 9 pages, 5 figures
- Landing page https://arxiv.org/abs/2607.06047v1: no correction, withdrawal or retraction notice; no ancillary files; only v1 listed.

## 2. Abstract (verbatim)
Light polarization is a primary degree of freedom for encoding quantum information. The scaling up of photonic quantum networks and computer architecture depends crucially on its precise characterization. This is typically achieved by placing external waveplates, polarizers, moving mounts, and recently metasurfaces, on top of the detectors. All these solutions complicate integration and scaling. Here we break convention with traditional architecture and present a monolithic, self-aligned metal-superconductor nanowire single photon detector (M-SNSPD) possessing intrinsic full polarization selectivity. Gold nanowires, co-fabricated atop NbTiN superconducting nanowires within the same lithographic footprint, act as polarization-selective plasmonic metamaterials inducing resonant absorption in the NbTiN. U-shaped wires provide linear polarization selectivity, while S-shaped meanders distinguish circular polarization, while retaining the high-count rates and low dark count rates of conventional SNSPDs. By arranging them into a four-pixel array we realize simultaneous projection onto four polarizations and demonstrate continuous polarization state tomography with an ensemble average fidelity exceeding 98%. Our approach opens new avenues towards scalable detector arrays with integrated plasmonic functionalities, for single photon polarimetry, imaging and spectroscopy.

The arXiv listing's abstract matches in content.

## 3. Figures and tables
- Fig. 1 (p. 2): schematic of the four-pixel array (H, V, D: U-shaped; L: S-shaped) and Poincaré sphere.
- Fig. 2 (p. 3): a, d SEM (0.5 µm bars). b simulated absorption S array: L ≈15%, R ≈5% at 1550 nm. e simulated U array: H 44%, V 25% (printed labels). c, f reflection, dashed = experiment, solid = simulation, 1350-1850 nm; at 1550 nm (±3 points) dashed R/V ≈38%, L/H ≈15%. Text visibility values: circular ≈0.5, linear ≈0.4.
- Fig. 3 (p. 4): a pulses, reference (blue) and hybrid (red), ≈105 and ≈90 mV peaks. b dark counts per bin (bin width not given), reference 9.60 ± 3.8 (upper panel), hybrid 7.12 ± 3.4 (lower); caption states the opposite order. c HWP scan: A = 36.8 kHz, C = 27.1 kHz, P = 90.0°, V ≈ 0.27. d QWP scan: A = 39.7, B = 3.2, C = 19.3 kHz; "circularity" 0.86.
- Fig. 4 (p. 5): a SEM of four pixels (2 µm bar). b fidelity against time for 19 states; mean passes 98% near 30 ms (±5), ≈92-93% at 15 ms; top axis 1.5×10³ (≈1 ms), 1.5×10⁶ (≈75 ms), 2.6×10⁶ (≈123 ms). c input ψ = 52.6°, χ = 24.7°; reconstructed ψ = 47.1°, χ = 26.4°; F(15 ms) = 99.57%; bar heights: Re diagonals ≈0.83/0.15, off-diagonals ≈0.3, |Im| ≈0.1-0.14 (±0.05).
- Fig. 5 (p. 7): a fidelity surface; b M = ηV² with points A, B (values not printed); c 4/3/2 detectors: ≈98.5/82/72% at 125 ms; d photons for 99% against V for κ = 14.15, 3.23, 1.73; at V = 1 about 1.8×10⁴, 1.8×10³, 1.2×10³ (±15%).
- No tables. No numbered equations; two fit formulas in the text (p. 4).

## 4. Methods
- Film: NbTiN by DC magnetron sputtering on SiO2-on-DBR (p. 3). E-beam lithography, thermal evaporation and lift-off of Au, reactive ion etch with Au as mask (p. 3).
- Devices: hybrid S-shaped and U-shaped arrays; a bare reference wire "fabricated under identical conditions"; a four-pixel array (p. 3-5). No list of device identifiers; counts of devices not stated. Fig. 3 shows one hybrid and one reference wire electrically, one U and one S pixel optically.
- Operating temperature 3 K for R_m (p. 4). Bias 0.6 and 0.8 I_c for dark counts.
- Optics: free-space collimator, rotating waveplate (p. 4). FDTD simulations (p. 3).
- Tomography: instrument matrix calibrated with six states (H, V, D, A, R, L); dark subtraction; rates normalized to input photon flux; constrained maximum likelihood (p. 5). 19 test states.
- Left unstated: film and gold thickness, wire width, pixel size; T_c, I_c; source, wavelength of the counting measurements, photon flux and attenuation; bias for counting; integration times of Fig. 3; dark-count bin width; readout chain; reflection setup and reference; FDTD settings; the 19 states; uncertainty of prepared states; detection efficiency; maximum count rate; which pixels were disabled in Fig. 5c and whether that figure is data or simulation.

## 5. Supplementary material
None supplied; no arXiv ancillary files. The text refers to Supplementary Information for "the full analytical framework, including Bayesian estimator and Fisher information analysis" (p. 6).

## 6. Data and code availability
No statement.

## 7. Headline claims
A-01 (self-aligned fabrication, tier 1), A-02 (plasmonic resonant polarization selectivity, 2), C-05 (count and dark rates retained, 2), D-01 (linear and circular selectivity, 2), D-02 (four simultaneous projections, 2), D-04 (>98% mean fidelity, 2), F-04 (complete on-chip tomography, 2).

## 8. Open questions
- Q-1: Are the dashed curves of Fig. 2c and 2f the same data? (p. 3)
- Q-2: Why is the linear visibility 0.4 when Fig. 2e's labels give 0.28? (p. 3)
- Q-3: How was R_m measured under a superconductor? (p. 4)
- Q-4: What is the dark-count bin width, and which panel of Fig. 3b is which? (p. 4)
- Q-5: Does κ = 3.23 refer to measured or ideal projectors? (p. 5)
- Q-6: Are the Fig. 4b photon numbers consistent with time and with Fig. 3 rates? (p. 5)
- Q-7: Do the Fig. 4c bars show the states labelled? (p. 5)
- Q-8: Is 3.5× consistent with Fig. 5d? (p. 6-7)
- Q-9: Can three flux-normalized pixels not span the Stokes vector? (p. 6)
- Q-10: Are test states independent of calibration states? (p. 5)
- Q-11: Is there prior single-photon polarimetry with nanowire arrays? (p. 1)
- Q-12: Ref. [20] is given as Nano Lett. 10, 3596 (2010); does it match the record? (p. 9)
No text addressed to a reviewer or AI system was found.
