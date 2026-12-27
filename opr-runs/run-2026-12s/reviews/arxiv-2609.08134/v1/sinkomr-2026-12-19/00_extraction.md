# Phase 0: Extraction

Page numbers are PDF pages of the 30-page arXiv file (pp. 1-15 main text, appendices and references; pp. 16-30 Supplemental Material, cited here as "SM Sx"). Figures of the supplement are cited as "SM Fig. n".

## 1. Bibliographic header

- Title: Observation of multipartite spin entanglement in a cuprate chain
- Authors as printed: S. F. R. TenHuisen, Z. Shen, V. Bhartiya, V. Menon, P. Sharma, H. Padma, Z. Guan, W. He, M. K. Lajer, J. Li, D. Banerjee, J. Pelliciari, I. A. Zaliznyak, G. D. Gu, M. D. Lukin, S. Johnston, M. P. M. Dean, V. Bisogni, Y. Wang, M. Mitrano
- Venue: arXiv preprint, cond-mat.str-el (cross-list cond-mat.mtrl-sci). The arXiv listing gives a journal reference, Phys. Rev. X 16, 041064 (2026), and a related DOI 10.1103/q6gw-zk1k. The arXiv listing itself is for v1.
- Identifier: arXiv:2609.08134; DOI 10.48550/arXiv.2609.08134
- Version reviewed: v1, submitted 8 Sep 2026 (PDF dated "September 9, 2026"). Main text and Supplemental Material are in the one file.
- Publicly available: yes (arXiv).
- Landing page (https://arxiv.org/abs/2609.08134v1, fetched 2026-12-19): no correction, expression of concern, retraction or withdrawal notice. No ancillary files are listed. The arXiv comment reads "30 pages (Main + Supplementary), 15 figures".

## 2. Abstract (verbatim, p. 1)

"Quantum materials are believed to host highly entangled states of matter, but probing and quantifying such entanglement has long remained experimentally elusive. Here, we use resonant inelastic X-ray scattering (RIXS) as a probe of multipartite spin entanglement. By projecting the RIXS cross section onto the appropriate spin excitation channel, we show that the Quantum Fisher Information can be extracted directly from the measured spin fluctuation spectrum. We detect at least 7-partite spin entanglement in the model one-dimensional cuprate Sr2CuO3, revealing one of the largest entanglement depths yet reported in a solid. The observed entanglement depth agrees with Hubbard-model expectations and persists to elevated temperatures. Our results establish RIXS as an experimental probe of many-body spin entanglement and provide a platform for extensions to charge and orbital sectors and nonequilibrium settings."

The arXiv listing abstract is the same text (the listing differs only in typesetting of formulas).

## 3. Figures, tables and equations

Values read off plots were taken from panels rendered at 600 dpi (Fig. 3c, p. 6) or 300 dpi (Fig. 4c, p. 7). Reading uncertainty is stated with each value.

### Main text

- Fig. 1 (p. 2): (a) sketch of the Cu L3-edge RIXS geometry, pi-polarised incident light, sample angle theta tunes q along the chain; (b) RIXS map along the chain at 35 K, incident energy at the Cu L3 absorption maximum; (c) the 1D extended Hubbard model (EHM) with t_h, U, V. Text values: energy resolution "~35 meV" (p. 2); J ~ 250 meV; t_h ~ 560 meV, U = 8 t_h, V = -t_h (p. 3).
- Eq. (1) (p. 3): m-producible pure state. Eq. (2): QFI density f_Q for a mixed state, N particles. Eq. (3): f_Q <= m (h_max - h_min)^2 for an m-producible state; for S = 1/2, "a value exceeding m therefore certifies at least (m + 1)-partite entanglement."
- Eq. (4) (p. 3): f_Q(q,T) = 4 integral_{-inf}^{inf} tanh^2(hbar omega / 2 k_B T) S(q, hbar omega, T) d(hbar omega). Eq. (5): S(q, hbar omega, T) for one spin component. Text: "Total moment sum rules require that integral dq d(hbar omega) S(q, hbar omega) = S(S+1)/3 for each of the three components".
- Fig. 2 (p. 5): (a) cartoon of the spin-flip (Delta S = 1) and spin-conserving (Delta S = 0) two-spinon channels; (b) calculated RIXS intensity of the two channels versus q along the chain; (c) calculated projection factor N(q, Gamma) for Gamma = 0.5 t_h. Read from (c) at 400 dpi (axis ticks 0 and 1 only; +/- 0.03): N = 0.52, 0.27, 0.23, 0.25, 0.29, 0.39, 0.65, 1.00 at q = 1/16, 2/16, ..., 8/16 (the points are on the 1/16 grid of the ED ring). From (b) (400 dpi, +/- 0.03): Delta S = 0 is 0 at q = 0.5, 0.31 at q = 7/16 and has its maximum 0.61 near q = 5/16; Delta S = 1 is 0.41 at q = 7/16 and 1.0 at q = 0.5.
- Eq. (6) (p. 4): N(q, Gamma) = integral S(q, hbar omega) d(hbar omega) / integral I_RIXS(q, hbar omega_in, hbar omega) d(hbar omega), with I_RIXS from small-cluster ED and S(q, hbar omega) from DMRG, hbar omega_in fixed to the Cu L3 resonance.
- Fig. 3 (p. 6): (a) 35 K spectra at q = -0.48, -0.42, -0.32, -0.20, -0.09 r.l.u. with fitted elastic, phonon, multiphonon and spinon components; (b) map of the spin intensity after subtracting elastic and phonon parts, with two-spinon bounds for J = 250 meV overlaid; (c) nQFI versus q from -0.5 to 0.5 r.l.u. (RIXS points and EHM theory line, L = 128), error bars "obtained by propagating the Poisson uncertainties on the integrated measured RIXS photon numbers." Values read from (c), 600 dpi:
  - point at q = +0.497 (right edge): nQFI = 6.07 +/- 0.05 (reading); error bar spans about 5.7 to 6.45 (so the one-standard-error bar is +/- 0.39 and its lower end is below 6);
  - point at q = +0.475: 3.78 +/- 0.05, bar about +/- 0.3; q = +0.45: 2.39;
  - point at q = -0.50 (left edge): 4.13 +/- 0.05, bar about +/- 0.33; q = -0.475: 2.58; q = -0.45: 1.92;
  - clipped points at the plot edges: about 3.1 at q ~ -0.52 and about 4.5 at q ~ +0.52;
  - theory line: about 6.0 at |q| = 0.495 (line ends there), 3.2 at |q| = 0.475, 2.2 at |q| = 0.45.
  - The grid of measured points in (c) is every 0.025 r.l.u. from about 0.10 to 0.50 on each side. The spectra labelled in (a) are only at negative q.
- Fig. 4 (p. 7): (a) cartoon of entanglement versus temperature; (b) low-energy spectra at 35 K and 220 K at selected momenta; (c) nQFI at 35 K and 220 K at q = -0.48, -0.46, -0.44, -0.42, -0.39, -0.36, -0.32, -0.29, -0.23, -0.20, -0.12, -0.09 (read from the 12 plotted points). Values read from (c), 300 dpi, +/- 0.1:
  - 35 K, q = -0.48: 6.5, bar about 6.05 to 6.95; q = -0.46: 4.8, bar about 4.4 to 5.1; q = -0.44: 2.45; q = -0.42: 2.4;
  - 220 K, q = -0.48: 4.6, bar about 4.25 to 5.0; q = -0.46: 3.9, bar about 3.5 to 4.2; q = -0.44: 2.4.
  - Text (p. 6-7): at 220 K the nQFI is "still above 4, certifying at least 5-partite entanglement"; "kB T/J ≃ 0.08" at 220 K and "(kB T/J = 0.013)" at 35 K.
- Text values on p. 6: "where it exceeds six and certifies an entanglement depth of at least 7 spins at 35 K"; "the extracted normalized QFI quantitatively follows the EHM result at every measured momentum"; comparison list: KCuF3 at least four-partite (J = 33.5 meV, kBT/J = 0.015) [40]; Cs2CoCl4 tripartite (J = 0.23 meV, kBT/J = 0.026) [41]; KYbSe2 four-partite [43]; heavy-fermion metals f_Q = 8.2 +/- 0.9 [45]; 2D cuprates at most bipartite [11].
- Fig. A1 (p. 9): ED (L up to 16, periodic) total RIXS, DMRG S(q, omega) (L = 128, open boundary), and the Delta S = 0 and Delta S = 1 RIXS parts, versus q.
- Fig. A2 (p. 10): Delta S = 1 projection (Delta S = 1 RIXS to S(q, omega)) versus q for Gamma = 0.5, 1, 2, 10 t_h. Read at 300 dpi (+/- 0.02): for Gamma = 0.5 t_h the factor is 1.14 at q = 0.5, 1.18 at 7/16, 0.58 at 1/16 and 0.77 at 1/8, with a maximum of about 1.4 near q = 5/16; at q = 0.5 it is 1.03 for Gamma = 1 t_h, 1.02 for 2 t_h and 1.00 for 10 t_h. The ED momentum grid is n/16.
- Eqs. (7)-(9) (pp. 8-9): EHM Hamiltonian, I_RIXS, final-state wavefunction, with t_h ~ 560 meV, U = 8 t_h, V = -t_h; Gamma varied from 0.5 to 10 t_h; "Experimentally, the inverse lifetime Gamma is found to be ~ 0.5 t_h from the XAS spectrum".

### Supplemental Material

- SM Fig. 1 (p. 18): XAS at theta = 63 deg for pi and sigma incident polarisation; Lorentzian fit to the pi spectrum gives Gamma = 0.270 +/- 0.004 eV (half-width at half-maximum); 0.5 t_h = 0.28 eV.
- SM Eqs. 1-4 (p. 18): self-absorption correction C = 1/(1 + u t) for an infinitely thick sample, outgoing light assumed pi-polarised.
- SM Fig. 2 (p. 19): integrated d(3z2-r2) intensity (2.85 to 3.5 eV) versus q: measured (raw, self-absorption corrected) against the single-site atomic-model calculation; "agrees well", with "some variations only at large momentum transfers" where the geometry is grazing. No numeric tolerance is given.
- SM Fig. 3 (p. 20): fits of elastic, phonon (26 meV and 61 meV), multiphonon components, all Gaussian, at 35 K and 220 K; fit region -0.3 to 0.18 eV; at 35 K the quasielastic width sigma = 13 meV and phonon sigma = 14 meV; at 220 K sigma = 14.7 meV plus an anti-Stokes peak. "At most momenta (0.12 <~ |q| <~ 0.4 r.l.u.), these non-magnetic features are energetically well-separated from the 2-spinon continuum." Parameters from the well-separated momenta are used to "constrain the fit parameters for the remaining spectra where the 2-spinon continuum overlaps".
- SM Figs. 4-5 (p. 22): total scattering matrix elements versus sample angle for the xy (cleavage) and yz scattering planes (Delta S = 1 below Delta S = 0 for 2Theta = 150 deg in the xy plane); fundamental Delta S = 0 and Delta S = 1 two-spinon intensities versus q.
- SM Fig. 6 (p. 23): spectra at 35 K and 220 K for all momenta, and at 35, 85, 115, 160, 220, 300 K at q = -0.46, -0.44, -0.41, -0.39.
- SM Fig. 7 (p. 24): DMRG S(q, omega) for U = 5 t_h.
- SM Eqs. 7-25 (pp. 24-27): pure and mixed-state producibility, the Hauke sum rule, fluctuation-dissipation step to Eq. (4) of the main text, the sum rule per spin component (integral over q from -1/2 to 1/2 and over omega = S(S+1)/3 = 1/4), and the generalisation to arbitrary q by splitting into cosine and sine generators.
- SM Fig. 8 (p. 27): theoretical nQFI versus q for V = -t_h, 0 and 2 t_h ("changes only weakly").
- SM Eqs. 26-35 (pp. 27-28): argument that N(q, Gamma) does not depend on U and V, using the replacement 1/(H' - E_G - hbar omega_in +/- i Gamma) ~ -/+ i/Gamma ("ultrashort core-hole lifetime" step).
- SM Fig. 9 (p. 29): intensive purity gamma^(1/N) of the Heisenberg thermal state at 35 K and 220 K for N = 6 to 20 (ED). At 35 K it is "exactly 1 up to numerical precision"; at 220 K it is about 0.98 at N = 20.

## 4. Methods (as stated)

- Samples (p. 8, Appendix A): "High-quality Sr2CuO3 single crystals" grown by the travelling-solvent floating-zone method from SrCO3 and CuO; rods about 8 mm diameter, cut into mm-sized crystals; characterised by X-ray diffraction ("to verify the degree of crystallinity and rule out undesired secondary phases"); lattice parameters a = 3.496 A, b = 3.906 A, c = 12.684 A, chains along b. Number of crystals measured: not stated. The text speaks of "Single-crystal samples" (plural) in Appendix B and "the Sr2CuO3 sample" in SM S9.
- RIXS (p. 8, Appendix B): beamline 2-ID (SIX) of NSLS-II; samples oriented by Laue diffraction, cleaved in rough vacuum, transferred to UHV; incident energy at the Cu L3 peak (932.5 eV); pi polarisation; ab plane in the scattering plane; scattering angle fixed at 2 Theta = 150 deg; sample angle theta varied to set q along b; dispersion along H and L neglected; XAS monitored to check the cleaved surface is unoxidised; energy resolution 35 meV; temperatures: 35 K and 220 K for the full q set, plus 35 to 300 K at four fixed q (SM S4). Counting times, spot size, detectors used per q and number of repeated scans: not stated (SM Fig. 2 mentions "two RIXS detectors of the SIX beamline").
- Data processing (SM S2): subtract the mean of the energy-gain side between -1 and -0.15 eV as a constant background; self-absorption correction after Wang et al. [95 in the main text]; normalise each spectrum to the calculated angle-dependent d(3z2-r2) intensity of a single-site atomic model (EDRIXS), integrated 2.85 to 3.5 eV; fit and subtract elastic, two phonons and a multiphonon Gaussian; the remainder is called the two-spinon continuum. Weak intensity near q = 0 at about 0.5 eV is "assigned to four-spinon excitations [73, 97] and excluded from the QFI integral" (p. 5).
- Projection (pp. 4-5, App. C): small-cluster ED (L up to 16, periodic) of I_RIXS for the Delta S = 0 and Delta S = 1 channels at hbar omega_in at resonance, geometry matrix elements from an atomic model, DMRG (L = 128, open) S(q, omega) of the EHM, Gamma = 0.5 t_h taken from the XAS width. The projection factor N(q, Gamma) = integral S / integral I_RIXS is applied to the measured, background-subtracted intensity.
- Absolute scale (p. 4): "we normalize the projected RIXS intensity by fixing the total inelastic spin spectral weight integrated over energy loss and the entire Brillouin zone to S(S + 1)/3, as required by the total-moment sum rule". The full procedure is not given in the main text or SM S2 (see Q-5).
- Statistics: "Error bars are obtained by propagating the Poisson uncertainties on the integrated measured RIXS photon numbers" (Figs. 3, 4 captions). No other uncertainty enters any nQFI error bar.
- Theory curve: EHM with t_h = 560 meV, U = 8 t_h, V = -t_h, "fixed by independent spectroscopic experiments" (p. 3); J ~ 250 meV.
- Sample list: one compound, Sr2CuO3. Abstract, methods, results and conclusion all refer to the same compound; the number of crystals is not given anywhere. Figures 3 and 4 show 35 K and 220 K data.

Left unstated that a reader would need:
1. Number of crystals and whether the +q and -q data of Fig. 3c come from separate crystals, separate cleaves or the same sample at different sample angles.
2. How the global scale of nQFI is fixed: which q and energy ranges enter the sum-rule integral, and how the unmeasured part (energies above about 0.8 eV, small q below about 0.1, the excluded four-spinon weight, other ranges) is treated.
3. The energy window used in the nQFI integral at each q, and whether energy-gain-side spin weight at 220 K is measured or reconstructed.
4. How any uncertainty from the elastic/phonon subtraction, self-absorption, the d(3z2-r2) normalisation, Gamma and the theory projection enters an error bar.
5. Counting time and photon numbers per point (the Poisson error bars cannot be reproduced).
6. Whether the projection N(q, Gamma) was evaluated at T = 0 or at the measurement temperature.
7. How the two-spinon/four-spinon split was made.

## 5. Supplementary material

Supplied (in the same PDF): SM S1 to S9 with Figs. 1 to 9. No ancillary files on arXiv. Items the main text refers to that are not supplied: none missing by section number. Not available to this review: the raw spectra, the ED/DMRG code or output (the main text and SM give no repository), and the underlying numbers behind Figs. 3c and 4c. A published version exists (PRX 16, 041064, per the arXiv record); it was not read.

## 6. Data and code availability

"The data supporting the findings of this study are provided in the paper and its Supplemental Material. Additional data are available from the corresponding authors upon reasonable request." No code statement (p. 8).

## 7. Headline claims

- H1 (abstract; p. 6). "We detect at least 7-partite spin entanglement in the model one-dimensional cuprate Sr2CuO3" (also "where it exceeds six and certifies an entanglement depth of at least 7 spins at 35 K", p. 5-6). Tier 3.
- H2 (abstract). "By projecting the RIXS cross section onto the appropriate spin excitation channel, we show that the Quantum Fisher Information can be extracted directly from the measured spin fluctuation spectrum." Tier 2.
- H3 (abstract). "revealing one of the largest entanglement depths yet reported in a solid." Tier 2.
- H4 (abstract; p. 6). "The observed entanglement depth agrees with Hubbard-model expectations": "the extracted normalized QFI quantitatively follows the EHM result at every measured momentum". Tier 2.
- H5 (abstract; pp. 6-7). The depth "persists to elevated temperatures": "still above 4, certifying at least 5-partite entanglement at 220 K". Tier 2.
- H6 (abstract; p. 8). "Our results establish RIXS as an experimental probe of many-body spin entanglement". Tier 2.
- H7 (p. 6). "We emphasize that the observed entanglement depth is robust against modest uncertainties in the projection factor." Tier 2.
- H8 (p. 3). "All model parameters used are fixed by independent spectroscopic experiments." Tier 1. (Settled in Phase 2: not a headline claim; registered as C-05.)

## 8. Open questions

- Q-1 (p. 6, Fig. 3c). The only point above 6 is at q ~ +0.497 with nQFI about 6.07 and a Poisson error of about 0.39; does the claim "exceeds six" survive the paper's own error bar, and is any significance stated?
- Q-2 (p. 6, Fig. 3c; p. 7, Fig. 4c). Near the zone boundary the 35 K values differ between the two figures (Fig. 4c: about 6.5 at q = -0.48; Fig. 3c: about 2.6 at q = -0.475 and about 4.1 at q = -0.50) and between +q and -q within Fig. 3c (about 6.1 at +0.50, about 4.1 at -0.50). Which value belongs to which momentum, and are +q and -q independent measurements?
- Q-3 (p. 6, Fig. 3c). The error bars hold only Poisson counting error. Where is the uncertainty from the elastic and phonon subtraction at |q| >= 0.4 (the region where SM S2C says the features are not well separated), from self-absorption, from the d(3z2-r2) normalisation and from the theory projection?
- Q-4 (p. 4; SM S1). Gamma = 0.27 eV is the Lorentzian half-width of the measured Cu L3 absorption peak (with beamline resolution, saturation and the 2 Theta = 150 deg fluorescence geometry). How much of it is natural core-hole width, and how sensitive is nQFI at q ~ 0.5 to Gamma?
- Q-5 (p. 4). How exactly is the absolute scale fixed ("total inelastic spin spectral weight ... entire Brillouin zone ... S(S+1)/3")? The measured data cover limited energy and momentum ranges and exclude four-spinon weight; is the scale set from the measured spectrum alone or from theory?
- Q-6 (p. 4; SM S8). The projection N(q, Gamma) and the S(q, omega) used for the comparison both come from the same EHM. How independent is the "agreement with Hubbard-model expectations" from the model that supplies the projection and the scale?
- Q-7 (SM S8, Eqs. 32-34). The argument that N does not depend on U and V uses 1/(H' - E_G - hbar omega_in) ~ i/Gamma, which treats Gamma as much larger than the excitation energies. With Gamma = 0.27 eV and spin excitations up to about 0.8 eV, is the approximation justified? The Fig. A2 curves for different Gamma suggest N changes strongly with Gamma.
- Q-8 (pp. 4, 9). The ED uses L <= 16 sites to compute I_RIXS and N, while DMRG uses L = 128 for S(q, omega). Is N(q) converged in L, in particular at q = 0.5 where the cluster q-grid has few points?
- Q-9 (p. 6-7; Eq. 4). N(q, Gamma) is derived for the ground state (Eq. 9 uses |G>). Is it valid at 220 K, where k_B T / J ~ 0.076 and the weight at the zone boundary is reshaped? Does the 220 K nQFI include energy-gain-side spin weight?
- Q-10 (p. 6). Is the experimental q = 0.5 point reached? Fig. 3a and 4c list spectra at -0.48 as the highest momentum, while Fig. 3c has points at +/-0.50 and beyond (+/-0.52).
- Q-11 (p. 7). "Kondo-destruction", "heavy-fermion" and other comparison values are quoted from other works (refs. [40, 41, 43, 45, 11]). Were the entanglement depths of those works computed under the same definition (f_Q > m, same normalisation)?
- Q-12 (SM S9). The purity at 35 K is "exactly 1" for N <= 20; for a chain with thermal length hbar v / k_B T ~ 100 sites at 35 K, is that informative about the thermodynamic limit? The QFI witness itself does not need a pure state; why is purity shown?
- Q-13 (p. 6; SM S9). k_B T / J = 0.013 at 35 K but 3.02 meV / 250 meV = 0.012; "0.08" at 220 K in the main text against 0.076 in SM S9.
- Q-14 (Eq. 4, p. 3). Eq. (4) integrates over negative and positive energy loss; the tanh-squared factor at 35 K is 1 above about 20 meV, so the elastic/phonon region (< 100 meV) enters the sum rule only through the low-energy tail of the spin response. How much of f_Q at q = 0.5 is at energies < 60 meV, where the 61-meV phonon and the quasielastic line overlap the continuum edge (about 49 meV at |q| = 0.48 for J = 250 meV)?
- Q-15 (p. 3; Eq. 5). The paper takes the chain as an isotropic, SU(2)-symmetric spin-1/2 system ("For spin fluctuations in an isotropic magnet") and cites refs. [64, 65] for the interchain coupling; are spin-orbit anisotropy and interchain coupling small enough at 35 K that the single-component sum rule and the S(S+1)/3 normalisation hold?
- Q-16 (p. 5). The text assigns weak intensity near q = 0 at about 0.5 eV to four-spinon excitations and excludes it. Is excluding multi-spinon weight from the integral conservative for a lower bound on f_Q at q = 0.5, and is it excluded also at q = 0.5, where four-spinon weight lies within the two-spinon band?
- Q-17 (p. 8). The data statement gives no repository for the spectra or code.
- Q-18 (p. 1). No text addressed to a reviewer or to an AI system was found in the paper.
