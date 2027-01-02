# Phase 0: Extraction

## 1. Bibliographic header
- Title: Composition-Driven Perpendicular Magnetic Anisotropy in Potentiostatically Electrodeposited Co1-xTbx Thin Films
- Authors: R. E. C. R. Rodrigues, H. A. Teixeira, M. A. Xavier, D. G. Costa, T. J. Oliveira, C. I. L. Araujo
- Preprint server: arXiv:2612.12002v1 (cond-mat.mtrl-sci), submitted 7 Dec 2026; publicly available. 13 pages including a 2-page supplement.
- Notices on the landing page (https://arxiv.org/abs/2612.12002v1): none found. No ancillary files listed.

## 2. Abstract (PDF)
"Electrodeposition offers a cost-effective and scalable pathway for synthesizing rare-earth– transition-metal (RE–TM) thin films with tailored magnetic properties. Here, we report a joint experimental and theoretical study on Co1−x Tbx thin films electrodeposited on Si(111) under potentiostatic control (−1.10 V to −1.50 V vs. Ag/AgCl), spanning compositions from pure Co (x = 0) up to 65 at.% Tb (x = 0.65). Grazing-incidence X-ray diffraction (GIXRD) and cross-sectional bright-field scanning transmission electron microscopy (STEM-BF) with two-dimensional fast Fourier transform (2D FFT) analysis reveal a macroscopically X-ray amorphous film composed of ultrafine crystalline nanodomains (5–12 nm, d ≈ 2.05–2.10 Å) embedded in a predominantly amorphous matrix above a ∼ 3.5 nm native SiO2 interlayer. This preserved short-range local atomic coordination underpins our spin-polarized Density Functional Theory (DFT) calculations, which reveal metallic behavior with strong 3d–4f orbital hybridization near the Fermi energy as the microscopic origin of the magnetic ordering. Vibrating sample magnetometry (VSM) and magnetic force microscopy (MFM) demonstrate a composition-driven anisotropy transition: while Co-rich (x = 0) and Tb-rich (x = 0.65) films exhibit in-plane magnetization, intermediate compositions (x = 0.22, 0.28) display robust perpendicular magnetic anisotropy (PMA). Furthermore, spatial cross-correlation between AFM topography and MFM domain patterns, validated by GPU-accelerated MuMax3 micromagnetic simulations incorporating realistic surface profiles, demonstrates that surface mounded features actively pin magnetic domain boundaries at peak tops. These findings establish potentiostatic electrodeposition as a versatile, low-cost strategy for engineering magnetic anisotropy and domain architecture in RE–TM thin films for advanced spintronic and memory applications."

The arXiv listing abstract differs in wording: it says "we report a study" where the PDF says "a joint experimental and theoretical study", and omits "(GIXRD)", "(STEM-BF)", "(VSM)", "(MFM)" and "GPU-accelerated". No value differs.

## 3. Figures, tables, equations
- Fig. 1 (p.3): (a) cyclic voltammogram; (b) current transients at -1.10, -1.30, -1.325, -1.50 V, durations about 26, 16, 13, 9 s (read, +/-1 s), -1.1 V current about -1.2 mA; (c) Tb % vs potential: 0, 2, 1.5, 8, 16, 22, 27, 37, 45, 54, 65 (+/-1); (d) EDS spectra from 2 keV for x = 0, 0.22, 0.65; S K peak in both Tb films.
- Fig. 2 (p.3): SEM, x = 0.02 and x = 0.22; grains 40-70 nm, mounds 100-160 nm (text).
- Fig. 3 (p.4): (a) GIXRD, four potentials, no Co-Tb peaks; (b-j) STEM-BF and FFTs; d = 2.05-2.10 A; imaged sample composition not stated.
- Fig. 4 (p.5): MFM, 10 um, x = 0, 0.22, 0.28, 0.65. No signal scale.
- Fig. 5 (p.5): (a) in-plane loops; (b) out-of-plane loops; (c) coercivity: in-plane black, about 310 (0 %), 565 (22 %), 650 (27 %), 385 Oe (65 %) (+/-15); out-of-plane red, about 1480 (0 %), 500 (22 %), 420 (27 %), 1250 Oe (65 %) (+/-40). (d) moment (uemu): in-plane 271, 197 (22 %), 154 (27 %), 239 (65 %); out-of-plane 141, 166, 182, 118 (+/-3).
- Fig. 6 (p.6): AFM and MFM, 2.5 um, x = 0 and 0.28. No height scale.
- Eq. (1) (p.5): Pearson r. r = 0.26(7), 0.0(1), 0.5(1), 0.45(3) for x = 0, 0.22, 0.28, 0.65 (p.6); r = 0.28(9) for x = 0.22 after maximizing over shifts.
- Fig. 7, 8 (p.7): MuMax3 states; r = 0.14(4) (x = 0.28), -0.06(5) (x = 0.22) against MFM (p.7).
- Simulation parameters (p.6): alpha 0.3, pol 0.4, Dbulk 3e-3 J/m^2, Msat 6.98e4 / 5.48e4 A/m, Aex 1e-11 J/m, Ku1 2.98e4 / 1.61e4 (printed J/m), thickness 100 nm.
- Fig. 9 (p.8): simulated XRD. Eq. (2) (p.8): moment sum. Fig. 10 (p.9): bands and PDOS.
- Table I (p.9): bulk, DFT, VSM moments. VSM: Co -1.60 to -1.69, Tb 3.94-4.55, Mtot -3.33 (x=0.22), about 0 (x=0.28).
- Table S1, S2 (pp.12-13): lattice constants; site moments and charges.

## 4. Methods (as stated)
- Samples: abstract: x = 0 to 0.65; named x = 0, 0.22, 0.28, 0.65. Results text: -1.10, -1.30, -1.325, -1.50 V give 0, 22, 28, 65 %. Fig. 2 caption calls the -1.10 V film x = 0.02. Fig. 5c,d plot about eight compositions, with 27 % where the text says 28 %. Conclusion: 0 <= x <= 0.65, PMA at x = 0.22-0.28.
- Deposition (p.2): n-Si(111), 0.283 cm^2, 20 mM TbCl3, 2 mM CoSO4, 50 mM H3BO3, no pH adjustment, Pt counter, Ag/AgCl reference.
- EDS (JEOL JSM-6010LA), GIXRD (Cu Ka), STEM-BF 300 kV, FEG-SEM, AFM/MFM (NANOSURF), VSM (Lake Shore).
- DFT (p.2): Quantum ESPRESSO, fully relativistic norm-conserving, LSDA+U (Ueff 7 eV on Tb), SOC, 80 Ry, 8x8x8.
- Simulations (p.6): MuMax3, 5 x 5 x 0.5 nm cells, AFM-derived height profiles.
- Unstated: film thickness measurement; deposition times or charge; substrate oxide treatment; EDS beam voltage, quantification method and treatment of S/O; VSM temperature control, substrate background subtraction, field geometry; MFM tip, lift height (100 nm is mentioned "for instance"); which film was imaged by STEM; number of films per composition; initial state of the simulations.

## 5. Supplementary material
Included in the PDF (Tables S1, S2). Nothing else referenced.

## 6. Data and code availability
No statement.

## 7. Headline claims
A-02 compositions (tier 2); B-04 nanodomain structure (tier 1); C-01 in-plane end members (tier 1); C-02 PMA at x = 0.22, 0.28 (tier 3 for an aqueous electrodeposit); C-06 compensation (tier 2); D-04 domain-wall pinning (tier 2); E-05 simulation validation (tier 2); F-02 3d-4f hybridization (tier 2); F-06 anisotropy mechanism (tier 2); G-01 engineering route (tier 2).

## 8. Open questions
- Q-1 Do the Fig. 5 loops have the remanence and saturation behaviour of a perpendicular easy axis? (p.5)
- Q-2 Why does the saturation moment differ between field directions for the same film? (p.5)
- Q-3 Do the two Tb-containing EDS spectra differ as 22 and 65 at.% require? (p.3)
- Q-4 What are the S and O contents? (p.3)
- Q-5 How thick are the films, given the 100 nm used in simulation? (p.6)
- Q-6 Does net moment per atom fall from Tb2Co7 to TbCo3? (p.8)
- Q-7 Abstract says strong 3d-4f hybridization; Sec. IV says direct 4f-3d overlap is negligible: which? (pp.1, 9)
- Q-8 Are domain sizes comparable to mound sizes? (pp.3, 5)
- Q-9 What fixes the simulated stripe period? (p.6)
- Q-10 x = 0 or 0.02; 27 or 28 %? (pp.3, 5)
- No text addressed to a reviewer or AI system was found.
